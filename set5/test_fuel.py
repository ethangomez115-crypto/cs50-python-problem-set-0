import pytest
from fuel import convert, gauge


@pytest.mark.parametrize(
    ("fraction", "expected"),
    [("1/2", 50), ("1/4", 25), ("3/4", 75), ("1/3", 33), ("2/3", 67)],
)
def test_convert(fraction, expected):
    assert convert(fraction) == expected


@pytest.mark.parametrize("fraction", ["cat/dog", "1/0", "2/1", "-1/2", "1/-2", "1/2/3"])
def test_convert_invalid(fraction):
    with pytest.raises(ValueError):
        convert(fraction)


@pytest.mark.parametrize(
    ("percentage", "expected"),
    [(0, "E"), (1, "E"), (2, "2%"), (50, "50%"), (98, "98%"), (99, "F"), (100, "F")],
)
def test_gauge(percentage, expected):
    assert gauge(percentage) == expected
