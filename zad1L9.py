import turtle


def koch(dlugosc, poziom):
    if poziom == 0:
        turtle.forward(dlugosc)
        return
    for kat in (60, -120, 60, 0):
        koch(dlugosc / 3, poziom - 1)
        turtle.left(kat)


turtle.tracer(0,0)
turtle.color("navy")
turtle.penup()
turtle.goto(-150, 90)
turtle.pendown()

for _ in range(3):
    koch(300, 4)
    turtle.right(120)


turtle.update()
turtle.done()
