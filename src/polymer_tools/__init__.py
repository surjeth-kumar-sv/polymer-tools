"""polymer-tools: rubber compounding and ASTM testing calculations."""
from .compounding import phr_to_grams, formulation_percentages
from .cure import cure_rate_index, reversion, torque_rise, cure_degree
from .mechanical import tensile_strength, tear_strength, elongation_at_break, retention
from .ageing import acceleration_factor, equivalent_service_days, activation_energy, q10
from .swelling import swelling_ratio, rubber_volume_fraction, crosslink_density, molecular_weight_between_crosslinks

__version__ = "0.1.0"
__all__ = ["phr_to_grams", "formulation_percentages", "cure_rate_index", "reversion",
           "torque_rise", "cure_degree", "tensile_strength", "tear_strength",
           "elongation_at_break", "retention", "acceleration_factor",
           "equivalent_service_days", "activation_energy", "q10",
           "swelling_ratio", "rubber_volume_fraction", "crosslink_density",
           "molecular_weight_between_crosslinks", "__version__"]
