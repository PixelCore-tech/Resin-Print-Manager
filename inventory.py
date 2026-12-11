def dodaj_zywice(lista_zywic, nazwa, pojemnosc_ml, cena_butelki):
    """
    Dodaje nową butelkę żywicy do listy magazynowej.
    Rozdziela pojemność nominalną butelki od aktualnego stanu w ml.
    """
    zywica = {
        'nazwa': nazwa,
        'pojemnosc_butelki_ml': pojemnosc_ml,
        'aktualny_stan_ml': pojemnosc_ml,
        'cena_butelki': cena_butelki
    }
    lista_zywic.append(zywica)
    return zywica


def zuzyj_zywice(lista_zywic, index, ilosc_ml):
    """
    Odejmuje zużytą ilość żywicy ze stanu magazynowego.
    Zwraca krotkę: (czy_sukces: bool, komunikat: str).
    """
    if index < 0 or index >= len(lista_zywic):
        return False, f"Nieprawidłowy indeks żywicy."

    zywica = lista_zywic[index]
    if ilosc_ml <= 0:
        return False, f"Ilość zużytej żywicy musi być większa od zera."

    if ilosc_ml > zywica['aktualny_stan_ml']:
        return False, f"Brak wystarczającej ilości żywicy (dostępne: {zywica['aktualny_stan_ml']} ml)."

    zywica['aktualny_stan_ml'] = round(zywica['aktualny_stan_ml'] - ilosc_ml, 2)
    komunikat = f"Zużyto {ilosc_ml} ml żywicy '{zywica['nazwa']}'. Pozostało: {zywica['aktualny_stan_ml']} ml."

    if zywica['aktualny_stan_ml'] < 150:
        komunikat += f" UWAGA: Niski stan żywicy (poniżej 150 ml)!"

    return True, komunikat

def Podaj_dostępne_zywice(lista_zywic):
    """
    Zwraca listę dostępnych żywic z ich aktualnym stanem.
    """
    if not lista_zywic:
        return f"Brak dostępnych żywic."

    wynik = "Dostępne żywice:\n"
    for index, zywica in enumerate(lista_zywic):
        wynik += f"{index + 1}. {zywica['nazwa']} - Aktualny stan: {zywica['aktualny_stan_ml']} ml (Pojemność butelki: {zywica['pojemnosc_butelki_ml']} ml, Cena butelki: {zywica['cena_butelki']:.2f} PLN)\n"
    return wynik

def generuj_statystyki_wycen(lista_wycen):
    """
    Oblicza podsumowanie zapisanych wycen przy użyciu funkcji wbudowanych (len, sum, max).
    """
    liczba_projektow = len(lista_wycen)
    suma_potencjalnego_zysku = sum(wycena.get('zysk', 0) for wycena in lista_wycen)
    laczny_przychod = sum(wycena.get('cena_dla_klienta', 0) for wycena in lista_wycen)
    najdrozsze_zlecenie = max(
        lista_wycen,
        key=lambda wycena: wycena.get('cena_dla_klienta', 0),
        default=None
    )
    print("\n" + "-"*30)
    print("\nStatystyki zapisanych wycen:")
    print(f"\nLiczba projektów: {liczba_projektow}")
    print(f"Łączny przychód: {laczny_przychod:.2f} PLN")
    print(f"Suma potencjalnego zysku: {suma_potencjalnego_zysku:.2f} PLN")
    if najdrozsze_zlecenie:
        print(f"Najdroższe zlecenie: {najdrozsze_zlecenie.get('nazwa_projektu', 'Brak nazwy')} - Cena: {najdrozsze_zlecenie.get('cena_dla_klienta', 0):.2f} PLN - Data: {najdrozsze_zlecenie.get('data', 'Brak daty')}")
    else:
        print("Brak zapisanych wycen.")
    print("\n" + "-"*30)
    return 0