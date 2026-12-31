import pytest
from twttr import shorten


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("Twitter", "Twttr"), ("What's your name?", "Wht's yr nm?"),
        ("CS50", "CS50"), ("AEIOUaeiou", ""), ("rhythm", "rhythm"),
        ("Hello, World!", "Hll, Wrld!"),
    ],
)
def test_shorten(word, expected):
    assert shorten(word) == expected
