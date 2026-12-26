import pytest
from polymer_tools import (phr_to_grams, formulation_percentages, cure_rate_index,
                           reversion, torque_rise, cure_degree, tensile_strength,
                           tear_strength, elongation_at_break, retention)

RECIPE = {"NR": 80, "EPDM": 20, "N330": 50, "Sulphur": 2.0}

def test_phr_to_grams():
    batch = phr_to_grams(RECIPE, 500)
    assert batch["NR"] == 400.0 and batch["N330"] == 250.0

def test_formulation_percentages_sum_100():
    assert abs(sum(formulation_percentages(RECIPE).values()) - 100.0) < 0.1

def test_cure():
    assert torque_rise(1.01, 18.82) == pytest.approx(17.81)
    assert cure_rate_index(1.56, 4.41) == pytest.approx(35.1, abs=0.1)
    assert reversion(18.82, 16.91) == pytest.approx(10.1, abs=0.1)
    assert 0.85 < cure_degree(4.41, 1.56, 4.41) < 0.95

def test_mechanical():
    assert tensile_strength(217, 6.0, 2.034) == pytest.approx(17.78, abs=0.01)
    assert tear_strength(104, 2.010) == pytest.approx(51.74, abs=0.01)
    assert elongation_at_break(140.51, 25) == pytest.approx(562, abs=1)
    assert retention(16.38, 17.09) == pytest.approx(95.8, abs=0.1)
    assert retention(60.4, 66.3) == pytest.approx(91.1, abs=0.1)
