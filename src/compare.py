"""Porównuje ceny produktów zapisane w data/prices.csv."""

import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path

PRICES_FILE = Path(__file__).resolve().parent.parent / "data" / "prices.csv"


def load_prices(path=PRICES_FILE):
    """Wczytuje ceny i grupuje je po sku: {sku: {sklep: cena}}."""
    products = {}
    with open(path, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            try:
                price = Decimal(row["price"])
            except (InvalidOperation, TypeError):
                print(f"Pomijam błędną cenę: {row['site']} {row['sku']}")
                continue
            products.setdefault(row["sku"], {})[row["site"]] = price
    return products


def describe_product(sku, prices):
    """Zwraca jedną linię wyniku dla produktu."""
    listing = ", ".join(f"{site}={price}" for site, price in prices.items())
    if len(prices) < 2:
        return f"Produkt {sku}: {listing} -> brak ceny w drugim sklepie"

    cheapest = min(prices, key=prices.get)
    difference = max(prices.values()) - prices[cheapest]
    if difference == 0:
        return f"Produkt {sku}: {listing} -> CENA TAKA SAMA"
    return (
        f"Produkt {sku}: {listing} -> "
        f"TAŃSZY: {cheapest} (różnica {difference})"
    )


def compare_prices(path=PRICES_FILE):
    """Wypisuje porównanie cen wszystkich produktów."""
    try:
        products = load_prices(path)
    except FileNotFoundError:
        print(f"Brak pliku {path.name}. Najpierw wybierz opcję 2.")
        return

    if not products:
        print("Plik prices.csv nie zawiera żadnych cen.")
        return

    for sku, prices in products.items():
        print(describe_product(sku, prices))


if __name__ == "__main__":
# Próba na zmyślonych cenach. Menu korzysta z prawdziwego prices.csv.
    compare_prices(PRICES_FILE.with_name("prices_fake.csv"))
