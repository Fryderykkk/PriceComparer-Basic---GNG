import csv
from pathlib import Path
import requests

WATCHLIST = Path(__file__).with_name("watchlist.csv")

def wczytaj_liste(sciezka=WATCHLIST):
    try:
        with open(sciezka, encoding="utf-8-sig", newline="") as plik:
            separator = ";" if ";" in plik.readline() else ","
            plik.seek(0)
            return list(csv.DictReader(plik, delimiter=separator))
    except FileNotFoundError:
        print(f"Brak pliku: {sciezka}")
        return []

def pobierz_strone(url):
    try:
        odpowiedz = requests.get(url, timeout=10)
        odpowiedz.raise_for_status()
        return odpowiedz.text
    except requests.RequestException as blad:
        print(f"Błąd pobierania {url}: {blad}")
        return None