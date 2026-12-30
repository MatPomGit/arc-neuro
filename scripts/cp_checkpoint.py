"""Transactional P02 pilot checkpoints, with one immutable record per start."""
import json
import math
import sqlite3

FAMILIES = ("null", "threshold", "valuation", "both", "start")
CHANNELS = ("joint", "choice")
STARTS = 10
TRIALS = 512
CELL_OFFSET = 200


def validate_key(key, n):
    truth, replica, channel, family, start = key
    if (truth not in FAMILIES or type(replica) is not int or not 0 <= replica < n
            or channel not in CHANNELS or family not in FAMILIES
            or type(start) is not int or not 0 <= start < STARTS):
        raise ValueError(f"invalid checkpoint start: {key}")


def validate_record(result, seconds):
    if not isinstance(seconds, (int, float)) or not math.isfinite(seconds) or seconds < 0:
        raise ValueError("invalid checkpoint elapsed time")
    if result is not None and (not isinstance(result, dict)
            or not isinstance(result.get("bic"), (int, float))
            or not math.isfinite(result["bic"])):
        raise ValueError("invalid checkpoint fit")


def connect(path, *, read_only=False):
    if path.suffix != ".sqlite":
        raise ValueError("P02 requires a new .sqlite checkpoint; historical JSON is read-only")
    if read_only:
        return sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    return sqlite3.connect(path, timeout=1)


def initialize(db, meta):
    with db:
        # Serialize initialization; never adopt a database without exact metadata.
        db.execute("BEGIN IMMEDIATE")
        db.execute("CREATE TABLE IF NOT EXISTS metadata (id INTEGER PRIMARY KEY CHECK(id=1), payload TEXT NOT NULL)")
        db.execute("""CREATE TABLE IF NOT EXISTS fits (
            truth TEXT NOT NULL, replica INTEGER NOT NULL, channel TEXT NOT NULL,
            family TEXT NOT NULL, start INTEGER NOT NULL, result TEXT NOT NULL,
            seconds REAL NOT NULL, PRIMARY KEY(truth,replica,channel,family,start))""")
        row = db.execute("SELECT payload FROM metadata WHERE id=1").fetchone()
        if row is None:
            if db.execute("SELECT 1 FROM fits LIMIT 1").fetchone():
                raise ValueError("checkpoint records without metadata")
            db.execute("INSERT INTO metadata VALUES (1,?)", (json.dumps(meta,sort_keys=True),))
        elif json.loads(row[0]) != meta:
            raise ValueError("checkpoint provenance or configuration mismatch")


def read_meta(db):
    row = db.execute("SELECT payload FROM metadata WHERE id=1").fetchone()
    if row is None:
        raise ValueError("missing checkpoint metadata")
    meta = json.loads(row[0])
    n = meta.get("replicas_per_family")
    if (meta.get("checkpoint_schema") != 1 or type(n) is not int or not 1 <= n <= 200
            or meta.get("starts") != STARTS or meta.get("trials_per_replica") != TRIALS
            or meta.get("cell_offset") != CELL_OFFSET):
        raise ValueError("invalid checkpoint configuration")
    return meta


def read_records(db, n):
    for *key, raw, seconds in db.execute(
            "SELECT truth,replica,channel,family,start,result,seconds FROM fits"):
        key = tuple(key)
        validate_key(key,n)
        result = json.loads(raw)
        validate_record(result,seconds)
        yield key,result,seconds


def append(db, key, result, seconds, n):
    validate_key(key,n)
    validate_record(result,seconds)
    with db:
        db.execute("INSERT INTO fits VALUES (?,?,?,?,?,?,?)",
                   (*key,json.dumps(result,allow_nan=False),seconds))


def read_sqlite(path):
    from contextlib import closing
    with closing(connect(path,read_only=True)) as db:
        db.execute("BEGIN")  # consistent metadata and records, even during a run
        meta = read_meta(db)
        rows = {}
        elapsed = 0.
        for (truth,replica,channel,family,start),result,seconds in read_records(db,meta["replicas_per_family"]):
            row = rows.setdefault(f"{truth}:{replica}",dict(truth=truth,replica=replica,channels={}))
            row["channels"].setdefault(channel,{}).setdefault(family,[]).append(
                dict(start=start,result=result,seconds=seconds))
            elapsed += seconds
        for row in rows.values():
            for families in row["channels"].values():
                for records in families.values():
                    records.sort(key=lambda r:r["start"])
        return dict(meta,records=rows,elapsed_seconds=elapsed,elapsed_kind="completed_fit_seconds")
