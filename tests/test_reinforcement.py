"""Tests for polymer_tools.reinforcement (Guth-Gold / volume fractions)."""
import pytest

from polymer_tools.reinforcement import (
    compound_density,
    filler_volume_fraction,
    guth_gold_modulus_ratio,
    volume_fractions,
)

# NR/EPDM marine-fender recipe (phr) with typical ingredient densities.
RECIPE = {
    "NR": 80, "EPDM": 20, "N330": 50, "oil": 5, "ZnO": 5,
    "stearic_acid": 2, "6PPD": 1.5, "micro_wax": 1,
    "paraffin_wax": 1.5, "CBS": 1.0, "sulphur": 2.0,
}
DENSITIES = {
    "NR": 0.93, "EPDM": 0.86, "N330": 1.80, "oil": 0.90, "ZnO": 5.6,
    "stearic_acid": 0.94, "6PPD": 1.14, "micro_wax": 0.93,
    "paraffin_wax": 0.90, "CBS": 1.31, "sulphur": 2.07,
}


def test_volume_fractions_sum_to_one():
    fractions = volume_fractions(RECIPE, DENSITIES)
    assert sum(fractions.values()) == pytest.approx(1.0)


def test_n330_volume_fraction():
    # 50 phr N330 is ~29.6 wt% but only ~18.3 vol% of this compound.
    phi = filler_volume_fraction(RECIPE, DENSITIES, ["N330"])
    assert phi == pytest.approx(0.184, abs=0.005)


def test_compound_density():
    assert compound_density(RECIPE, DENSITIES) == pytest.approx(1.12, abs=0.02)


def test_guth_gold_at_zero_filler():
    assert guth_gold_modulus_ratio(0.0) == pytest.approx(1.0)


def test_guth_gold_for_fender_compound():
    phi = filler_volume_fraction(RECIPE, DENSITIES, ["N330"])
    assert guth_gold_modulus_ratio(phi) == pytest.approx(1.93, abs=0.05)


def test_missing_density_rejected():
    with pytest.raises(ValueError):
        volume_fractions({"NR": 100}, {})


def test_invalid_phi_rejected():
    with pytest.raises(ValueError):
        guth_gold_modulus_ratio(1.0)
