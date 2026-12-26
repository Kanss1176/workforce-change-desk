"""Compare June with September and check reporting lines. Prints counts only."""
import csv
from collections import Counter
from pathlib import Path

DATA = Path("data/processed")
OLD, NEW = "2026-06-30", "2026-09-30"
KEY = "Post Unique Reference"
FIELDS = ["Reports to Senior Post", "Unit", "Office Region",
          "Grade (or equivalent)", "FTE"]


def load(date, level):
    path = DATA / f"{date}-{level}.csv"
    with path.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


old = {row[KEY]: row for row in load(OLD, "senior")}
new = {row[KEY]: row for row in load(NEW, "senior")}
both = old.keys() & new.keys()

print("SENIOR POSTS: June to September")
print("Added:", len(new.keys() - old.keys()))
print("Removed:", len(old.keys() - new.keys()))
for field in FIELDS:
    changed = sum(old[key][field] != new[key][field] for key in both)
    print(f"Changed {field}: {changed}")

for date in (OLD, NEW):
    senior = load(date, "senior")
    junior = load(date, "junior")
    refs = Counter(row[KEY] for row in senior)
    print(f"\nCHECKS for {date}")
    print("Repeated post references:", sum(n > 1 for n in refs.values()))
    print("Senior rows with unmatched manager post:",
          sum(row["Reports to Senior Post"] not in refs for row in senior))
    print("Junior rows with unmatched manager post:",
          sum(row["Reporting Senior Post"] not in refs for row in junior))
    
print("\nMOST COMMON UNIT CHANGES")
pairs = Counter((old[key]["Unit"], new[key]["Unit"])
                for key in both if old[key]["Unit"] != new[key]["Unit"])
for (before, after), count in pairs.most_common(8):
    print(f"{count:4}  {before}  ->  {after}")

print("\nUNMATCHED MANAGER VALUES (September senior)")
refs = {row[KEY] for row in load(NEW, "senior")}
values = Counter(row["Reports to Senior Post"] for row in load(NEW, "senior")
                 if row["Reports to Senior Post"] not in refs)
for value, count in values.items():
    print(f"{count:4}  {value!r}")