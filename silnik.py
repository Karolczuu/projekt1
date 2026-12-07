import random


def losuj_kod():
    wynik = random.sample(range(1, 10), 4)
    return wynik


def pobierz_liczby():
    inp = []
    while len(inp) < 4:
        tekst = input("Podaj liczbę (" + str(len(inp) + 1) + "/4): ")
        if tekst.isdigit():
            a = int(tekst)
            if a >= 1 and a <= 9:
                inp.append(a)
            else:
                print("Błąd: Liczba całkowita musi być od 1 do 9")
        else:
            print("Błąd: Liczba całkowita musi być od 1 do 9")


    return inp