import pytest
from jar import Jar


def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0


def test_init_custom_capacity():
    jar = Jar(5)
    assert jar.capacity == 5
    assert jar.size == 0


def test_init_invalid_capacity():
    with pytest.raises(ValueError):
        Jar(-1)


def test_str():
    jar = Jar(3)
    assert str(jar) == ""
    jar.deposit(2)
    assert str(jar) == "🍪🍪"


def test_deposit():
    jar = Jar(3)
    jar.deposit(2)
    assert jar.size == 2


def test_deposit_too_many():
    jar = Jar(2)
    with pytest.raises(ValueError):
        jar.deposit(3)


def test_withdraw():
    jar = Jar(4)
    jar.deposit(3)
    jar.withdraw(2)
    assert jar.size == 1


def test_withdraw_too_many():
    jar = Jar(2)
    jar.deposit(1)
    with pytest.raises(ValueError):
        jar.withdraw(2)
