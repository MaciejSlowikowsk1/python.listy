def policz_litery(slowo):
    licznik = {}
    for litera in slowo:
        licznik[litera] = licznik.get(litera, 0) + 1
    return licznik


def czy_ukladalne(pierwsze, drugie):
    potrzebne = policz_litery(pierwsze)
    dostepne = policz_litery(drugie)
    if len(dostepne) < len(potrzebne):
        return False

    for litera in potrzebne:
        if potrzebne[litera] > dostepne.get(litera, 0):
            return False

    return True


print(czy_ukladalne("aktyw", "lokomotywa"))
print(czy_ukladalne("kot", "lokomotywa"))
print(czy_ukladalne("motyl", "lokomotywa"))
print(czy_ukladalne("żak", "lokomotywa"))
print(czy_ukladalne("kotka", "lokomotywa"))