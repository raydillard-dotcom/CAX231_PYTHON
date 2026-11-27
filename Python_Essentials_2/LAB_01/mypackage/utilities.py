
import math


def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    cleaned_name = name.strip()
    return f"Hello, {cleaned_name}! Welcome."


def factorial(n: int) -> int:
    """Return the factorial of a non-negative integer n."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer.")
    if n < 0:
        raise ValueError("n must be a non-negative integer.")
    return math.factorial(n)