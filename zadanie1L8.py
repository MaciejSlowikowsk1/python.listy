import random

czestosci = {}
with open("brown.txt", encoding="utf-8") as plik:
    for linia in plik:
        for slowo in linia.lower().split():
            czestosci[slowo] = czestosci.get(slowo, 0) + 1

pol_ang = {}
with open("pol_ang.txt", encoding="utf-8") as plik:
    for linia in plik:
        para = linia.split("=")
        if len(para) != 2:
            continue

        pol = para[0].strip()
        ang = para[1].strip()
        if pol not in pol_ang:
            pol_ang[pol] = [] #jak nie ma to puste
        if ang not in pol_ang[pol]:
            pol_ang[pol].append(ang)


def tlumacz(polskie):
    wynik = []
    for slowo in polskie:
        if slowo not in pol_ang:
            wynik.append("[?]")
            continue

        maksimum = 0
        najlepsze = []
        for ang in pol_ang[slowo]:
            liczba = czestosci.get(ang.lower(), 0)
            if liczba > maksimum:
                maksimum = liczba
                najlepsze = [ang]
            elif liczba == maksimum:
                najlepsze.append(ang)

        wynik.append(random.choice(najlepsze))

    return " ".join(wynik)


zdanie = "syn i tato jeść obiad".split()

for i in range(15):
    print(tlumacz(zdanie))

zdanie = "chłopiec posiadać mały samochód".split()

for i in range(15):
    print(tlumacz(zdanie))