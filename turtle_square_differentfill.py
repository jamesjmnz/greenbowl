from turtle import *

colors = ["red", "blue", "violet", "yellow"]
speed(0)
pensize(3)

begin_fill()
for i in range(4):
    color(colors[i], "black")
    forward(200)
    left(90)
end_fill()
