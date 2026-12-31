import pytest
from numb3rs import validate


@pytest.mark.parametrize("ip", ["127.0.0.1", "255.255.255.255", "140.247.235.144", "0.0.0.0"])
def test_valid_addresses(ip):
    assert validate(ip) is True


@pytest.mark.parametrize(
    "ip",
    [
        "256.255.255.255", "64.128.256.512", "8.8.8", "10.10.10.10.10",
        "2001:0db8:85a3:0000:0000:8a2e:0370:7334", "cat", "1.1.1.11111",
        "000.000.001.010", "1.2.3.04",
    ],
)
def test_invalid_addresses(ip):
    assert validate(ip) is False
