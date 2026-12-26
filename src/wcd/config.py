"""Central settings for the project.

Data classes (see docs/data_classes.md):
  OBSERVED  = taken from a public source you can cite
  ASSUMED   = a choice I made, stated openly
  SIMULATED = test data written for this project, and labelled
"""

# Fixed random seed, so planted test errors are the same on every run.
SEED = 42

# AI is OFF by default. The system must work fully without it (kill switch).
AI_ENABLED = False

# OBSERVED: the two organogram snapshots used (data.gov.uk).
SNAPSHOT_DATES = ("2026-06-30", "2026-09-30")

# ASSUMED: "XX" means no manager post is listed in the file.
NO_MANAGER_MARKER = "XX"