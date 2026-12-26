"""Checking rules for senior posts. Each rule returns the post references to review."""
from collections import Counter

from wcd.config import NO_MANAGER_MARKER

REF = "Post Unique Reference"
MANAGER = "Reports to Senior Post"


def repeated_references(rows):
    counts = Counter(row[REF] for row in rows)
    return sorted(ref for ref, n in counts.items() if n > 1)


def missing_managers(rows):
    known = {row[REF] for row in rows} | {NO_MANAGER_MARKER}
    return sorted(row[REF] for row in rows if row[MANAGER] not in known)


def reporting_loops(rows):
    manager = {row[REF]: row[MANAGER] for row in rows}
    looped = []
    for start in manager:
        seen = set()
        current = manager[start]
        while current in manager and current not in seen:
            if current == start:
                looped.append(start)
                break
            seen.add(current)
            current = manager[current]
    return sorted(looped)


def bad_fte(rows):
    bad = []
    for row in rows:
        try:
            valid = float(row["FTE"]) > 0
        except ValueError:
            valid = False
        if not valid:
            bad.append(row[REF])
    return sorted(bad)