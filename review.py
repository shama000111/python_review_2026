import turtle
import random
screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.pensize(2)

colors = ["red", "orange", "yellow", "green", "blue", "purple" ]

for i in range(10000):
 pen.pencolor(colors[i % len(colors)  ])
 pen.forward(15)
 pen.left(random.randint(-359,359))

pen.hideturtle()
screen.mainloop()