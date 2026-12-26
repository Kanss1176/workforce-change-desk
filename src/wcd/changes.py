"""Compare manager changes with approved requests."""
from wcd.rules import MANAGER, REF


def check_manager_changes(before, after, approved):
    """approved maps a post reference to its approved new manager."""
    old = {row[REF]: row[MANAGER] for row in before}
    new = {row[REF]: row[MANAGER] for row in after}
    result = {"unapproved": [], "wrong value": [], "not done": []}

    for ref in sorted(old.keys() & new.keys()):
        changed = old[ref] != new[ref]
        if ref not in approved:
            if changed:
                result["unapproved"].append(ref)
        elif new[ref] != approved[ref]:
            result["wrong value" if changed else "not done"].append(ref)
    return result