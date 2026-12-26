"""Plant SIMULATED errors in an in-memory copy of September and count what the rules catch."""
import csv
import random
import sys
from pathlib import Path

sys.path.insert(0, "src")

from wcd.config import NO_MANAGER_MARKER, SEED
from wcd.rules import MANAGER, REF, bad_fte, missing_managers, repeated_references, reporting_loops

with Path("data/processed/2026-09-30-senior.csv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))  # the file itself is never changed

rng = random.Random(SEED)
by_ref = {row[REF]: row for row in rows}
tops = [row[REF] for row in rows if row[MANAGER] == NO_MANAGER_MARKER]
pool = [row for row in rows if row[MANAGER] in by_ref]
rng.shuffle(pool)
used = set()


def pick(condition=lambda row: True):
    for row in pool:
        if row[REF] not in used and condition(row):
            used.add(row[REF])
            return row
    raise ValueError("No suitable row left")


planted = {name: [] for name in ["repeated", "missing", "loop", "fte", "wrong manager"]}

for _ in range(5):
    child = pick(lambda r: r[MANAGER] in by_ref and r[MANAGER] not in used
                 and by_ref[r[MANAGER]][MANAGER] in by_ref)
    used.add(child[MANAGER])
    by_ref[child[MANAGER]][MANAGER] = child[REF]
    planted["loop"].append(child[REF])

    row = pick()
    row[MANAGER] = "NO-SUCH-POST"
    planted["missing"].append(row[REF])

    row = pick()
    row["FTE"] = "0"
    planted["fte"].append(row[REF])

    row = pick()
    rows.append(dict(row))
    planted["repeated"].append(row[REF])

    row = pick(lambda r: r[MANAGER] not in tops)
    row[MANAGER] = rng.choice(tops)  # a real post, but the wrong one
    planted["wrong manager"].append(row[REF])

found = {
    "repeated": repeated_references(rows),
    "missing": missing_managers(rows),
    "loop": reporting_loops(rows),
    "fte": bad_fte(rows),
}
all_flags = {ref for refs in found.values() for ref in refs}

for name, refs in planted.items():
    flags = found.get(name, all_flags)
    print(f"{name}: caught {sum(ref in flags for ref in refs)} of {len(refs)}")
    