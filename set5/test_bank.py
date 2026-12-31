import pytest
from bank import value


@pytest.mark.parametrize(
    ("greeting", "expected"),
    [
        ("hello", 0), ("Hello there", 0), ("hello, Newman", 0),
        ("hi", 20), ("How are you?", 20), ("hey", 20),
        ("good morning", 100), ("What's up?", 100), ("", 100),
    ],
)
def test_value(greeting, expected):
    assert value(greeting) == expected
