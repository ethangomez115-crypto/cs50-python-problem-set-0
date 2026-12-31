import pytest
from working import convert


@pytest.mark.parametrize(
    ("time_range", "expected"),
    [
        ("9 AM to 5 PM", "09:00 to 17:00"),
        ("9:00 AM to 5:00 PM", "09:00 to 17:00"),
        ("8 PM to 8 AM", "20:00 to 08:00"),
        ("8:00 PM to 8:00 AM", "20:00 to 08:00"),
        ("12 AM to 12 PM", "00:00 to 12:00"),
        ("12:00 AM to 12:00 PM", "00:00 to 12:00"),
        ("1 AM to 1 PM", "01:00 to 13:00"),
    ],
)
def test_convert_valid(time_range, expected):
    assert convert(time_range) == expected


@pytest.mark.parametrize(
    "time_range",
    [
        "8:60 AM to 4:60 PM", "9AM to 5PM", "09 AM to 5:001 PM",
        "09:00 to 17:00", "9 AM - 5 PM", "10:7 AM to 5:1 PM",
        "13 PM to 5 PM", "9 AM to 0 PM",
    ],
)
def test_convert_invalid(time_range):
    with pytest.raises(ValueError):
        convert(time_range)
