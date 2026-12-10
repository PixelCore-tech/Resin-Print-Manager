import json
import os
import zipfile


def wczytaj_parametry_pm7m(sciezka_pliku):
    """
    Otwiera pocięty plik .pm7m (archiwum ZIP z Anycubic Photon Workshop),
    odczytuje z niego wewnętrzny plik print_info.json i zwraca słownik
    z objętością żywicy (ml), czasem druku (w godzinach) oraz liczbą warstw.

    :param sciezka_pliku: Ścieżka do pliku .pm7m
    :return: Krotka (słownik_danych: dict | None, komunikat_bledu: str | None)
    """
    try:
        with zipfile.ZipFile(sciezka_pliku, 'r') as archiwum:
            zawartosc = archiwum.read('print_info.json').decode('utf-8')
            dane = json.loads(zawartosc)

            objetosc_ml = round(float(dane['volume']), 2)
            czas_sekundy = float(dane['print_time'])
            czas_druku_h = round(czas_sekundy / 3600, 2)
            liczba_warstw = int(dane.get('model_layers_count', 0))

            # Wyciągamy nazwę pliku bez rozszerzenia jako domyślną nazwę projektu
            nazwa_pliku = os.path.splitext(os.path.basename(sciezka_pliku))[0]

            return {
                'nazwa_projektu': nazwa_pliku,
                'ilosc_ml': objetosc_ml,
                'czas_druku_h': czas_druku_h,
                'liczba_warstw': liczba_warstw
            }, None

    except FileNotFoundError:
        return None, f"Nie znaleziono pliku: '{sciezka_pliku}'."
    except zipfile.BadZipFile:
        return None, "Podany plik nie jest prawidłowym archiwum .pm7m."
    except KeyError as e:
        return None, f"Plik print_info.json wewnątrz archiwum nie zawiera wymaganego pola: {e}."
    except (json.JSONDecodeError, ValueError):
        return None, "Błąd odczytu lub uszkodzone dane wewnątrz pliku .pm7m."