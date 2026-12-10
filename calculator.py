def Oblicz_koszt_zywicy(ilosc_ml, cena_butelki, pojemnosc_budelki_ml):
    return (ilosc_ml / pojemnosc_budelki_ml) * cena_butelki

def Oblicz_koszt_pradu(czas_druku_h, moc_w, cena_kwh):
    return (czas_druku_h * moc_w / 1000) * cena_kwh


def Oblicz_robocizne(Czy_Malowanie, poziom_malowania, Koszt_Obróbki, ilosc_ml, config):
    """

    Oblicza koszt robocizny na podstawie tego, czy model ma być malowany, poziomu malowania i kosztu obróbki. Uwzględnia również ilość ml żywicy, aby dostosować koszt robocizny do większej powierzchni do pomalowania.
    :param Czy_Malowanie: bool, czy model ma być malowany
    :param poziom_malowania: int, poziom malowania od 1 do 3, gdzie 1 to najprostsze malowanie, a 3 to najbardziej szczegółowe
    :param Koszt_Obróbki: float, koszt obróbki modelu 
    :param ilosc_ml: float, ilość ml żywicy użytej do wydruku
    :param config: dict, konfiguracja zawierająca koszty malowania dla poszczególnych poziomów
    :return: float, koszt robocizny 
    """
    if Czy_Malowanie:
        #Jak bardzo detailowo chcesz pomalować model, poziom malowania od 1 do 3, gdzie 1 to najprostsze malowanie, a 3 to najbardziej szczegółowe.
        if poziom_malowania == 1:
            poziom_malowania = config['koszt_poziom_malowania_1']
        elif poziom_malowania == 2:
            poziom_malowania = config['koszt_poziom_malowania_2']
        elif poziom_malowania == 3:
            poziom_malowania = config['koszt_poziom_malowania_3']
        else:
            poziom_malowania = 0

        #Mnożnik kosztu robocizny malowania w zależności od ilości ml żywicy, aby uwzględnić większą powierzchnię do pomalowania.
    if ilosc_ml <= 100:
        return (poziom_malowania + Koszt_Obróbki) * 1.0
    elif 100 < ilosc_ml <= 200:
        return (poziom_malowania + Koszt_Obróbki) * 1.5
    else:
        return (poziom_malowania + Koszt_Obróbki) * 2.5
    

#dzieli miesięczny abonament AI przez szacowaną liczbę wydruków w miesiącu 
def Oblicz_narzut_ai(config):
    """
    Oblicza narzut AI na podstawie miesięcznego abonamentu i szacowanej liczby wydruków.
    """
    abonament_ai = config['abonament_ai']
    szacowana_liczba_wydrukow = config['szacowana_liczba_wydrukow']
    if szacowana_liczba_wydrukow == 0:
        return 0
    return abonament_ai / szacowana_liczba_wydrukow

def generuj_cene_koncowa(koszt_zywicy, koszt_pradu, koszt_robocizny, narzut_ai, koszt_eksploatacji, marza_procent, config):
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

    koszt_wlasny = koszt_zywicy + koszt_pradu + narzut_ai + koszt_eksploatacji
    if marza_procent is None:
        marza_procent = config['marza_procent']
    cena_dla_klienta = (koszt_wlasny + koszt_robocizny) * (1 + marza_procent / 100)
    zysk = cena_dla_klienta - koszt_wlasny

    return {
        "koszt_wlasny": round(koszt_wlasny, 2),
        "cena_dla_klienta": round(cena_dla_klienta, 2),
        "zysk": round(zysk, 2)
    }
    
