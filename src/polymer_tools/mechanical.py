"""Mechanical testing calculations (ASTM D412/D624/D573)."""

def tensile_strength(peak_load_n: float, width_mm: float, thickness_mm: float) -> float:
    """ASTM D412 tensile strength, MPa."""
    return peak_load_n / (width_mm * thickness_mm)

def tear_strength(peak_load_n: float, thickness_mm: float) -> float:
    """ASTM D624 tear strength, N/mm."""
    return peak_load_n / thickness_mm

def elongation_at_break(extension_mm: float, gauge_length_mm: float) -> float:
    """Elongation at break, %."""
    return 100.0 * extension_mm / gauge_length_mm

def retention(aged: float, unaged: float) -> float:
    """Property retention % after ageing (ASTM D573)."""
    if unaged == 0:
        raise ValueError("unaged value cannot be zero")
    return 100.0 * aged / unaged
