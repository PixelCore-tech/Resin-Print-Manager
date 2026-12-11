from datetime import datetime
import calculator
import importer
import inventory
import storage

SCIEZKA_CONFIG = "data/config.json"
SCIEZKA_ZYWICE = "data/resins.json"
SCIEZKA_WYCENY = "data/quotes.json"

DOMYSLNY_CONFIG = {
    "cena_kwh": 1.15,
    "cena_wody_m3": 19.95,
    "ilość_wody_na_wydruk_l": 5,
    "moc_zestawu_w": 160,
    "koszt_obrobki": 15.0,
    "cena_puszki_spray": 80.0,
    "wydajnosc_spray_small": 23,
    "cena_farbki_50ml": 30.0,
    "wydajnosc_farbki_small": 12,
    "bazowa_stawka_malowania": 5.0,
    "mnoznik_rozmiar_small": 1.1,
    "mnoznik_rozmiar_medium": 1.5,
    "mnoznik_rozmiar_large": 2.5,
    "mnoznik_rozmiar_super_large": 4,
    "mnoznik_malowania_1": 1.1,
    "mnoznik_malowania_2": 1.6,
    "mnoznik_malowania_3": 2,
    "mnoznik_malowania_4": 2.5,
    "mnoznik_malowania_5": 3,
    "abonament_ai": 100.0,
    "szacowana_liczba_wydrukow": 5,
    "marza_procent": 30.0,
    "koszt_ipa_na_wydruk": 2.0,
    "koszt_rekawiczki_i_papier": 2.4,
    "koszt_folii_na_wydruk": 2.5,
    "amortyzacja_drukarki_h": 0.3
}

def pobierz_liczbe(komunikat, typ=float, min_wartosc=0, domyslna=None):
    """

    Pobiera liczbę z konsoli z obsługą błędów ValueError oraz wartością domyślną

    """
    while True:
        wejscie = input(komunikat).strip().replace(",", ".")
        if wejscie == "" and domyslna is not None:
            return domyslna
        try:
            wartosc = typ(wejscie)
            if wartosc < min_wartosc:
                print(f"Wartość nie może być mniejsza niż {min_wartosc}.")
                continue
            return wartosc
        except ValueError:
            print("Błąd: podaj poprawną wartość liczbową.")

def pobierz_tak_nie(komunikat):
    """

    Zwraca True dla 't'/'tak' lub False dla 'n'/'nie'
    
    """
    while True:
        odpowiedz = input(komunikat).strip().lower()
        if odpowiedz in ("t", "tak"):
            return True
        if odpowiedz in ("n", "nie"):
            return False
        print("Wpisz 't' (tak) lub 'n' (nie).")

def wybierz_kategorie_rozmiaru():
    print("\nWybierz gabaryt modelu:")
    print("1. Small  (małe figurki, piechota)")
    print("2. Medium (większe figurki na stół, bohaterowie, potwory)")
    print("3. Large  (pojazdy, mechy, Figury dekoracyjne)")
    print("4. Super Large (Objekty Dekoracyjne Używac tylko do ogromnych objektów)")
    kategorie = {1: "small", 2: "medium", 3: "large", 4: "super_large"}
    while True:
        wybor = pobierz_liczbe("Wybór (1-4): ", int, 1)
        if wybor in kategorie:
            return kategorie[wybor]
        print("Wybierz liczbę od 1 do 4.")

def zarzadzaj_magazynem(zywic):
    """
    Obsługuje dodawanie, aktualizowanie, usuwaniei zużywanie żwyic w magazynie. Zwraca zaktualizowaną listę żywic.
    
    """
    while True:
        print("\nMagazyn żywic:")
        if not zywic:
            print("Brak żywic w magazynie.")
        else:
            print("-"*30)
            print(inventory.Podaj_dostępne_zywice(zywic))
            print("-"*30)
        print("\nOpcje:\n1. Dodaj nową żywicę\n2. Zużyj żywicę\n3. Zaktualizuj stan żywicy\n4. Usuń żywicę\n5. Powrót do menu głównego")
        wybor = pobierz_liczbe("Wybierz opcję: ", int, 1)

        if wybor == 1:
            nazwa = input("Podaj nazwę nowej żywicy: ")
            pojemnosc_ml = pobierz_liczbe("Podaj pojemność butelki w ml: ", float, 1)
            cena_butelki = pobierz_liczbe("Podaj cenę butelki w PLN: ", float, 0)
            inventory.dodaj_zywice(zywic, nazwa, pojemnosc_ml, cena_butelki)
            storage.zapisz_dane(SCIEZKA_ZYWICE, zywic)
            print(f"Dodano żywicę '{nazwa}' do magazynu.")
            continue

        elif wybor == 2:
            if not zywic:
                print("Brak żywic do zużycia.")
                continue
            index = pobierz_liczbe("Podaj numer żywicy do zużycia: ", int, 1) - 1
            if index < 0 or index >= len(zywic):
                print("Nieprawidłowy numer żywicy.")
                continue
            ilosc_ml = pobierz_liczbe("Podaj ilość ml do zużycia: ", float, 0)
            sukces, komunikat = inventory.zuzyj_zywice(zywic, index, ilosc_ml)
            print(komunikat)
            if sukces:
                storage.zapisz_dane(SCIEZKA_ZYWICE, zywic)
                print("Zaktualizowano magazyn żywic.")
                continue

        elif wybor == 3:
            if not zywic:
                print("Brak żywic do aktualizacji.")
                continue
            print("\nAktualny stan żywic:")
            print(inventory.Podaj_dostępne_zywice(zywic))
            index = pobierz_liczbe("Podaj numer żywicy do aktualizacji: ", int, 1) - 1
            if index < 0 or index >= len(zywic):
                print("Nieprawidłowy numer żywicy.")
                continue
            nowy_stan_ml = pobierz_liczbe("Podaj nowy stan żywicy w ml: ", float, 0)
            zywica = zywic[index]
            if nowy_stan_ml > zywica['pojemnosc_butelki_ml']:
                print(f"Nowy stan nie może przekraczać pojemności butelki ({zywica['pojemnosc_butelki_ml']} ml).")
                continue
            zywica['aktualny_stan_ml'] = round(nowy_stan_ml, 2)
            storage.zapisz_dane(SCIEZKA_ZYWICE, zywic)
            print(f"Zaktualizowano stan żywicy '{zywica['nazwa']}' do {nowy_stan_ml} ml.")

        elif wybor == 4:
            if not zywic:
                print("Brak żywic do usunięcia.")
                continue
            print("\nAktualny stan żywic:")
            print(inventory.Podaj_dostępne_zywice(zywic))
            index = pobierz_liczbe("Podaj numer żywicy do usunięcia: ", int, 1) - 1
            if index < 0 or index >= len(zywic):
                print("Nieprawidłowy numer żywicy.")
                continue
            zywica = zywic.pop(index)
            storage.zapisz_dane(SCIEZKA_ZYWICE, zywic)
            print(f"Usunięto żywicę '{zywica['nazwa']}' z magazynu.")

        elif wybor == 5:
            break

        else:
            print("Nieprawidłowa opcja. Wybierz ponownie.")
    print("\nPowrót do menu głównego.")
    wyswietl_menu()
    

def wyswietl_menu():
    print("\nMenu:\n1. zarządzaj magazynem\n2. Wycena projektu\n3. Generuj statystyki\n4. Zapisz dane\n5. Wczytaj dane\n6. Eksportuj ofertę do pliku tekstowego\n7. Wyjście")

def obsluz_nowa_wycene(zywic, wyceny, config):
    """

    Obsługuje proces tworzenia nowej wyceny projektu.
    
    """
    print("\nTworzenie nowej wyceny projektu:")
    print("-"*30)
    if not zywic: print("Brak żywic..."); return
    print(inventory.Podaj_dostępne_zywice(zywic))
    print("-"*30)
    while True:
        pobierz_index_zywicy = pobierz_liczbe("Podaj numer żywicy, której chcesz użyć do wyceny: ", int, 1) - 1
        if pobierz_index_zywicy < 0 or pobierz_index_zywicy >= len(zywic):
            print("Nieprawidłowy numer żywicy. Spróbuj ponownie.")
            continue
        break
    wybrana_zywica = zywic[pobierz_index_zywicy]
    pobierz_plik = pobierz_tak_nie("Czy chcesz wczytać parametry z pliku .pm7m? (tak/nie)")
    if pobierz_plik:
        sciezka_pliku = input("Podaj ścieżkę do pliku .pm7m: ")
        dane_pliku, blad = importer.wczytaj_parametry_pm7m(sciezka_pliku)
        if dane_pliku:
            ilosc_ml = dane_pliku['ilosc_ml']
            pobierz_czas_h = dane_pliku['czas_druku_h']
            nazwa_projektu = dane_pliku['nazwa_projektu']
        if blad:
            print(f"Błąd podczas wczytywania parametrów: {blad}, kontynuujemy ręczne wprowadzanie danych.")
            ilosc_ml = pobierz_liczbe("Podaj ilość ml żywicy użytej do wydruku: ", float, 0)
            pobierz_czas_h = pobierz_liczbe("Podaj czas druku w godzinach: ", float, 0)
            nazwa_projektu = input("Podaj nazwę projektu: ")
    else:
        ilosc_ml = pobierz_liczbe("Podaj ilość ml żywicy użytej do wydruku: ", float, 0)
        pobierz_czas_h = pobierz_liczbe("Podaj czas druku w godzinach: ", float, 0)
        nazwa_projektu = input("Podaj nazwę projektu: ")
    czy_malowany = pobierz_tak_nie("Czy model ma być malowany? (tak/nie): ")
    if czy_malowany:
        while True:
            print("\nWybierz poziom detaliczności malowania (1-5):")
            print("1 - Podkład / kolor bazowy (cały model w 1 kolorze ze sprayu)")
            print("2 - Podstawowy (kolor bazowy + 2-3 główne kolory, bez cieniowania)")
            print("3 - Tabletop Standard (pełne malowanie wszystkich elementów, bez shade'ów)")
            print("4 - Detaliczny (cieniowanie shade'ami, rozjaśnienia i drobne detale)")
            print("5 - Supoer Detaliczny! (zaawansowane blendowanie, Dodanie efektów, pełny detal)")
            poziom_malowania = pobierz_liczbe("Twój wybór (1-5): ", int, 1)
            if poziom_malowania in [1, 2, 3, 4, 5]:
                break
            print("\nNieprawidłowy poziom malowania. Wybierz 1, 2, 3, 4 lub 5")
    else:
        poziom_malowania = 0
    kategoria_rozmiaru = wybierz_kategorie_rozmiaru()
    marza_procent = pobierz_liczbe("Podaj marże w procentach: ", float, 0, domyslna=config['marza_procent'])
    koszt_zywicy = calculator.Oblicz_koszt_zywicy(ilosc_ml, wybrana_zywica['cena_butelki'], wybrana_zywica['pojemnosc_butelki_ml'])
    koszt_pradu = calculator.Oblicz_koszt_pradu(pobierz_czas_h, config['moc_zestawu_w'], config['cena_kwh'])    
    koszt_wody = calculator.Oblicz_koszt_wody(config['ilość_wody_na_wydruk_l'], config['cena_wody_m3'])
    koszt_robocizny = calculator.Oblicz_robocizne(czy_malowany, poziom_malowania, kategoria_rozmiaru, config)
    narzut_ai = calculator.Oblicz_narzut_ai(config)
    koszt_eksploatacji = calculator.Oblicz_koszt_eksploatacji(pobierz_czas_h, config)
    wynik_koncowa = calculator.generuj_cene_koncowa(koszt_zywicy, koszt_pradu, koszt_robocizny["koszt_robocizny"], narzut_ai, koszt_eksploatacji, marza_procent, config, koszt_wody, koszt_robocizny['koszt_farb'])
    print(f"\nWycena projektu '{nazwa_projektu}':")
    print(f"Koszt żywicy: {koszt_zywicy:.2f} zł")
    print(f"Koszt prądu: {koszt_pradu:.2f} zł")
    print(f"Koszt wody: {koszt_wody:.2f} zł")
    print(f"Koszt robocizny: {koszt_robocizny['koszt_robocizny']:.2f} zł")
    print(f"Narzut AI: {narzut_ai:.2f} zł") 
    print(f"Koszt eksploatacji: {koszt_eksploatacji:.2f} zł")
    print(f"Koszt Farb: {koszt_robocizny['koszt_farb']:.2f} zł") 
    print(f"Marża: {marza_procent:.2f}%\n")
    print(f"-"*50)
    print(f"\nKoszty poniesione: {wynik_koncowa['koszt_wlasny']:.2f} zł")
    print(f"Potencjalny zysk: {wynik_koncowa['zysk']:.2f} zł")
    print(f"Cena dla klienta: {wynik_koncowa['cena_dla_klienta']:.2f} zł\n")
    print(f"-"*50)
    if pobierz_tak_nie("\nCzy zapisać tę wycenę w historii? (t/n): "):
        rekord_wyceny = {
            "data": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "nazwa_projektu": nazwa_projektu,
            "zywica": wybrana_zywica['nazwa'],
            "ilosc_ml": ilosc_ml,
            "koszt_zywicy": round(koszt_zywicy, 2),
            "koszt_pradu": round(koszt_pradu, 2),
            "koszt_robocizny": round(koszt_robocizny["koszt_robocizny"], 2),
            "koszt_farb": round(koszt_robocizny["koszt_farb"], 2),
            "narzut_ai": round(narzut_ai, 2),
            "koszt_eksploatacja": koszt_eksploatacji,
            "marza_procent": marza_procent,
            "koszt_wlasny": wynik_koncowa['koszt_wlasny'],
            "cena_dla_klienta": wynik_koncowa['cena_dla_klienta'],
            "zysk": wynik_koncowa['zysk']
        }
        wyceny.append(rekord_wyceny)
        if storage.zapisz_dane(SCIEZKA_WYCENY, wyceny):
            print("Zapisano wycenę do pliku quotes.json.")

    if pobierz_tak_nie("Czy odjąć zużytą żywicę ze stanu magazynowego? (t/n): "):
        sukces, komunikat = inventory.zuzyj_zywice(zywic, pobierz_index_zywicy, ilosc_ml)
        print(komunikat)
        if sukces:
            storage.zapisz_dane(SCIEZKA_ZYWICE, zywic)
    print("\nPowrót do menu głównego.")
    

def edytuj_config(config):
    print("Edytuj konfigurację:")
    for klucz, wartosc in config.items():
        nowa_wartosc = input(f"{klucz} (obecnie: {wartosc}): ")
        if nowa_wartosc:
            try:
                config[klucz] = float(nowa_wartosc)
            except ValueError:
                print(f"Nieprawidłowa wartość dla {klucz}. Pozostawiono poprzednią wartość: {wartosc}.")

def main():
    config = storage.wczytaj_dane(SCIEZKA_CONFIG, DOMYSLNY_CONFIG.copy())
    zywic = storage.wczytaj_dane(SCIEZKA_ZYWICE, [])
    wyceny = storage.wczytaj_dane(SCIEZKA_WYCENY, [])

    # Jeśli config.json jeszcze nie istniał, tworzymy go od razu przy starcie
    storage.zapisz_dane(SCIEZKA_CONFIG, config)
    
    while True:
        wyswietl_menu()
        wybor = pobierz_liczbe("Wybierz opcję: ", int, 1)
        if wybor == 1:
            zarzadzaj_magazynem(zywic)
        elif wybor == 2:
            obsluz_nowa_wycene(zywic, wyceny, config)
        elif wybor == 3:
            print(inventory.generuj_statystyki_wycen(wyceny))
        elif wybor == 4:
            storage.zapisz_dane(SCIEZKA_CONFIG, config)
            storage.zapisz_dane(SCIEZKA_ZYWICE, zywic)
            storage.zapisz_dane(SCIEZKA_WYCENY, wyceny)
            print("Zapisano wszystkie dane.")
        elif wybor == 5:
            config = storage.wczytaj_dane(SCIEZKA_CONFIG, DOMYSLNY_CONFIG.copy())
            zywic = storage.wczytaj_dane(SCIEZKA_ZYWICE, [])
            wyceny = storage.wczytaj_dane(SCIEZKA_WYCENY, [])
            print("Wczytano wszystkie dane.")
        elif wybor == 6:
            if not wyceny:
                print("Brak wycen do eksportu.")
                continue

            print("\nDostępne wyceny do eksportu:")
            for i, w in enumerate(wyceny, start=1):
                print(f"{i}. {w.get('nazwa_projektu', 'Brak nazwy')} ({w.get('cena_dla_klienta', 0):.2f} zł)")

            index = pobierz_liczbe("Wybierz numer wyceny do eksportu: ", int, 1) - 1
            if index < 0 or index >= len(wyceny):
                print("Nieprawidłowy numer wyceny.")
                continue

            wybrana_wycena = wyceny[index]
            nazwa_pliku = input("Podaj nazwę pliku do eksportu (np. oferta.txt): ").strip()
            if not nazwa_pliku.endswith(".txt"):
                nazwa_pliku += ".txt"

            if storage.eksportuj_oferte_txt(wybrana_wycena, f"oferty/{nazwa_pliku}"):
                print(f"Wyeksportowano ofertę do pliku oferty/{nazwa_pliku}.")
            else:
                print("Wystąpił błąd podczas eksportu oferty.")
        elif wybor == 7:
            print("Zakończono działanie programu.")
            break
        else:
            print("Nieprawidłowa opcja. Wybierz ponownie.")
       


if __name__ == "__main__":
    main()