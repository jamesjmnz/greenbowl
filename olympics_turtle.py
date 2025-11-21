from turtle import *
pensize(5)

def draw_ring(colors, x, y):
    penup()
    goto(x, y)
    pendown()
    color(colors)
    circle(90)


draw_ring("blue", -120, 0)
draw_ring("black", 0, 0)
draw_ring("red", 120, 0)
draw_ring("yellow",-60, -100)
draw_ring("green", 60, -100)
