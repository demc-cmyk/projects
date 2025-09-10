from bank import value
import pytest
def test_bank_hello():
    assert value("hello boy")==0
    assert value("Hello boy")==0

def test_bank_h():
    assert value("hell boy")==20
    assert value("Hey ")==20

def test_bank():
    assert value("boy")==100
    assert value("Boy")==100
