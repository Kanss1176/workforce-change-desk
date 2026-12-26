"""The rows here are SIMULATED, made only to test the rules."""
from wcd.rules import bad_fte, missing_managers, repeated_references, reporting_loops


def post(ref, manager, fte="1"):
    return {"Post Unique Reference": ref, "Reports to Senior Post": manager, "FTE": fte}


def test_repeated_reference_is_found():
    assert repeated_references([post("A", "XX"), post("A", "XX")]) == ["A"]


def test_missing_manager_is_found():
    assert missing_managers([post("A", "XX"), post("B", "Z")]) == ["B"]


def test_loop_is_found():
    rows = [post("A", "B"), post("B", "A"), post("C", "A")]
    assert reporting_loops(rows) == ["A", "B"]


def test_bad_fte_is_found():
    rows = [post("A", "XX"), post("B", "A", "0"), post("C", "A", "")]
    assert bad_fte(rows) == ["B", "C"]