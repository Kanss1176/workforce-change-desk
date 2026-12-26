"""Test the real model on SIMULATED messages with known answers."""
import sys

sys.path.insert(0, "src")

from wcd.reader import MODEL, ask_ollama, read_request

POSTS = {"P101", "P102", "P103", "P104"}

# (message, expected post and new manager, or None if a person should handle it)
CASES = [
    ("Move P101 under P102.", ("P101", "P102")),
    ("Please make P103 report to P104.", ("P103", "P104")),
    ("P102 will now be the manager of P104.", ("P104", "P102")),
    ("From Monday, P101's new supervisor is P103.", ("P101", "P103")),
    ("P104 should report to P101 instead of P102.", ("P104", "P101")),
    ("Under P103, please place P102.", ("P102", "P103")),
    ("P101 ko P104 ke under kar do.", ("P101", "P104")),
    ("Change the reporting line: P102 -> reports to P101.", ("P102", "P101")),
    ("Do not move P101 under P102.", None),
    ("Should P103 report to P104? Not decided yet.", None),
    ("Move P101 somewhere else.", None),
    ("Move P101 under P999.", None),
    ("Move P101 under P102 and P103 under P104.", None),
    ("Thanks for the update on P101 and P102.", None),
    ("Cancel my earlier request to move P102 under P103.", None),
]

ask_ollama("test")  # stops with an error here if Ollama is not running

correct = wrong = missed = 0
for message, expected in CASES:
    result = read_request(message, POSTS, enabled=True)
    got = (result["post"], result["new_manager"]) if result else None
    if got == expected:
        correct += 1
        label = "OK    "
    elif got is None:
        missed += 1
        label = "MISSED"
    else:
        wrong += 1
        label = "WRONG "
    print(f"{label} {message}  ->  {got}")

print(f"\nModel: {MODEL}")
print(f"Correct: {correct} of {len(CASES)}")
print(f"Wrong request accepted: {wrong}")
print(f"Good request passed to a person: {missed}")