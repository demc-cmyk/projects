from plates import is_valid
import pytest



def test_start():
    assert is_valid("g1")==False
    assert is_valid("11")==False
    assert is_valid("AA")==True


def test_number_placement():
    assert is_valid("AAA222")==True
    assert is_valid("AAA22A")==False


def test_zero_placement():
    assert is_valid("AAA022")==False
    assert is_valid("AAA202")==True



def test_longueur():
    assert is_valid("GOODBYE")==False
    assert is_valid("CS50")==True

def test_autre():
    assert  is_valid("de,20")==False
    assert is_valid("dem 56")==False

