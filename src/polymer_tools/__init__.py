"""polymer-tools: rubber compounding and ASTM testing calculations."""
from .compounding import phr_to_grams, formulation_percentages
from .cure import cure_rate_index, reversion, torque_rise, cure_degree
from .mechanical import tensile_strength, tear_strength, elongation_at_break, retention

__version__ = "0.1.0"
__all__ = ["phr_to_grams", "formulation_percentages", "cure_rate_index", "reversion",
           "torque_rise", "cure_degree", "tensile_strength", "tear_strength",
           "elongation_at_break", "retention", "__version__"]
