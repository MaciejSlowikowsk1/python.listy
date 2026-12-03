def uporzadkuj_litery(tekst):
    litery = ""
    for znak in tekst.lower():
        if znak.isalpha():
            litery += znak
    return "".join(sorted(litery))
#s = "qwdwqdwdw"
#print("".join(sorted(s)))
print(uporzadkuj_litery(("Maciej slowikowski")))
#tekst - to co mieszamy
#slowo - z pliku
def wypisz_pary(tekst):
    litery = uporzadkuj_litery(tekst)
    grupy = {}

    with open("popularne_slowa2023.txt", encoding="utf-8") as plik:
        for linia in plik:
            slowo = linia.strip()
            klucz = uporzadkuj_litery(slowo)

            reszta = litery
            for litera in klucz:
                reszta = reszta.replace(litera, "", 1) #usuwanie po literce
            if len(klucz) + len(reszta) != len(litery):
                continue

            wyrazy = grupy.get(klucz, [])
            if slowo in wyrazy:
                continue
            wyrazy.append(slowo)
            grupy[klucz] = wyrazy

            for drugie in grupy.get(reszta, []):
                print(drugie, slowo)


# wypisz_pary(input("Podaj imię i nazwisko: "))
s = "qwdwqdwdw"
print("".join(sorted(s)))