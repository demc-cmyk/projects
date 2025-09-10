import pytest
from working import convert   # ton fichier s'appelle working.py

def test_valid_inputs():
    # Cas valides attendus
    inputs = [
        "9:00 AM to 5:00 PM",
        "9 AM to 5 PM",
        "9:00 AM to 5 PM",
        "9 AM to 5:00 PM"
    ]
    for s in inputs:
        assert convert(s) == "09:00 to 17:00"


def test_invalid_inputs():
    # Cas invalides qui doivent lever ValueError
    bad_inputs = [
        "9 AM - 5 PM",      # pas "to"
        "13 AM to 5 PM",    # heure invalide
        "9:60 AM to 5 PM",  # minutes invalides
        "9 AM 5 PM",        # mauvais format
        "random text"
    ]
    for s in bad_inputs:
        with pytest.raises(ValueError):
            convert(s)
