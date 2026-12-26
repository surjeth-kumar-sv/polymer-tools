import pytest
from polymer_tools.ageing import (acceleration_factor, equivalent_service_days,
                                  activation_energy, q10)

EA = 80_000  # J/mol, illustrative oxidative-ageing value

def test_acceleration_factor():
    # 100 C oven vs 30 C service, Ea = 80 kJ/mol
    assert acceleration_factor(EA, test_c=100, service_c=30) == pytest.approx(385, rel=0.01)
    assert acceleration_factor(EA, test_c=70, service_c=30) == pytest.approx(40.4, rel=0.01)
    assert acceleration_factor(EA, test_c=30, service_c=30) == pytest.approx(1.0)

def test_equivalent_service_days():
    # One week at 100 C ~ 7.4 years at 30 C under these assumptions
    assert equivalent_service_days(7, EA, 100, 30) == pytest.approx(2698, rel=0.01)

def test_activation_energy_round_trip():
    # Rates generated from Ea = 80 kJ/mol must recover Ea
    k70 = acceleration_factor(EA, 70, 30)
    k100 = acceleration_factor(EA, 100, 30)
    assert activation_energy(k70, 70, k100, 100) == pytest.approx(EA, rel=1e-6)

def test_q10():
    assert q10(EA, at_c=30) == pytest.approx(2.76, abs=0.01)

def test_invalid_inputs():
    with pytest.raises(ValueError):
        acceleration_factor(0, 100, 30)
    with pytest.raises(ValueError):
        activation_energy(1.0, 70, 2.0, 70)
