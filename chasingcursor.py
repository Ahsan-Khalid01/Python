import turtle
import math

# ---------------- SCREEN ----------------
screen = turtle.Screen()
screen.setup(1000, 700)
screen.bgcolor("black")
screen.title("Snake Chasing Cursor - Turtle Version")
screen.tracer(0)

# ---------------- MOUSE TRACKING ----------------
mouse_x, mouse_y = 0, 0

def update_mouse(x, y):
    global mouse_x, mouse_y
    mouse_x, mouse_y = x, y

screen.onscreenclick(update_mouse)
screen.cv.bind("<Motion>", lambda e: update_mouse(e.x - 500, 350 - e.y))

# ---------------- SNAKE BODY ----------------
segments = []
segment_count = 28
spacing = 14

start_x, start_y = 0, 0
for i in range(segment_count):
    segments.append([start_x - i * spacing, start_y])

# ---------------- DRAWER TURTLE ----------------
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()

# ---------------- SETTINGS ----------------
speed = 4

def draw_circle(x, y, r, color):
    pen.goto(x, y - r)
    pen.setheading(0)
    pen.color(color)
    pen.begin_fill()
    pen.pendown()
    pen.circle(r)
    pen.end_fill()
    pen.penup()

def draw_eye(x, y):
    draw_circle(x, y, 2.5, "red")

def draw_tongue(head_x, head_y, angle):
    length = 18
    tip_x = head_x + math.cos(angle) * 24
    tip_y = head_y + math.sin(angle) * 24
    end_x = tip_x + math.cos(angle) * length
    end_y = tip_y + math.sin(angle) * length

    pen.goto(tip_x, tip_y)
    pen.pencolor("hot pink")
    pen.pensize(2)
    pen.pendown()
    pen.goto(end_x, end_y)

    # fork
    fork1_x = end_x + math.cos(angle + 0.5) * 8
    fork1_y = end_y + math.sin(angle + 0.5) * 8
    fork2_x = end_x + math.cos(angle - 0.5) * 8
    fork2_y = end_y + math.sin(angle - 0.5) * 8

    pen.goto(fork1_x, fork1_y)
    pen.goto(end_x, end_y)
    pen.goto(fork2_x, fork2_y)
    pen.penup()

# ---------------- MAIN LOOP ----------------
while True:
    pen.clear()

    # move head toward cursor
    hx, hy = segments[0]
    angle = math.atan2(mouse_y - hy, mouse_x - hx)
    hx += math.cos(angle) * speed
    hy += math.sin(angle) * speed
    segments[0] = [hx, hy]

    # move body smoothly
    for i in range(1, len(segments)):
        px, py = segments[i - 1]
        cx, cy = segments[i]

        ang = math.atan2(py - cy, px - cx)
        target_x = px - math.cos(ang) * spacing
        target_y = py - math.sin(ang) * spacing

        cx += (target_x - cx) * 0.35
        cy += (target_y - cy) * 0.35
        segments[i] = [cx, cy]

    # draw body from tail to head
    for i in range(len(segments) - 1, -1, -1):
        x, y = segments[i]

        # body thickness
        if i == 0:
            r = 18
            color = "#39ff14"   # bright green head
        else:
            r = max(5, 16 - i // 2)
            color = "#1f8f3a" if i % 2 == 0 else "#146b2a"

        draw_circle(x, y, r, color)

    # eyes on head
    head_x, head_y = segments[0]
    side_angle = angle + math.pi / 2

    left_eye_x = head_x + math.cos(side_angle) * 7 + math.cos(angle) * 4
    left_eye_y = head_y + math.sin(side_angle) * 7 + math.sin(angle) * 4

    right_eye_x = head_x - math.cos(side_angle) * 7 + math.cos(angle) * 4
    right_eye_y = head_y - math.sin(side_angle) * 7 + math.sin(angle) * 4

    draw_eye(left_eye_x, left_eye_y)
    draw_eye(right_eye_x, right_eye_y)

    # tongue
    draw_tongue(head_x, head_y, angle)

    screen.update()