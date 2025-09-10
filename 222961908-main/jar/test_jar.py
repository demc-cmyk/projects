from jar import Jar
import pytest

def test_init():
    with pytest.raises(ValueError):
        Jar(capacity=-2)


def test_str():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(11)
    assert str(jar) == "🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪🍪"


def test_deposit():
    jar=Jar()
    jar.deposit(1)
    assert jar.size==1
    jar.deposit(11)
    assert jar.size==12
    with pytest.raises(ValueError):
        jar.deposit(11)



def test_withdraw():
    jar=Jar(size=5)
    jar.withdraw(1)
    assert jar.size==4
    jar.withdraw(4)
    assert jar.size==0
    with pytest.raises(ValueError):
        jar.withdraw(4)



