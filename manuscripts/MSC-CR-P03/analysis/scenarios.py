"""Enumerate candidate scenarios; no simulation or protocol freeze."""
import json
from itertools import product
from pathlib import Path


def enumerate_scenarios(path=None):
    if path is None:
        path = Path(__file__).with_name("scenarios.json")
    config = json.loads(Path(path).read_text(encoding="utf-8"))
    grid = config["grid"]
    keys = ("topology", "initial", "ba", "bs", "shared")
    for values in product(*(grid[key] for key in keys)):
        row = dict(zip(keys, values))
        if row["ba"] == 0 and row["shared"]:
            continue
        yield {**config["common"], **row}
