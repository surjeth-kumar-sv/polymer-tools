"""Rubber formulation calculations (phr system)."""

def phr_to_grams(formulation_phr: dict, rubber_grams: float = 100.0) -> dict:
    """Convert a phr recipe to gram weights for a batch."""
    if rubber_grams <= 0:
        raise ValueError("rubber_grams must be positive")
    return {k: round(v * rubber_grams / 100.0, 4) for k, v in formulation_phr.items()}

def formulation_percentages(formulation_phr: dict) -> dict:
    """Each ingredient as wt% of total compound."""
    total = sum(formulation_phr.values())
    return {k: round(100.0 * v / total, 2) for k, v in formulation_phr.items()}
