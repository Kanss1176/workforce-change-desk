"""Show the size and column names of each raw file. Prints no personal values."""
import csv
from pathlib import Path

RAW = Path("data/raw")


def read_rows(path):
    for encoding in ("utf-8-sig", "cp1252"):
        try:
            with path.open(newline="", encoding=encoding) as file:
                return list(csv.reader(file))
        except UnicodeDecodeError:
            continue
    raise ValueError(f"Cannot read {path.name}")


for path in sorted(RAW.glob("*.csv")):
    rows = read_rows(path)
    print(f"\n{path.name}")
    print(f"Rows: {len(rows) - 1}")
    print("Columns:", " | ".join(rows[0]))