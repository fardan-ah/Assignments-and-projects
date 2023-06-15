from jar import Jar
import pytest


def test_init():
    jar = Jar()

    # Should raise ValueError if given capacity is non-negative integer
    with pytest.raises(ValueError):
        jar.__init__(-1)

    jar_2 = Jar(2)
    assert jar_2.__init__() == 2

"""
def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    ...


def test_withdraw():
    ...
"""