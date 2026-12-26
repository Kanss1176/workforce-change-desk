"""Central settings. Every number here is labelled so a reader knows where it came from.

Data classes (see docs/data_classes.md):
  OBSERVED  = taken from a public source you can cite
  ASSUMED   = a number I chose; stated openly and stress-tested later
  SIMULATED = created by the generator
"""
from dataclasses import dataclass

SEED = 42  # fixed random seed so every run produces the same fictional company

# AI is OFF by default. The system must work fully without it (kill switch).
AI_ENABLED = False


@dataclass(frozen=True)
class Scenario:
    # ASSUMED: fictional company size, chosen to be big enough to be realistic and small enough to run fast.
    employees: int = 3000
    cost_centres: int = 60
    locations: int = 6
    reporting_depth: int = 5
    # ASSUMED: a reorganisation scale inspired by public reports of a roughly 7 percent reduction
    # at a large payments company in 2026. The company in this project is fictional.
    cost_centres_closed: int = 8
    position_reduction_share: float = 0.07
    managers_leaving: int = 25


SCENARIO = Scenario()
