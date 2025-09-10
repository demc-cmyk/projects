import pytest
from datetime import date,timedelta
import inflect
from seasons import get_date,convert

def test_get_date():
    assert get_date("1991-01-01")==(1991,1,1)

def test_invalid_date():
    with pytest.raises(ValueError):
        get_date("july 1,1996")



def test_convert_today():
    """Si la date de naissance est aujourd'hui → 0 minutes."""
    today = date.today()
    result = convert((today.year, today.month, today.day))
    assert result == "Zero minutes"


def test_convert_one_day():
    """Différence d'un jour → 1440 minutes."""
    today = date.today()
    yesterday = today-timedelta(days=1)
    result = convert((yesterday.year, yesterday.month, yesterday.day))
    assert result=="One thousand, four hundred forty minutes"


def test_convert_known_date():
    """Tester une date fixe pour un résultat stable."""
    year,mont,day = (2000, 1, 1)
    today = date.today()
    diff_days = abs((today - date(year,mont,day))).days
    expected_minutes = diff_days * 24 * 60
    p = inflect.engine()
    expected = f"{p.number_to_words(expected_minutes, andword='').capitalize()} minutes"
    assert convert((2000, 1, 1)) == expected
