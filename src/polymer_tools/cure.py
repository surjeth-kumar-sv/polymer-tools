"""MDR cure characterisation (ASTM D5289)."""
import math

def torque_rise(ml: float, mh: float) -> float:
    """Delta torque dM = MH - ML (dN.m), proportional to crosslink density."""
    return mh - ml

def cure_rate_index(ts2_min: float, t90_min: float) -> float:
    """CRI = 100 / (t90 - ts2), per minute."""
    if t90_min <= ts2_min:
        raise ValueError("t90 must exceed ts2")
    return 100.0 / (t90_min - ts2_min)

def reversion(mh: float, m_final: float) -> float:
    """Reversion % from maximum to final torque."""
    return 100.0 * (mh - m_final) / mh

def cure_degree(t_min: float, ts2_min: float, t90_min: float) -> float:
    """Logistic cure model anchored at ts2 and t90; returns 0..1."""
    t_mid = (ts2_min + t90_min) / 2.0
    k = math.log(9.0) / max(t90_min - t_mid, 1e-9)
    return 1.0 / (1.0 + math.exp(-k * (t_min - t_mid)))
