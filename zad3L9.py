import turtle
#Wprawka 4 (grupa MM)

SEGMENTY = 5
BOK = 120

turtle.tracer(0, 0)
turtle.penup()
y = -150

for i in range(SEGMENTY):
    s = BOK * 0.8 ** i
    turtle.fillcolor(0.2, 0.75 - 0.5 * i / SEGMENTY, 0.2)
    turtle.goto(-s / 2, y)
    turtle.setheading(0)
    turtle.begin_fill()
    for _ in range(3):
        turtle.forward(s)
        turtle.left(120)
    turtle.end_fill()
    y += s * 0.65

turtle.hideturtle()
turtle.update()
turtle.exitonclick()