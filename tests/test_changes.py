"""The rows and requests here are SIMULATED."""
from wcd.changes import check_manager_changes


def post(ref, manager):
    return {"Post Unique Reference": ref, "Reports to Senior Post": manager}


def run(new_manager, approved):
    return check_manager_changes([post("A", "M1")], [post("A", new_manager)], approved)


def test_approved_change_is_not_flagged():
    assert not any(run("M2", {"A": "M2"}).values())


def test_unapproved_change_is_flagged():
    assert run("M2", {})["unapproved"] == ["A"]


def test_wrong_value_is_flagged():
    assert run("M3", {"A": "M2"})["wrong value"] == ["A"]


def test_change_not_done_is_flagged():
    assert run("M1", {"A": "M2"})["not done"] == ["A"]