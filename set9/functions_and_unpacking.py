"""Week 9 practice: type hints, docstrings, and argument unpacking.

Run: python functions_and_unpacking.py
"""


def average(*numbers: float) -> float:
    """Return the average of one or more numbers."""
    if not numbers:
        raise ValueError("Provide at least one number.")
    return sum(numbers) / len(numbers)


def introduce(name: str, city: str) -> str:
    """Create a short introduction."""
    return f"{name} is from {city}."


person = {"name": "Ada", "city": "London"}

print("Average:", average(10, 20, 30))
print(introduce(**person))

first, second, *remaining = [1, 2, 3, 4, 5]
print("First:", first)
print("Second:", second)
print("Remaining:", remaining)
