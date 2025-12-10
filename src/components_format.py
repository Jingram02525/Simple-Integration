# src/components_format.py

def greet(name: str) -> str:
    """Simple greeting."""
    name = (name or "").strip() or "friend"
    return f"Hello, {name}!"

def format_sum(a: float, b: float, s: float) -> str:
    """Nice one-liner showing a + b = s."""
    return f"{a} + {b} = {s}"

def format_mean(nums: list[float], m: float) -> str:
    """Nice one-liner for mean."""
    return f"mean({nums}) = {m:.2f}"
