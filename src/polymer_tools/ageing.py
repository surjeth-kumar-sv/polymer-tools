"""Thermal ageing lifetime estimation via the Arrhenius model.

Accelerated ageing (ASTM D573 / ISO 188) only means something if you can
translate oven hours back to service years. Assuming one dominant
thermally-activated degradation mechanism, the rate follows

    k = A * exp(-Ea / (R * T))

so the acceleration factor between a test temperature and a service
temperature is

    AF = exp[(Ea / R) * (1/T_service - 1/T_test)]      (T in kelvin)

Caveats, stated plainly: Ea must come from your own multi-temperature
data (see ``activation_energy``), the mechanism must not change across
the temperature range, and diffusion-limited oxidation can break the
model in thick sections — exactly the case for a marine fender.
"""
import math

R_GAS = 8.314  # J/(mol*K)


def _kelvin(celsius: float) -> float:
    if celsius <= -273.15:
        raise ValueError("temperature below absolute zero")
    return celsius + 273.15


def acceleration_factor(ea_j_mol: float, test_c: float, service_c: float) -> float:
    """How many times faster ageing runs at ``test_c`` than at ``service_c``."""
    if ea_j_mol <= 0:
        raise ValueError("activation energy must be positive")
    return math.exp((ea_j_mol / R_GAS) * (1.0 / _kelvin(service_c) - 1.0 / _kelvin(test_c)))


def equivalent_service_days(test_days: float, ea_j_mol: float,
                            test_c: float, service_c: float) -> float:
    """Service-temperature days represented by ``test_days`` in the oven."""
    if test_days < 0:
        raise ValueError("test_days cannot be negative")
    return test_days * acceleration_factor(ea_j_mol, test_c, service_c)


def activation_energy(rate1: float, temp1_c: float,
                      rate2: float, temp2_c: float) -> float:
    """Ea (J/mol) from degradation rates measured at two temperatures.

    Rates can be any consistent measure of degradation speed, e.g.
    1 / (hours to reach 80% tensile retention) at each temperature.
    """
    if rate1 <= 0 or rate2 <= 0:
        raise ValueError("rates must be positive")
    t1, t2 = _kelvin(temp1_c), _kelvin(temp2_c)
    if t1 == t2:
        raise ValueError("temperatures must differ")
    return R_GAS * math.log(rate2 / rate1) / (1.0 / t1 - 1.0 / t2)


def q10(ea_j_mol: float, at_c: float) -> float:
    """Rate multiplier for a +10 C rise starting at ``at_c``."""
    return acceleration_factor(ea_j_mol, at_c + 10.0, at_c)
