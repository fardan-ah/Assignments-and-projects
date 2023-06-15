from jar import Jar
import pytest


def test_init():
    # Should raise ValueError if given capacity is a non-negative integer
    with pytest.raises(ValueError):
        jar = Jar(-1)

    jar_2 = Jar(2)
    assert jar_2.__init__() == Jar(2)



def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    with pytest.raises(ValueError):
        jar = Jar(4)
        jar.deposit(5)
        
    assert str
"""

def test_withdraw():
    ...
"""