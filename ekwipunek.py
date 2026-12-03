import random
import json
import os
from datetime import datetime

LIMIT = 60
PLIK_EQ = "ekwipunek.json"

def zapisz_ekwipunek(eq):
    with open(PLIK_EQ, "w", encoding="utf-8") as plik:
        json.dump(eq, plik, ensure_ascii=False, indent=4)

def wczytaj_ekwipunek(domyslny):
    if os.path.exists(PLIK_EQ):
        with open(PLIK_EQ, "r", encoding="utf-8") as plik:
            return json.load(plik)
    return domyslny

def zapisz_log(tekst):
    czas = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("logi.txt", "a", encoding="utf-8") as plik:
        plik.write("[" + czas + "] " + tekst + "\n")

sklep = {"miecz": {"waga": 2.5, "wartosc": 40},
         "mikstura": {"waga": 0.1, "wartosc": 15},
         "tarcza": {"waga": 5, "wartosc": 30},
         "zbroja": {"waga": 15, "wartosc": 80}}

def oblicz_ciezar(eq):
    ciezar = 0
    for przedmiot in eq:
        ciezar += eq[przedmiot]["ilosc"]*eq[przedmiot]["waga"]
    return(ciezar)

def sprawdz_przedmiot(eq):
    sprawdzanie = input("Jaki przedmiot sprawdzamy byczku?: ")
    if sprawdzanie in eq:
        return("Przedmiot " + sprawdzanie + " jest w EQ!")
    else:
        return("Przedmiotu " + sprawdzanie + " nie ma w EQ...")

def pokaz_przedmioty(eq):
    for przedmiot in eq:
        print(przedmiot, eq[przedmiot]["ilosc"])
    print("Ciężar:", round(oblicz_ciezar(eq), 1), "/", LIMIT)

def uzyj_przedmiot(eq):
    uzycie = input("Który przedmiot chcesz użyć?: ")
    if uzycie not in eq:
        return("Przedmiotu " + uzycie + " nie można użyć (nie ma go w EQ)")
    eq[uzycie]["ilosc"] -= 1
    if eq[uzycie]["ilosc"] < 1:
        del eq[uzycie]
    return("Przedmiot został zużyty")

def dodaj_przedmiot(eq):
    przedmiot = input("Jaki przedmiot chcesz dodać byku?: ")
    if przedmiot in eq:
        waga = eq[przedmiot]["waga"]
    else:
        waga = random.randint(5, 10)
    if oblicz_ciezar(eq) + waga > LIMIT:
        return("Za ciężko! Nie możesz przekroczyć limitu " + str(LIMIT))
    if przedmiot in eq:
        eq[przedmiot]["ilosc"] += 1
    else:
        eq[przedmiot] = {"ilosc": 1,
                         "waga": waga,
                         "wartosc": random.randint(10, 20)}
    return("Dodano przedmiot " + przedmiot)

def kup_przedmiot(eq):
    print("===SKLEP===")
    for przedmiot in sklep:
        print(przedmiot, "- cena:", sklep[przedmiot]["wartosc"], "złota")
    kupno = input("Co chcesz kupić?: ")
    if kupno not in sklep:
        return("Przedmiotu " + kupno + " nie ma w sklepie")
    cena = sklep[kupno]["wartosc"]
    waga = sklep[kupno]["waga"]
    if "zloto" not in eq or eq["zloto"]["ilosc"] < cena:
        return("Nie stać Cię na " + kupno + "!")
    nowy_ciezar = oblicz_ciezar(eq) + waga - cena*eq["zloto"]["waga"]
    if nowy_ciezar > LIMIT:
        return("Za ciężko! Nie możesz przekroczyć limitu " + str(LIMIT))
    eq["zloto"]["ilosc"] -= cena
    if eq["zloto"]["ilosc"] < 1:
        del eq["zloto"]
    if kupno in eq:
        eq[kupno]["ilosc"] += 1
    else:
        eq[kupno] = {"ilosc": 1,
                     "waga": waga,
                     "wartosc": cena}
    return("Kupiono " + kupno + " za " + str(cena) + " złota")

def sprzedaj_przedmiot(eq):
    sprzedaz = input("Co chcesz sprzedać?: ")
    if sprzedaz not in eq:
        return("Przedmiotu " + sprzedaz + " nie ma w EQ")
    if sprzedaz == "zloto":
        return("Złota nie można sprzedać")
    cena = eq[sprzedaz]["wartosc"]
    waga_zlota = 0.1
    if "zloto" in eq:
        waga_zlota = eq["zloto"]["waga"]
    nowy_ciezar = oblicz_ciezar(eq) - eq[sprzedaz]["waga"] + cena*waga_zlota
    if nowy_ciezar > LIMIT:
        return("Za ciężko! Złoto ze sprzedaży przekroczyłoby limit " + str(LIMIT))
    eq[sprzedaz]["ilosc"] -= 1
    if eq[sprzedaz]["ilosc"] < 1:
        del eq[sprzedaz]
    if "zloto" in eq:
        eq["zloto"]["ilosc"] += cena
    else:
        eq["zloto"] = {"ilosc": cena,
                       "waga": waga_zlota,
                       "wartosc": 1}
    return("Sprzedano " + sprzedaz + " za " + str(cena) + " złota")

def gra():
    ekwipunek = {"miecz": {"ilosc": 1, 
                           "waga": 2.5, 
                           "wartosc": 40}, 
                 "mikstura": {"ilosc": 3, 
                              "waga": 0.1, 
                              "wartosc": 15}, 
                 "zloto": {"ilosc": 50, 
                           "waga": 0.1, 
                           "wartosc": 1}}
    print("===MENU===")
    print("1. Pokaż przedmioty")
    print("2. Dodaj przedmiot")
    print("3. Użyj przedmiotu")
    print("4. Sprawdź przedmiot")
    print("5. Kup przedmiot")
    print("6. Sprzedaj przedmiot")
    print("7. Wyjdź")
    ekwipunek = wczytaj_ekwipunek(ekwipunek)
    zapisz_log("=== Początek gry ===")
    while True:
        
        wybor = int(input("Co chcesz zrobić?: "))
       
            
        if wybor == 1:
            pokaz_przedmioty(ekwipunek)
            zapisz_log("Pokazano przedmioty")
        elif wybor == 2:
            wynik = dodaj_przedmiot(ekwipunek)
            print(wynik)
            zapisz_log(wynik)
        elif wybor == 3:
            wynik = uzyj_przedmiot(ekwipunek)
            print(wynik)
            zapisz_log(wynik)
        elif wybor == 4:
            wynik = sprawdz_przedmiot(ekwipunek)
            print(wynik)
            zapisz_log(wynik)
        elif wybor == 5:
            wynik = kup_przedmiot(ekwipunek)
            print(wynik)
            zapisz_log(wynik)
        elif wybor == 6:
            wynik = sprzedaj_przedmiot(ekwipunek)
            print(wynik)
            zapisz_log(wynik)
        elif wybor == 7:
            zapisz_log("=== Koniec gry ===")
            zapisz_ekwipunek(ekwipunek)
            break
        zapisz_ekwipunek(ekwipunek)
gra()