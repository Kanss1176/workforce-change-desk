from wcd import __version__
from wcd.config import AI_ENABLED, SCENARIO, SEED


def test_package_imports():
    assert __version__ == "0.1.0"


def test_ai_is_off_by_default():
    # The kill switch must default to off: the system has to work without any AI.
    assert AI_ENABLED is False


def test_seed_is_fixed():
    assert SEED == 42


def test_scenario_values_are_sensible():
    assert SCENARIO.employees > 0
    assert 0 < SCENARIO.position_reduction_share < 1
    assert SCENARIO.cost_centres_closed < SCENARIO.cost_centres
