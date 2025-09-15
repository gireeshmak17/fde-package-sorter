# 📦 FDE Package Sorter

## Overview

This project implements a sorting function for packages in a robotic automation factory.  
The function determines whether a package should be **STANDARD**, **SPECIAL**, or **REJECTED** based on its dimensions and mass.

## Rules

- A package is **bulky** if:
  - Volume ≥ 1,000,000 cm³ **or**
  - Any dimension ≥ 150 cm
- A package is **heavy** if mass ≥ 20 kg
- Sorting logic:
  - **STANDARD** → not bulky and not heavy
  - **SPECIAL** → either bulky or heavy
  - **REJECTED** → both bulky and heavy

## Function

```python
def sort(width, height, length, mass) -> str
```
