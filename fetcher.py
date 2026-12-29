import csv
from pathlib import Path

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