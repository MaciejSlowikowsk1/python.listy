import turtle as t


def kwadrat(bok):
    t.begin_fill()
    for i in range(4):
        t.fd(bok)
        t.rt(90)
    t.end_fill()


def murek(napis, bok):
    for znak in napis:
        if znak == "f" or znak == "b":
            kwadrat(bok)
            t.fd(bok)
        elif znak == "l":
            t.bk(bok)
            t.lt(90)
        elif znak == "r":
            t.rt(90)
            t.fd(bok)
        elif znak == "c":
            t.fillcolor("red")
        elif znak == "n":
            t.fillcolor("blue")
        elif znak == "z":
            t.fillcolor("green")


t.tracer(0, 0)
t.hideturtle()
t.color("black", "yellow")


wzor = "c" + "f" * 7
for i in range(3):
    wzor += "nrfr" + "f" * 6  # niebieski wiersz w lewo
    wzor += "clfl" + "f" * 6  # czerwony wiersz w prawo

t.penup()
t.goto(-200, 63)
t.pendown()
murek(wzor, 18)


spirala = ""
kolory = "cnz"
numer = 0
for dlugosc in [2, 2, 4, 4, 6, 6, 8, 8, 10, 10, 12, 12]:
    for i in range(dlugosc):
        spirala += kolory[numer % 3] + "f"
        numer += 1
    spirala += "r"

t.penup()
t.goto(110, 0)
t.pendown()
murek(spirala, 14)

t.update()
t.done()
