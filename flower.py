import turtle
import random
import math
import time

# Screen setup
screen = turtle.Screen()
screen.setup(900, 700)
screen.bgcolor("black")
screen.title("Aesthetic Flower Animation")
screen.tracer(0)

# Main flower turtle
flower = turtle.Turtle()
flower.hideturtle()
flower.speed(0)
flower.pensize(2)

# Sparkle turtles data
sparkles = []
for _ in range(40):
    t = turtle.Turtle()
    t.hideturtle()
    t.penup()
    t.shape("circle")
    t.shapesize(0.2, 0.2)
    t.color(random.choice(["#ff99cc", "#ffd966", "#99ccff", "#cc99ff", "#ffb3b3"]))
    x = random.randint(-430, 430)
    y = random.randint(-330, 330)
    t.goto(x, y)
    sparkles.append([t, x, y, random.uniform(0.5, 2)])

# Draw one petal
def draw_petal(t, radius, color1, color2):
    t.fillcolor(color1)
    t.pencolor(color2)
    t.begin_fill()
    for _ in range(2):
        t.circle(radius, 60)
        t.left(120)
    t.end_fill()

angle = 0

while True:
    flower.clear()

    # Move to center
    flower.penup()
    flower.goto(0, -80)
    flower.setheading(angle)
    flower.pendown()

    # Draw petals
    colors = [
        ("#ff4da6", "#ff99cc"),
        ("#ff66b3", "#ffd1e8"),
        ("#ff3385", "#ff80bf"),
        ("#ff5c8a", "#ffcce0")
    ]

    for i in range(12):
        flower.penup()
        flower.goto(0, -80)
        flower.setheading(angle + i * 30)
        flower.forward(40)
        flower.pendown()
        c1, c2 = colors[i % len(colors)]
        draw_petal(flower, 120, c1, c2)

    # Draw center
    flower.penup()
    flower.goto(0, -40)
    flower.setheading(0)
    flower.color("#ffd966")
    flower.dot(70)
    flower.color("#fff2b3")
    flower.dot(35)

    # Draw stem
    flower.goto(0, -75)
    flower.setheading(-90)
    flower.pensize(8)
    flower.pencolor("#3cb371")
    flower.pendown()
    flower.forward(220)

    # Draw leaves
    for side in [-1, 1]:
        flower.penup()
        flower.goto(0, -180)
        flower.setheading(-90)
        flower.pendown()
        flower.pencolor("#66cc99")
        flower.fillcolor("#66cc99")
        flower.begin_fill()
        flower.right(40 * side)
        flower.circle(60, 80)
        flower.left(100 * side)
        flower.circle(60, 80)
        flower.end_fill()

    # Animate sparkles
    for s in sparkles:
        t, x, y, speed = s
        y -= speed
        if y < -350:
            y = 350
            x = random.randint(-430, 430)
        t.goto(x, y)
        t.dot(random.randint(2, 5))
        s[1], s[2] = x, y

    angle += 2
    screen.update()
    time.sleep(0.03)