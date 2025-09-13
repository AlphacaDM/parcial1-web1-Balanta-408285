from turtle import *

speed(0)
bgcolor("black")
color("#ff5fab")

for i in range(35):
    circle(100, 60)
    left(120)
    circle(60, 100)
    left(120)
    left(72)

hideturtle()
mainloop()