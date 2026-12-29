"""PriceComparer Basic: menu programu. Uruchom: python src/pricecompare.py"""

from compare import compare_prices
from fetcher import fetch_html, load_watchlist
from parser import parse_prices

MENU = """
Wybierz opcję:
1 - Pobierz HTML dla wszystkich produktów
2 - Przetwórz HTML i wyciągnij ceny
3 - Porównaj ceny między sklepami
4 - Wyjście"""


def main():
    """Wyświetla menu, dopóki użytkownik nie wybierze wyjścia."""
    while True:
        print(MENU)
        choice = input("Twój wybór: ").strip()

        if choice == "1":
            fetch_html(load_watchlist())
        elif choice == "2":
            parse_prices(load_watchlist())
        elif choice == "3":
            compare_prices()
        elif choice == "4":
            print("Do zobaczenia!")
            break
        else:
            print("Niepoprawna opcja")


if __name__ == "__main__":
    main()
