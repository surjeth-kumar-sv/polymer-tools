"""Tests for polymer_tools.swelling (Flory-Rehner crosslink density)."""

import math

import pytest

from polymer_tools.swelling import (
    crosslink_density,
    molecular_weight_between_crosslinks,
    rubber_volume_fraction,
    swelling_ratio,
)


def test_swelling_ratio():
    assert swelling_ratio(1.0, 3.0) == pytest.approx(2.0)
    assert swelling_ratio(0.5, 0.5) == 0.0


def test_rubber_volume_fraction_equal_densities():
    # Equal densities: Vr is just the dry mass fraction of the gel.
    assert rubber_volume_fraction(1.0, 4.0, 1.0, 1.0) == pytest.approx(0.25)


def test_rubber_volume_fraction_nr_in_toluene():
    # Illustrative NR/toluene numbers: 1 g dry NR (0.93 g/cm3) swollen
    # to 3.5 g in toluene (0.867 g/cm3).
    vr = rubber_volume_fraction(1.0, 3.5, 0.93, 0.867)
    assert vr == pytest.approx(0.2718, abs=1e-3)


def test_crosslink_density_worked_example():
    # Vr = 0.25, chi = 0.39 (NR/toluene, commonly cited), Vs = 106.3.
    nu = crosslink_density(0.25, 0.39, 106.3)
    assert nu == pytest.approx(2.48e-4, rel=0.02)


def test_tighter_network_swallows_less_and_is_denser():
    # Less swelling (higher Vr) must give higher crosslink density.
    loose = crosslink_density(0.15, 0.39, 106.3)
    tight = crosslink_density(0.35, 0.39, 106.3)
    assert tight > loose > 0


def test_mc_is_inverse_of_nu():
    nu = crosslink_density(0.25, 0.39, 106.3)
    mc = molecular_weight_between_crosslinks(nu, 0.93)
    assert mc == pytest.approx(0.93 / nu)
    assert 3_000 < mc < 5_000  # plausible Mc range for a cured NR gum


def test_invalid_inputs_raise():
    with pytest.raises(ValueError):
        swelling_ratio(0.0, 1.0)
    with pytest.raises(ValueError):
        rubber_volume_fraction(1.0, 0.5, 0.93, 0.867)  # shrank?
    with pytest.raises(ValueError):
        crosslink_density(1.0, 0.39, 106.3)  # Vr must be < 1
    with pytest.raises(ValueError):
        crosslink_density(0.25, 0.39, 0.0)
    with pytest.raises(ValueError):
        molecular_weight_between_crosslinks(0.0, 0.93)
