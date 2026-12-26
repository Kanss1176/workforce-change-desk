"""Make clean copies of the raw files, keeping only the columns we need."""
import csv
from pathlib import Path

RAW = Path("data/raw")
OUT = Path("data/processed")

KEEP = {
    "senior": [
        "Post Unique Reference", "Grade (or equivalent)", "Job Title", "Unit",
        "Reports to Senior Post", "FTE", "Professional/Occupational Group",
        "Office Region",
    ],
    "junior": [
        "Unit", "Reporting Senior Post", "Grade", "Generic Job Title",
        "Number of Posts in FTE", "Professional/Occupational Group",
        "Office Region",
    ],
}


def read_rows(path):
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            with path.open(newline="", encoding=encoding) as file:
                return list(csv.DictReader(file))
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Cannot read {path.name}")


OUT.mkdir(parents=True, exist_ok=True)

for path in sorted(RAW.glob("*.csv")):
    level = "senior" if path.stem.endswith("senior") else "junior"
    date = path.stem.split("Z-")[1][:10]
    columns = KEEP[level]
    rows = [{c: row[c].strip() for c in columns} for row in read_rows(path)]

    target = OUT / f"{date}-{level}.csv"
    with target.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)

    print(f"{target.name}: {len(rows)} rows, {len(columns)} columns")