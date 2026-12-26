"""Approve or reject a manager change and record every decision."""
import json
from datetime import datetime, timezone

from wcd.rules import MANAGER, REF, reporting_loops


def decide(rows, request, approver, approve, log_path):
    posts = {row[REF]: row for row in rows}
    ref, new = request["post"], request["new_manager"]
    reason = ""

    if approver == request["requested_by"]:
        reason = "requester cannot approve own request"
    elif ref not in posts or new not in posts:
        reason = "unknown post"
    else:
        trial = [dict(row) for row in rows]
        for row in trial:
            if row[REF] == ref:
                row[MANAGER] = new
        if ref in reporting_loops(trial):
            reason = "would create a reporting loop"

    status = "blocked" if reason else "approved" if approve else "rejected"
    entry = {
        "time": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "post": ref,
        "old_manager": posts[ref][MANAGER] if ref in posts else None,
        "new_manager": new,
        "requested_by": request["requested_by"],
        "approver": approver,
        "status": status,
        "reason": reason,
    }
    with open(log_path, "a", encoding="utf-8") as file:
        file.write(json.dumps(entry) + "\n")

    if status == "approved":
        posts[ref][MANAGER] = new
    return status