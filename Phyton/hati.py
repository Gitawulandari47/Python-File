from turtle import *
import math
bgcolor("black")
speed(10)
color("pink")
pensize(4)

def heart(n):
    x = 15 * math.sin(n) ** 3
    y = 12 * math.cos(n) - 5 *\
    math.cos(2*n) - 2 *\
    math.cos(3*n) - \
    math.cos(4*n)
    return x, y 

for i in range(16):
    pendown()
    for j in range(0,100):
        x, y = heart(j/15)
        goto(x*i, y*i)
    penup()
    hideturtle()

# Menampilkan teks "Valentine Day ❤"
penup()
goto(0, -50)
color("white")
write("Valentine Day ❤", align="center", font=("Arial", 24, "bold"))
hideturtle()

done()