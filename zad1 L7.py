import turtle as t

bok = 6
t.tracer(0, 1)
t.penup()
t.hideturtle()
t.shape("square")
t.shapesize(bok / 10, bok / 10)

y = 0
with open("L7.txt") as plik:
    for linia in plik:
        x = 0
        for piksel in linia.split():
            r, g, b = piksel.strip("()").split(",")
            t.color(float(r) / 255, float(g) / 255, float(b) / 255)
            t.goto(x, y)
            t.stamp()
            x += bok
        y -= bok

t.update()
t.done()