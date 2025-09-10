import requests
from tabulate import tabulate
import sys
import os
import csv

def main():
    params = get_params()
    url = "https://www.googleapis.com/books/v1/volumes"
    response = requests.get(url, params=params)
    oeuvres = get_data(response)

    # Afficher joliment avec tabulate
    print(tabulate(oeuvres[1:], headers=oeuvres[0], tablefmt="grid"))

    # Sauvegarde éventuelle dans un fichier CSV
    get_file(response)


def get_params():
    mot_cle = input("Entrez un mot-clé pour rechercher des livres : ")
    max_results = input("Entrez le nombre maximum de résultats à afficher (par défaut 5) : ")
    if not max_results.isdigit():
        max_results = 5
    else:
        max_results = int(max_results)
    params = {"q": mot_cle, "maxResults": max_results}
    return params


def get_data(response):
    if response.status_code == 200:
        data = response.json()
        # Première ligne = en-tête
        oeuvres = [{"Titre": "Titre", "Auteurs": "Auteur(s)", "Date": "Date"}]
        for item in data.get("items", []):
            info = item.get("volumeInfo", {})
            titre = info.get("title", "N/A")
            auteurs = info.get("authors", ["Inconnu"])
            date = info.get("publishedDate", "N/A")
            oeuvres.append({"Titre": titre, "Auteurs": ', '.join(auteurs), "Date": date})

        return oeuvres
    else:
        return [{"Titre": "Erreur", "Auteurs": "N/A", "Date": response.status_code}]


def get_file(response):
    print("👉 Tape 'S' si tu veux sauvegarder ta recherche, ou autre chose pour quitter")
    user = input().strip().upper()
    if user == "S":
        output = input("Donne un nom de fichier CSV pour sauvegarder : ")
        if not os.path.splitext(output)[1] == '.csv':
            print("⚠️ Le fichier doit être au format .csv")
            return
        else:
            colonnes = ["Titre", "Auteurs", "Date"]
            with open(output, 'w', newline="", encoding="utf-8") as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=colonnes)
                writer.writeheader()
                data = get_data(response)[1:]  # On saute la ligne d'en-tête
                writer.writerows(data)
            print(f"✅ Résultats sauvegardés dans {output}")
    else:
        sys.exit("👋 Au revoir !")


if __name__ == '__main__':
    main()
