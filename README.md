# polymer-tools

[![CI](https://github.com/surjeth-kumar-sv/polymer-tools/actions/workflows/ci.yml/badge.svg)](https://github.com/surjeth-kumar-sv/polymer-tools/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

Rubber compounding and ASTM testing calculations for polymer engineers — built from real NR/EPDM marine fender research data.

## Install
```bash
pip install git+https://github.com/surjeth-kumar-sv/polymer-tools.git
```

## Usage
```python
from polymer_tools import phr_to_grams, retention, cure_rate_index

recipe = {"NR": 80, "EPDM": 20, "N330": 50, "Sulphur": 2.0}
print(phr_to_grams(recipe, rubber_grams=500))
print(retention(aged=16.38, unaged=17.09))   # 95.8% tensile retention
print(cure_rate_index(ts2_min=1.56, t90_min=4.41))  # 35.1 /min
```

## Modules
- `compounding` — phr batch weights, formulation wt%
- `cure` — MDR torque rise, CRI, reversion, cure-degree model (ASTM D5289)
- `mechanical` — tensile (D412), tear (D624), elongation, ageing retention (D573)
- `ageing` — Arrhenius accelerated-ageing lifetime estimation, acceleration factor, Q10
- `swelling` — Flory–Rehner crosslink density & Mc from equilibrium swelling (ASTM D6814)
-  `reinforcement` — filler volume fraction, compound density, Guth-Gold modulus ratio

## Development
```bash
pip install -e . pytest
pytest -q
```

## Links
- [My Portfolio](https://surjeth-portfolio-polished.pages.dev/) · [GitHub Profile](https://github.com/surjeth-kumar-sv)
