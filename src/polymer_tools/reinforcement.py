"""Filler volume fraction and hydrodynamic reinforcement (Guth-Gold).

A recipe is written in phr (parts by mass per 100 parts rubber), but
reinforcement, hardness and viscosity respond to how much *volume* the
filler occupies, not how much it weighs. 50 phr of carbon black
(density ~1.8 g/cm3) in NR (~0.93 g/cm3) is only about a fifth of the
compound by volume - which is why phr alone misleads when you swap
filler grades or compare a black-filled compound with a silica or
mineral-filled one at the "same" loading.

This module converts a phr recipe plus ingredient densities into
volume fractions and compound density, then estimates the small-strain
modulus increase from rigid filler with the Guth-Gold equation:

    E / E0 = 1 + 2.5*phi + 14.1*phi**2

where phi is the filler volume fraction and E0 the gum (unfilled)
modulus. The 2.5*phi term is Einstein's result for dilute rigid
spheres; the quadratic term is Guth and Gold's empirical extension to
concentrated, interacting filler.

Honest limits - read before quoting a number:
- Guth-Gold is a *hydrodynamic* estimate. It ignores filler-polymer
  bonding, bound rubber, filler structure (DBP absorption) and the
  filler network (Payne effect), all of which raise real reinforcement
  well above this curve for a reinforcing black like N330. Treat the
  result as a lower-bound baseline for comparing loadings, not a
  prediction of your tensile modulus.
- It is a small-strain, linear-viscoelastic relation. It says nothing
  about tensile strength, tear, abrasion or elongation at break.
- Densities matter and vary by grade/supplier. The defaults you pass
  in should be your actual ingredient densities; typical values
  (NR 0.93, EPDM 0.86, N330 1.80, ZnO 5.6, sulphur 2.07 g/cm3) are
  starting points, not constants of nature.
- Volume additivity is assumed (no volume change on mixing).

References: Guth & Gold, Phys. Rev. 53, 322 (1938);
Einstein, Ann. Phys. 19, 289 (1906); ASTM D297 (rubber densities).
"""

from __future__ import annotations

__all__ = [
    "volume_fractions",
    "compound_density",
    "filler_volume_fraction",
    "guth_gold_modulus_ratio",
]


def _validate(recipe_phr: dict, densities_g_cm3: dict) -> None:
    if not recipe_phr:
        raise ValueError("recipe_phr must not be empty")
    missing = [k for k in recipe_phr if k not in densities_g_cm3]
    if missing:
        raise ValueError(f"missing densities for: {', '.join(sorted(missing))}")
    for name, phr in recipe_phr.items():
        if phr < 0:
            raise ValueError(f"phr for {name} must be >= 0, got {phr}")
        if densities_g_cm3[name] <= 0:
            raise ValueError(f"density for {name} must be positive")


def volume_fractions(recipe_phr: dict, densities_g_cm3: dict) -> dict:
    """Each ingredient's volume fraction (0..1) in the compound.

    Volume of an ingredient is proportional to phr / density, so the
    fractions follow directly from the recipe once densities are known.
    """
    _validate(recipe_phr, densities_g_cm3)
    volumes = {k: phr / densities_g_cm3[k] for k, phr in recipe_phr.items()}
    total = sum(volumes.values())
    if total <= 0:
        raise ValueError("total compound volume must be positive")
    return {k: v / total for k, v in volumes.items()}


def compound_density(recipe_phr: dict, densities_g_cm3: dict) -> float:
    """Compound specific gravity (g/cm3) from the phr recipe.

    Total mass (sum of phr) divided by total volume (sum of phr/density).
    Use it for part-weight and cost-per-litre estimates before moulding.
    """
    _validate(recipe_phr, densities_g_cm3)
    total_volume = sum(phr / densities_g_cm3[k] for k, phr in recipe_phr.items())
    if total_volume <= 0:
        raise ValueError("total compound volume must be positive")
    return sum(recipe_phr.values()) / total_volume


def filler_volume_fraction(
    recipe_phr: dict, densities_g_cm3: dict, filler_names: list
) -> float:
    """Combined volume fraction phi of the named filler ingredient(s)."""
    fractions = volume_fractions(recipe_phr, densities_g_cm3)
    unknown = [k for k in filler_names if k not in fractions]
    if unknown:
        raise ValueError(f"filler not in recipe: {', '.join(sorted(unknown))}")
    return sum(fractions[k] for k in filler_names)


def guth_gold_modulus_ratio(phi: float) -> float:
    """E/E0 = 1 + 2.5*phi + 14.1*phi^2 for rigid filler at volume fraction phi."""
    if not 0.0 <= phi < 1.0:
        raise ValueError(f"phi must be in [0, 1), got {phi}")
    return 1.0 + 2.5 * phi + 14.1 * phi**2
