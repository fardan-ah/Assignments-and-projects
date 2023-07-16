from jar import Jar
import pytest


def test_init():
    # Should raise ValueError if given capacity is a non-negative integer
    with pytest.raises(ValueError):
        jar = Jar(-1)





def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    with pytest.raises(ValueError):
        jar = Jar()
        jar.deposit(15)



def test_withdraw():
    with pytest.raises(ValueError):
        jar = Jar()
        jar.deposit(5)
        jar.withdraw(10)