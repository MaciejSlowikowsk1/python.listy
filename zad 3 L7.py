with open("popularne_slowa2023.txt",encoding="utf-8") as plik:
    slownik = set(plik.read().lower().split())
with open("lalka-tom-pierwszy.txt",encoding="utf-8") as plik:
    tekst = plik.read()

dlugosc = rekord = koniec = 0
najlepszy = ""

kopia = tekst
for znak in ".,!?;:`~-—":
    kopia = kopia.replace(znak," ")

for slowo in kopia.split():
    slowo = slowo.strip("-'’‑")
    if slowo == "":
        continue

    poczatek = tekst.find(slowo, koniec)
    koniec = poczatek + len(slowo)
    if dlugosc == 0:
        start = poczatek

    dobre = slowo.lower() in slownik
    for litera in slowo.lower():
        if litera in "ąćęłńóśźż":
            dobre = False
        if litera.isalpha():
            dlugosc += 1

    if not dobre:
        dlugosc = 0
    elif dlugosc > rekord:
        rekord = dlugosc
        najlepszy = tekst[start:koniec]

print(rekord)
print(najlepszy)
