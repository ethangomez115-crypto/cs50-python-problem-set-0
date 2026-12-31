import pytest
from plates import is_valid


@pytest.mark.parametrize("plate", ["CS50", "ECTO88", "NRVOUS", "AB12", "HELLO"])
def test_valid(plate):
    assert is_valid(plate)


@pytest.mark.parametrize(
    "plate",
    ["", "A", "ABCDEFG", "1ABC", "CS05", "CS50P", "PI3.14", "CS,50", "CS 50", "50", "AB0", "A12345", "A1"],
)
def test_invalid(plate):
    assert not is_valid(plate)
