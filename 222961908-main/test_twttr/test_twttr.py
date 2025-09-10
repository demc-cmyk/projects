from twttr import shorten
import pytest

from twttr import shorten

def test_vowel_removal_basic():
    assert shorten("Twitter") == "Twttr"
    assert shorten("AEIOUaeiou") == ""

def test_numbers_kept():

    assert shorten("a1e2i3o4u5") == "12345"
    assert shorten("CS50 2.0") == "CS50 2.0"

def test_punctuation_kept():

    assert shorten("Hello, world!") == "Hll, wrld!"
    assert shorten("a,e.i!o?u") == ",.!?"

def test_preserve_case_no_forced_upper():

    assert shorten("twitter") == "twttr"
    assert shorten("TwItTeR") == "TwtTR"

