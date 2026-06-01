import turtle
import itertools
colors=['red','pink','blue','green']
colors=itertools.cycle(colors)
t=turtle.Turtle()
t.speed(5)
for i in range(50):
    t.color(next(colors))
    t.circle(50)
    t.right(20)
turtle.done()
