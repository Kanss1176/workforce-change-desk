"""The posts, people and requests here are SIMULATED."""
from wcd.approval import decide


def make_rows():
    pairs = [("A", "XX"), ("B", "A"), ("C", "A")]
    return [{"Post Unique Reference": r, "Reports to Senior Post": m} for r, m in pairs]


def run(tmp_path, post, new, approver="lead", approve=True):
    rows, log = make_rows(), tmp_path / "audit.jsonl"
    request = {"post": post, "new_manager": new, "requested_by": "analyst"}
    status = decide(rows, request, approver, approve, log)
    return status, rows, log.read_text(encoding="utf-8")


def test_approved_change_is_applied_and_logged(tmp_path):
    status, rows, log = run(tmp_path, "C", "B")
    assert status == "approved"
    assert rows[2]["Reports to Senior Post"] == "B"
    assert '"old_manager": "A"' in log


def test_rejected_change_is_not_applied(tmp_path):
    status, rows, _ = run(tmp_path, "C", "B", approve=False)
    assert status == "rejected"
    assert rows[2]["Reports to Senior Post"] == "A"


def test_own_request_is_blocked(tmp_path):
    assert run(tmp_path, "C", "B", approver="analyst")[0] == "blocked"


def test_loop_is_blocked(tmp_path):
    assert run(tmp_path, "A", "B")[0] == "blocked"
    