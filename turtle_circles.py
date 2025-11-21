import turtle as t

circles = 4
colors = ["blue", "violet", "red", "green"]


for i in range(1, circles + 1):
    t.color(colors[i - 1])

    t.circle(80 * i)
    t.left(90)




