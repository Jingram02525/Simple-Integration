# src/components_calc.py
from typing import Iterable

def add(a: float, b: float) -> float:
    """Return a + b."""
    return a + b

def mean(nums: Iterable[float]) -> float:
    """Average of nums; returns 0.0 if empty."""
    nums = list(nums)
    return sum(nums) / len(nums) if nums else 0.0
