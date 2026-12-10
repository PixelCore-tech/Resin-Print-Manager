import json
import os


def wczytaj_dane(sciezka_pliku, domyslna_wartosc):
    """
    Wczytuje dane z pliku JSON. Jeśli plik nie istnieje lub jest uszkodzony,
    bezpiecznie zwraca wartość domyślną.

    :param sciezka_pliku: Ścieżka do pliku JSON.
    :param domyslna_wartosc: Wartość zwracana w przypadku braku pliku lub błędu.
    :return: Wczytane dane (lista lub słownik) albo wartość domyślna.
    """
    try:
        with open(sciezka_pliku, 'r', encoding='utf-8') as plik:
            return json.load(plik)
    except (FileNotFoundError, json.JSONDecodeError, IOError):
        return domyslna_wartosc


def zapisz_dane(sciezka_pliku, dane):
    """
    Zapisuje dane do pliku JSON, tworząc wcześniej brakujące foldery.

    :param sciezka_pliku: Ścieżka do pliku JSON.
    :param dane: Dane (lista lub słownik) do zapisania.
    :return: True w przypadku powodzenia, False w przypadku błędu zapisu.
    """
    try:
        folder = os.path.dirname(sciezka_pliku)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(sciezka_pliku, 'w', encoding='utf-8') as plik:
            json.dump(dane, plik, ensure_ascii=False, indent=4)
        return True
    except IOError:
        return False


def eksportuj_oferte_txt(wycena, sciezka_wynikowa):
    """
    Eksportuje czytelny kosztorys wyceny do pliku tekstowego (.txt).

    :param wycena: Słownik zawierający szczegóły wyceny.
    :param sciezka_wynikowa: Ścieżka docelowa pliku tekstowego.
    :return: True w przypadku powodzenia, False w przypadku błędu zapisu.
    """
    try:
        folder = os.path.dirname(sciezka_wynikowa)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(sciezka_wynikowa, 'w', encoding='utf-8') as plik:
            plik.write("Karta Wyceny Druku 3D\n")
            plik.write("======================\n\n")
            plik.write(f"Nazwa projektu:      {wycena.get('nazwa_projektu', 'Brak nazwy')}\n")
            plik.write(f"Koszt żywicy:        {wycena.get('koszt_zywicy', 0):.2f} PLN\n")
            plik.write(f"Koszt prądu:         {wycena.get('koszt_pradu', 0):.2f} PLN\n")
            plik.write(f"Koszt robocizny:     {wycena.get('koszt_robocizny', 0):.2f} PLN\n")
            plik.write(f"Narzut AI:           {wycena.get('narzut_ai', 0):.2f} PLN\n")
            plik.write(f"Koszty eksploatacji: {wycena.get('koszt_eksploatacja', 0):.2f} PLN\n")
            plik.write("----------------------\n")
            plik.write(f"Koszty firmy:        {wycena.get('koszt_wlasny', 0):.2f} PLN\n")
            plik.write(f"Cena dla klienta:    {wycena.get('cena_dla_klienta', 0):.2f} PLN\n")
            plik.write(f"Czysty zysk:         {wycena.get('zysk', 0):.2f} PLN\n")
        return True
    except IOError:
        return False