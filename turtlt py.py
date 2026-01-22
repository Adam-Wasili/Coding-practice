import math
from turtle import *

def hearta(k):
    return 15*math.sin(k)**3
def heartb(k):
    return 12*math.cos(k)-5*\
    math.cos(2*k)-2*\
    math.cos(3*k)-\
    math.cos(4*k)
speed(0)
bgcolor("white")
for i in range(100):
    goto(hearta(i)*20,heartb(i)*30)
    for j in range(1):
        color("red")
    goto(0,0)

speed(0)
#bgcolor("green")
for i in range(135):
    forward(i)
    right(240)

    for j in range(3):
        forward(i)
        left(30)
        circle(40,30)

    hideturtle()


#turtle.exitonclick()
done()
