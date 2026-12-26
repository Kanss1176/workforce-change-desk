"""SIMULATED requests and changes on an in-memory copy of September."""
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, "src")

from wcd.changes import check_manager_changes
from wcd.config import SEED
from wcd.rules import MANAGER, REF

with Path("data/processed/2026-09-30-senior.csv").open(newline="", encoding="utf-8") as file:
    before = list(csv.DictReader(file))

after = [dict(row) for row in before]
rng = random.Random(SEED)
refs = [row[REF] for row in before]
picked = rng.sample(after, 20)
approved = {}


def two_other_managers(row):
    options = [r for r in refs if r not in (row[REF], row[MANAGER])]
    return rng.sample(options, 2)


for number, row in enumerate(picked):
    first, second = two_other_managers(row)
    if number < 5:          # approved and entered correctly
        approved[row[REF]] = first
        row[MANAGER] = first
    elif number < 10:       # approved, but the wrong manager entered
        approved[row[REF]] = first
        row[MANAGER] = second
    elif number < 15:       # approved, but not done
        approved[row[REF]] = first
    else:                   # changed without any request
        row[MANAGER] = first

for name, found in check_manager_changes(before, after, approved).items():
    print(f"{name}: {len(found)}")