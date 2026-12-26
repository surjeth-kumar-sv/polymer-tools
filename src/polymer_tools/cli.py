"""CLI demo using NR/EPDM marine fender project data."""
from . import phr_to_grams, tensile_strength, tear_strength, retention, cure_rate_index, reversion

def main() -> None:
    recipe = {"NR": 80, "EPDM": 20, "N330": 50, "Oil": 5, "ZnO": 5, "Stearic": 2,
              "6PPD": 1.5, "Waxes": 2.5, "CBS": 1.0, "Sulphur": 2.0}
    print("Batch for 500 g rubber:", phr_to_grams(recipe, 500))
    print(f"Tensile: {tensile_strength(217, 6.0, 2.034):.2f} MPa")
    print(f"Tear: {tear_strength(104, 2.010):.2f} N/mm")
    print(f"Tensile retention: {retention(16.38, 17.09):.1f}%")
    print(f"CRI: {cure_rate_index(1.56, 4.41):.1f} /min, Reversion: {reversion(18.82, 16.91):.1f}%")

if __name__ == "__main__":
    main()
