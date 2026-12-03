def kolko(n, szer):
    s = (n - 1) / 2
    for i in range(n):
        wiersz = " " * ((szer - n) // 2)
        for j in range(n):
            if (i - s) ** 2 + (j - s) ** 2 <= (n / 2) ** 2:
                wiersz += "#"
            else:
                wiersz += " "
        print(wiersz)


kolko(7, 15)
kolko(9, 15)
kolko(15, 15)