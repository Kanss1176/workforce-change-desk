# Findings: June to September 2026

Source: MOD organogram, National Armaments Director Group, data.gov.uk
(Open Government Licence). Names, phone numbers and emails are removed
before analysis.

## Senior posts
- 307 in June, 312 in September. 27 added, 22 removed.
- Manager post changed for 73 posts, office region for 9, FTE for 6, grade for 2.

## A false alarm: unit changes
270 of 285 matching posts show a different unit. The most common changes go
from a detailed name (for example "AA04 DG Corporate") to one group name.
I treat this as a labelling change, not as 270 moves.

## Reporting lines
- No repeated post references.
- Every junior row points to a senior post in the same file.
- 4 senior rows have "XX" as manager post, which looks like a placeholder.

## Limits
- Two snapshots do not show why or when a change happened.
- An added or removed post reference is not proof of a hire or an exit.

## Rule checks
The four rules (repeated reference, missing manager, reporting loop, bad FTE)
found no problems in either senior file.

## Test with planted errors (SIMULATED)
Errors were added to an in-memory copy of the September senior data.

| Planted error | Caught |
|---|---|
| Repeated reference | 5 of 5 |
| Missing manager | 5 of 5 |
| Reporting loop | 5 of 5 |
| Bad FTE | 5 of 5 |
| Wrong but real manager | 0 of 5 |

These errors were written to test the rules, so this is not a measure of
real-world accuracy. Finding a wrong manager needs something to compare
against, such as an approved change request.

## Approved request check (SIMULATED)
Manager changes were compared with test requests on an in-memory copy of
September. The check flagged 5 unapproved changes, 5 wrong values and 5
changes not done. The 5 correct changes were not flagged.

This shows the logic works on test cases. It depends on the approved request
itself being correct.

## AI request reader (SIMULATED messages)
Model: qwen2.5:3b, run locally with Ollama. 15 test messages.

| Result | Before fix | After fix |
|---|---|---|
| Correct | 12 | 12 |
| Wrong request accepted | 2 | 1 |
| Good request passed to a person | 1 | 2 |

The fix sends messages naming more than two posts to a person. It was made
after seeing these messages, so the "after" score is not an independent test.

Remaining error: "P102 will now be the manager of P104" was read in the
reverse direction. A person must still check every suggestion.