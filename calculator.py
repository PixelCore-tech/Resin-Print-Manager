def Oblicz_koszt_zywicy(ilosc_ml, cena_butelki, pojemnosc_budelki_ml):
    return (ilosc_ml / pojemnosc_budelki_ml) * cena_butelki

def Oblicz_koszt_pradu(czas_druku_h, moc_w, cena_kwh):
    return (czas_druku_h * moc_w / 1000) * cena_kwh

def Oblicz_koszt_wody(ilosc_litrow, cena_za_m3):
    return (ilosc_litrow / 1000) * cena_za_m3

def Oblicz_koszt_eksploatacji(czas_druku_h, config):
    """
    Oblicza koszt eksploatacji na podstawie czasu druku i kosztów eksploatacji z config.json.
    :param czas_druku_h: float, czas druku w godzinach
    :param config: dict, konfiguracja zawierająca koszty eksploatacji
    :return: float, koszt eksploatacji
    """
    stale_zuzycie = (
        config['koszt_ipa_na_wydruk']
        + config['koszt_rekawiczki_i_papier']
        + config['koszt_folii_na_wydruk']
    )
    amortyzacja = czas_druku_h * config['amortyzacja_drukarki_h']
    return round(stale_zuzycie + amortyzacja, 2)

def Oblicz_robocizne(czy_malowanie, poziom_malowania, kategoria_rozmiaru, config):
    """
    Oblicza koszt robocizny na podstawie wybranej kategorii gabarytowej ('small', 'medium', 'large', 'Super Large'):
    - obróbkę (usuwanie podpór + szlifowanie) skalowaną kategorią wielkości,
    - opcjonalne malowanie (poziomy 1-5) uwzględniające koszt farby w sprayu i detaliczność.
    """
    klucz_rozmiaru = f"mnoznik_rozmiar_{kategoria_rozmiaru.lower()}"
    mnoznik_gabarytu = config.get(klucz_rozmiaru, 1.0)

    # 1. Obróbka (usuwanie podpór + szlifowanie) zależna od wielkości figurki
    koszt_obrobki = (config['koszt_obrobki'] * mnoznik_gabarytu)

    # 2. Malowanie (poziomy 1-5 + koszt farby w sprayu) zależne od wielkości i skali detali
    koszt_malowania = 0.0
    koszt_farby = 0.0
    koszt_farby_spray = 0.0
    if czy_malowanie and 1 <= poziom_malowania <= 5:
        klucz_mnoznika = f"mnoznik_malowania_{poziom_malowania}"
        mnoznik_poziomu = config.get(klucz_mnoznika, 1.0)

        baza_spray = config['cena_puszki_spray'] / config['wydajnosc_spray_small']
        koszt_farby_spray = baza_spray * mnoznik_gabarytu

        if poziom_malowania > 1:
            baza_farbka = config['cena_farbki_50ml'] / config['wydajnosc_farbki_small']
            koszt_farby = baza_farbka * mnoznik_gabarytu
            
        baza_pracy = config['bazowa_stawka_malowania'] * mnoznik_gabarytu
        
        koszt_malowania = (koszt_farby_spray + koszt_farby + baza_pracy) * mnoznik_poziomu

    return{
        "koszt_robocizny": round(koszt_obrobki + koszt_malowania, 2),
        "koszt_farb":  round(koszt_farby_spray + koszt_farby, 2)
    }
    
    

def Oblicz_narzut_ai(config):
    """
    Oblicza narzut AI na podstawie miesięcznego abonamentu i szacowanej liczby wydruków.
    """
    abonament_ai = config['abonament_ai']
    szacowana_liczba_wydrukow = config['szacowana_liczba_wydrukow']
    if szacowana_liczba_wydrukow == 0:
        return 0
    return round(abonament_ai / szacowana_liczba_wydrukow, 2)

def generuj_cene_koncowa(koszt_zywicy, koszt_pradu, koszt_robocizny, narzut_ai, koszt_eksploatacji, marza_procent, config, koszt_wody, koszt_farb):
    """
    Generuje końcową cenę dla klienta na podstawie kosztów i marży
    :param koszt_zywicy: float, koszt zużytej żywicy
    :param koszt_pradu: float, koszt zużytej energii elektrycznej
    :param koszt_robocizny: float, koszt robocizny
    :param narzut_ai: float, narzut AI
    :param koszt_eksploatacji: float, koszt eksploatacji
    :param marza_procent: float, marża wyrażona w procentach jeśli nie jest podana reczenie pobiera z config.json
    :param config: dict, konfiguracja zawierająca marżę
    :return: dict, zawierający koszt własny, cenę dla klienta i zysk
    """
    
    koszt_wlasny = koszt_zywicy + koszt_pradu + narzut_ai + koszt_eksploatacji + koszt_wody + koszt_farb
    if marza_procent is None:
        marza_procent = config['marza_procent']
    cena_dla_klienta = (koszt_wlasny + koszt_robocizny) * (1 + marza_procent / 100)
    zysk = cena_dla_klienta - koszt_wlasny

    return {
        "koszt_wlasny": round(koszt_wlasny, 2),
        "cena_dla_klienta": round(cena_dla_klienta, 2),
        "zysk": round(zysk, 2)
    }
    
