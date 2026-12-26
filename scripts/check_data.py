"""Run the checking rules on both cleaned senior files. Prints no personal values."""
import csv
import sys
from pathlib import Path

sys.path.insert(0, "src")  # lets this script find the wcd package

from wcd.config import SNAPSHOT_DATES
from wcd.rules import bad_fte, missing_managers, repeated_references, reporting_loops

RULES = [repeated_references, missing_managers, reporting_loops, bad_fte]

for date in SNAPSHOT_DATES:
    path = Path("data/processed") / f"{date}-senior.csv"
    with path.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    print(f"\n{date}: {len(rows)} senior posts")
    for rule in RULES:
        found = rule(rows)
        print(f"  {rule.__name__}: {len(found)}", found[:5] if found else "")