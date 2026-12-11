# Resin Print Manager

Aplikacja konsolowa napisana w języku Python do kompleksowej wyceny wydruków 3D w technologii żywicznej (MSLA/DLP), zarządzania stanem magazynowym żywic oraz generowania ofert dla klientów.

Program został zaprojektowany z myślą o rzeczywistym procesie produkcyjnym druku żywicznego — od bezpośredniego odczytu parametrów z plików slicera Anycubic Photon Workshop (`.pm7m`), przez kalkulację zużycia materiałów eksploatacyjnych i amortyzacji sprzętu, aż po skalowanie robocizny według gabarytu modelu i poziomu detali malowania.

---

## Główne funkcjonalności

- **Import parametrów z plików slicera (`.pm7m`):** automatyczna ekstrakcja objętości zużytej żywicy (ml), wagi wydruku (g), szacowanego czasu naświetlania, liczby warstw oraz oryginalnej nazwy modelu STL bezpośrednio z archiwum projektu (`print_info.json` i `lcd_function.json`), z możliwością ręcznego wprowadzenia danych.
- **Zaawansowany kalkulator kosztów produkcji:**
  - **Materiał:** precyzyjny koszt zużytej żywicy wyliczany na podstawie ceny i pojemności wybranej butelki z magazynu.
  - **Energia elektryczna:** koszt poboru mocy drukarki oraz stacji myjąco-utwardzającej w czasie trwania wydruku.
  - **Eksploatacja i amortyzacja:** rozbicie na materiały zużywalne (alkohol IPA, rękawiczki nitrylowe, ręczniki papierowe, folia ACF/FEP na kadź, woda do płukania) oraz godzinową amortyzację podzespołów mechanicznych (ekran LCD, oś Z).
  - **Robocizna i malowanie (poziomy 1–5):** obróbka post-processingowa (usuwanie podpór, szlifowanie) oraz opcjonalne malowanie w 5-stopniowej skali trudności (od szybkiego podkładu/koloru w sprayu po zaawansowane malowanie pędzlem), skalowane według kategorii gabarytowej modelu (`Small`, `Medium`, `Large`).
  - **Koszty pośrednie i marża:** amortyzacja subskrypcji narzędzi AI oraz konfigurowalny narzut marży.
- **Magazyn żywic:** dodawanie nowych butelek, automatyczne odejmowanie zużytej żywicy po zatwierdzeniu wyceny, ręczne rozliczanie zużycia oraz korekta aktualnego stanu magazynowego z kontrolą pojemności.
- **Historia wycen i statystyki:** zapisywanie historii projektów wraz z datą, podsumowanie łącznego przychodu, potencjalnego zysku oraz identyfikacja najbardziej dochodowego zlecenia.
- **Trwałość danych i eksport ofert:** pełny zapis i odczyt stanu aplikacji w plikach `JSON` oraz generowanie czytelnych kart kalkulacyjnych / ofert dla klienta w formacie `.txt`.

---

## Struktura projektu

Projekt jest podzielony na 5 wyspecjalizowanych modułów oraz katalog roboczy na dane:

```text
Resin Print Manager/
├── main.py            # Punkt wejścia aplikacji, interfejs CLI, menu główne i walidacja danych wejściowych
├── calculator.py      # Logika obliczeniowa kosztów (żywica, prąd, eksploatacja, robocizna, marża)
├── importer.py        # Parser archiwów .pm7m (obsługa zipfile i struktur JSON slicera)
├── inventory.py       # Zarządzanie stanem magazynu żywic oraz generowanie statystyk wycen
├── storage.py         # Obsługa zapisu/odczytu plików JSON oraz eksport ofert do plików .txt
├── data/              # Katalog z bazami danych aplikacji (ignorowany przez Git)
│   ├── config.json    # Konfiguracja stawek bazowych, mnożników i wydajności materiałów
│   ├── resins.json    # Baza butelek żywic i ich aktualnych stanów w ml
│   └── quotes.json    # Historia zapisanych wycen projektów
├── oferty/            # Wyeksportowane oferty tekstowe (.txt) dla klientów
├── .gitignore         # Wykluczenie plików tymczasowych, środowisk wirtualnych i lokalnych danych
└── README.md          # Dokumentacja projektu
