import os
os.system("cls")

import random
import turtle

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("Yangi yil 2027")
screen.tracer(0)

COLORS = ["red", "gold", "cyan", "magenta", "lime", "orange", "white"]

text = turtle.Turtle(visible=False)
text.penup()
text.color("gold")
text.goto(0, -250)
text.write("Yangi yil muborak! Ekranga bosing",
           align="center", font=("Arial", 20, "bold"))

def firework(x, y):
    color = random.choice(COLORS)
    sparks = []
    for i in range(36):
        t = turtle.Turtle(visible=False)
        t.penup()
        t.goto(x, y)
        t.setheading(i * 10)
        t.color(color)
        sparks.append((t, random.uniform(4, 9)))

    def animate(step):
        for t, speed in sparks:
            if step < 20:
                t.clear()
                t.forward(speed)
                t.sety(t.ycor() - step * 0.2)  # pastga tushish
                t.dot(max(2, 8 - step // 3))
            else:
                t.clear()
        screen.update()
        if step < 20:
            screen.ontimer(lambda: animate(step + 1), 40)

    animate(0)

screen.onclick(firework)
screen.update()
screen.mainloop()