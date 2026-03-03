# Package Sorting — Smarter Technology Robotic Arm

A function that dispatches packages to the correct stack based on their volume and mass.

## Sorting Rules

| Condition | Stack |
|---|---|
| Not bulky and not heavy | **STANDARD** |
| Bulky or heavy (not both) | **SPECIAL** |
| Both bulky and heavy | **REJECTED** |

**Bulky** — volume (W × H × L) ≥ 1,000,000 cm³, or any single dimension ≥ 150 cm
**Heavy** — mass ≥ 20 kg

## Usage

```python
from sort import sort

sort(10, 10, 10, 5)      # → "STANDARD"
sort(100, 100, 100, 5)   # → "SPECIAL"  (bulky by volume)
sort(10, 10, 10, 20)     # → "SPECIAL"  (heavy)
sort(100, 100, 100, 20)  # → "REJECTED" (both)
```

`sort(width, height, length, mass)` — dimensions in cm, mass in kg.

## Running Tests

```bash
pip install pytest
pytest test_sort.py -v
```
