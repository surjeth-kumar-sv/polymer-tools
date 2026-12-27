"""Equilibrium-swelling analysis for vulcanised rubber (Flory-Rehner).

A cured rubber does not dissolve in a good solvent; it swells until the
osmotic drive to mix is balanced by the elastic retraction of the
crosslinked network. Measuring that equilibrium swelling is the classic,
low-cost way to estimate crosslink density in the lab - no rheometer
needed - and it complements MDR cure data (ML/MH, ts2, t90) when
comparing compounds, cure systems, or ageing states.

Model (Flory-Rehner, affine network):

    nu = -[ln(1 - Vr) + Vr + chi * Vr**2] / [Vs * (Vr**(1/3) - Vr/2)]

where
    nu  = crosslink density (mol of elastically effective chains / cm^3)
    Vr  = volume fraction of rubber in the swollen gel (dimensionless)
    chi = Flory-Huggins polymer-solvent interaction parameter
    Vs  = molar volume of the solvent (cm^3/mol)

Honest limits - read before quoting a number:
- chi is temperature- and system-specific. Use a literature value for
  YOUR rubber/solvent pair at your test temperature (e.g. NR/toluene
  chi ~ 0.39 at 25 C is commonly cited); a guessed chi moves nu a lot.
- Filled compounds (carbon black, silica) swell less than the gum
  network alone would: filler restricts swelling and adsorbs solvent.
  For filled systems this returns an *apparent* crosslink density -
  excellent for comparing batches of the same formulation, not an
  absolute network count. (Kraus correction exists for this; not
  implemented here.)
- Extractables (oil, wax, unreacted curatives) leave during swelling.
  Weigh after drying the swollen sample and correct, or accept that
  Vr - and therefore nu - is biased.
- Equilibrium means equilibrium: swell until mass is constant
  (typically 24-72 h depending on thickness/solvent), blot surface
  solvent consistently, weigh fast.

References: Flory & Rehner, J. Chem. Phys. 11, 521 (1943);
ASTM D6814 (swelling of vulcanised rubber in liquids).
"""

from __future__ import annotations

import math

__all__ = [
    "swelling_ratio",
    "rubber_volume_fraction",
    "crosslink_density",
    "molecular_weight_between_crosslinks",
]


def _positive(name: str, value: float) -> float:
    if value <= 0:
        raise ValueError(f"{name} must be positive, got {value}")
    return value


def swelling_ratio(dry_mass_g: float, swollen_mass_g: float) -> float:
    """Mass swelling ratio Q = (swollen - dry) / dry (g solvent / g rubber).

    Q = 0 means no solvent uptake; Q = 2 means the gel holds twice its
    dry mass in solvent. Higher crosslink density -> lower Q.
    """
    _positive("dry_mass_g", dry_mass_g)
    if swollen_mass_g < dry_mass_g:
        raise ValueError("swollen_mass_g cannot be less than dry_mass_g")
    return (swollen_mass_g - dry_mass_g) / dry_mass_g


def rubber_volume_fraction(
    dry_mass_g: float,
    swollen_mass_g: float,
    rubber_density_g_cm3: float,
    solvent_density_g_cm3: float,
) -> float:
    """Volume fraction of rubber in the swollen gel, Vr (0 < Vr < 1).

    Vr = (m_dry / rho_rubber) /
         (m_dry / rho_rubber + (m_swollen - m_dry) / rho_solvent)

    Use the density of the rubber phase; for filled compounds this is
    an approximation (see module docstring).
    """
    _positive("dry_mass_g", dry_mass_g)
    _positive("rubber_density_g_cm3", rubber_density_g_cm3)
    _positive("solvent_density_g_cm3", solvent_density_g_cm3)
    if swollen_mass_g < dry_mass_g:
        raise ValueError("swollen_mass_g cannot be less than dry_mass_g")
    v_rubber = dry_mass_g / rubber_density_g_cm3
    v_solvent = (swollen_mass_g - dry_mass_g) / solvent_density_g_cm3
    return v_rubber / (v_rubber + v_solvent)


def crosslink_density(
    vr: float,
    chi: float,
    solvent_molar_volume_cm3_mol: float,
) -> float:
    """Flory-Rehner crosslink density nu (mol/cm^3).

    Parameters
    ----------
    vr : rubber volume fraction in the swollen gel, 0 < vr < 1
    chi : Flory-Huggins interaction parameter for the rubber/solvent
        pair at the test temperature (dimensionless, typically 0.3-0.5
        for a good solvent)
    solvent_molar_volume_cm3_mol : Vs, e.g. toluene ~ 106.3 cm^3/mol
        (molar mass 92.14 g/mol / density 0.867 g/cm^3)
    """
    if not 0.0 < vr < 1.0:
        raise ValueError(f"vr must be between 0 and 1, got {vr}")
    _positive("solvent_molar_volume_cm3_mol", solvent_molar_volume_cm3_mol)
    numerator = -(math.log(1.0 - vr) + vr + chi * vr**2)
    denominator = solvent_molar_volume_cm3_mol * (vr ** (1.0 / 3.0) - vr / 2.0)
    return numerator / denominator


def molecular_weight_between_crosslinks(
    nu_mol_cm3: float, rubber_density_g_cm3: float
) -> float:
    """Average molecular weight between crosslinks, Mc = rho / nu (g/mol).

    Lower Mc = tighter network = harder, less swellable rubber.
    """
    _positive("nu_mol_cm3", nu_mol_cm3)
    _positive("rubber_density_g_cm3", rubber_density_g_cm3)
    return rubber_density_g_cm3 / nu_mol_cm3
