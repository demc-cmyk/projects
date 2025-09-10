import pytest
import os
import csv
from unittest.mock import patch, MagicMock
import project


# ------------------------------
#       Test get_params
# ------------------------------
@patch("builtins.input", side_effect=["python", "5"])
def test_get_params(mock_input):
    params = project.get_params()
    assert params["q"] == "python"
    assert params["maxResults"] == 5


# ------------------------------
#       Test get_data
# ------------------------------
def test_get_data_success():
    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "items": [
            {
                "volumeInfo": {
                    "title": "Test Book",
                    "authors": ["John Doe"],
                    "publishedDate": "2020"
                }
            }
        ]
    }

    result = project.get_data(fake_response)
    assert isinstance(result, list)
    assert len(result) > 1
    assert result[1]["Titre"] == "Test Book"
    assert result[1]["Auteurs"] == "John Doe"
    assert result[1]["Date"] == "2020"


def test_get_data_error():
    fake_response = MagicMock()
    fake_response.status_code = 404

    result = project.get_data(fake_response)
    assert result[0]["Titre"] == "Erreur"
    assert result[0]["Date"] == 404


# ------------------------------
#        Test get_file
# ------------------------------
@patch("builtins.input", side_effect=["S", "test.csv"])
def test_get_file_save(mock_input):
    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.return_value = {
        "items": [
            {"volumeInfo": {"title": "Book X", "authors": ["Alice"], "publishedDate": "2021"}}
        ]
    }

    # supprimer l’ancien fichier s’il existe
    if os.path.exists("test.csv"):
        os.remove("test.csv")

    project.get_file(fake_response)
    assert os.path.exists("test.csv")

    # Vérifier contenu CSV
    with open("test.csv", newline="", encoding="utf-8") as f:
        lecteur = csv.DictReader(f)
        rows = list(lecteur)
        assert rows[0]["Titre"] == "Book X"
        assert rows[0]["Auteurs"] == "Alice"

    os.remove("test.csv")  # Nettoyage


@patch("builtins.input", side_effect=["N"])  # Tout sauf "S"
def test_get_file_exit(mock_input):
    fake_response = MagicMock()
    fake_response.status_code = 200
    fake_response.json.return_value = {}

    with pytest.raises(SystemExit):
        project.get_file(fake_response)
