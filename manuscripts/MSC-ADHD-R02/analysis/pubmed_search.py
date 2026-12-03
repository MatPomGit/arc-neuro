"""Reproducible PubMed pilot; no automated eligibility decisions."""
import argparse
import csv
import hashlib
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
POP = '(ADHD[tiab] OR "attention deficit"[tiab] OR "Attention Deficit Disorder with Hyperactivity"[Mesh] OR neurodevelopment*[tiab] OR "Neurodevelopmental Disorders"[Mesh] OR autis*[tiab] OR "developmental disabilit*"[tiab])'
EEG = '(EEG[tiab] OR electroencephalograph*[tiab] OR "Electroencephalography"[Mesh])'
DEVICE = '(wearab*[tiab] OR wireless[tiab] OR portable[tiab] OR mobile[tiab] OR "low-density"[tiab] OR "low-channel"[tiab] OR "few-channel"[tiab] OR "dry electrode*"[tiab] OR headband*[tiab] OR single-channel[tiab])'
TASK = '(task*[tiab] OR intervention*[tiab] OR neurofeedback[tiab] OR monitoring[tiab] OR "event-related"[tiab] OR synchron*[tiab] OR training[tiab] OR BCI[tiab])'
QUERIES = {"broad": " AND ".join((POP, EEG, DEVICE)),
           "focused": " AND ".join((POP, EEG, DEVICE, TASK))}
SEED_DOI = "10.3390/jpm12050731"
FIELDS = ["pmid", "doi", "title", "year"]


def request(endpoint, params, path):
    time.sleep(0.35)
    url = BASE + endpoint + "?" + urlencode({"db": "pubmed", "tool": "arc_neuro_r02", **params})
    with urlopen(url, timeout=60) as response:
        data = response.read()
    path.write_bytes(data)
    return data


def search_result(data):
    result = json.loads(data)["esearchresult"]
    if result.get("errorlist") or result.get("ERROR"):
        raise ValueError("Search returned errors")
    count = int(result["count"])
    ids = result["idlist"]
    if count > 10000:
        raise ValueError("PubMed limit exceeded; partition and document query")
    if len(ids) != count or len(set(ids)) != count:
        raise ValueError("Incomplete or duplicate ESearch identifiers")
    return count, ids


def parse_records(data):
    root = ET.fromstring(data)
    rows = []
    for item in root.findall("PubmedArticle"):
        pmid = item.findtext("MedlineCitation/PMID")
        title = item.find("MedlineCitation/Article/ArticleTitle")
        if not pmid or title is None:
            raise ValueError("Missing PMID or title")
        ids = item.findall("PubmedData/ArticleIdList/ArticleId")
        doi = next((i.text or "" for i in ids if i.get("IdType") == "doi"), "")
        year = item.findtext("MedlineCitation/Article/Journal/JournalIssue/PubDate/Year", "")
        rows.append(dict(pmid=pmid, doi=doi.lower().strip(),
                         title="".join(title.itertext()), year=year))
    return rows


def write_csv(path, rows, fields):
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def run(out):
    out.mkdir(parents=True, exist_ok=False)
    manifest = {"status": "IN_PROGRESS", "source": "PubMed E-utilities",
                "started_utc": datetime.now(timezone.utc).isoformat(),
                "queries": QUERIES, "runs": {}, "seed_doi": SEED_DOI,
                "eligibility": "NOT_PERFORMED"}
    try:
        combined = {}
        for label, query in QUERIES.items():
            raw = request("esearch.fcgi", {"term": query, "retmode": "json",
                          "retmax": 10000}, out / f"{label}_search.json")
            count, ids = search_result(raw)
            rows = []
            for start in range(0, len(ids), 100):
                batch = ids[start:start + 100]
                data = request("efetch.fcgi", {"id": ",".join(batch),
                               "retmode": "xml"}, out / f"{label}_{start}.xml")
                parsed = parse_records(data)
                if len(parsed) != len(batch) or {r["pmid"] for r in parsed} != set(batch):
                    raise ValueError("EFetch identifier coverage mismatch")
                rows.extend(parsed)
            write_csv(out / f"{label}.csv", rows, FIELDS)
            manifest["runs"][label] = {"count": count, "seed_found": any(
                r["doi"] == SEED_DOI for r in rows)}
            for row in rows:
                combined[row["pmid"]] = row
        write_csv(out / "combined.csv", combined.values(), FIELDS)
        manifest["unique_pmid_count"] = len(combined)
        manifest["status"] = "COMPLETE_PUBMED_PILOT"
    except Exception as exc:
        manifest["status"] = "FAILED"
        manifest["error"] = str(exc)
        raise
    finally:
        manifest["finished_utc"] = datetime.now(timezone.utc).isoformat()
        manifest["sha256"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                              for p in sorted(out.iterdir()) if p.is_file()}
        (out / "manifest.json").write_text(json.dumps(manifest, indent=2),
                                           encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path, help="New directory for raw search evidence")
    run(parser.parse_args().out)
