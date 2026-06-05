import turtle
import time
import random

# ---------- SCREEN --------

screen = turtle.Screen()
screen.setup(800, 600)
screen.bgcolor("pink")
screen.title("Happy Mother's Day")

# ---------- MAIN PEN -------

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

# --------- HEART FUNCTION ------

def draw_heart(x, y, size):
    heart = turtle.Turtle()
    heart.hideturtle()
    heart.speed(0)
    heart.color("red")
    heart.penup()
    heart.goto(x, y)
    heart.pendown()

    heart.begin_fill()
    heart.left(140)
    heart.forward(size)
    heart.circle(-size / 2, 200)
    heart.left(120)
    heart.circle(-size / 2, 200)
    heart.forward(size)
    heart.end_fill()

# ---------------- FLOWER POT -------

def draw_pot():
    pen.penup()
    pen.goto(-80, -120)
    pen.pendown()

    pen.color("peru")
    pen.begin_fill()

    for _ in range(2):
        pen.forward(160)
        pen.right(90)
        pen.forward(15)
        pen.right(90)

    pen.end_fill()

    pen.penup()
    pen.goto(-70, -135)
    pen.setheading(0)
    pen.pendown()

    pen.color("sienna")
    pen.begin_fill()

    pen.forward(140)
    pen.right(110)
    pen.forward(80)
    pen.right(70)
    pen.forward(80)
    pen.right(70)
    pen.forward(80)

    pen.end_fill()

# -------- STEM GROW ---------

def grow_stem():
    stem = turtle.Turtle()
    stem.hideturtle()
    stem.speed(0)
    stem.pensize(5)
    stem.color("green")

    stem.penup()
    stem.goto(0, -120)
    stem.setheading(90)
    stem.pendown()

    for _ in range(100):
        stem.forward(2)
        time.sleep(0.02)

# ---------------- FLOWER ----------------

def bloom_flower():

    flower = turtle.Turtle()
    flower.hideturtle()
    flower.speed(0)

    flower.penup()
    flower.goto(0, 80)
    flower.pendown()

    colors = [
        "red",
        "yellow",
        "purple",
        "orange",
        "blue",
        "magenta",
        "red"
    ]

    for color in colors:

        flower.color(color)

        for _ in range(12):
            flower.circle(30)
            flower.left(30)

        screen.update()
        time.sleep(0.3)

    flower.color("gold")
    flower.begin_fill()
    flower.circle(20)
    flower.end_fill()

# --------- FLOATING HEARTS ----------

def floating_hearts():

    for _ in range(20):

        x = random.randint(50, 350) * random.choice([-1, 1])
        y = random.randint(-250, 50)

        draw_heart(
            x,
            y,
            random.randint(15, 25)
        )

        screen.update()
        time.sleep(0.1)

# ---------------- FIREWORKS ----------------

def fireworks():

    fire = turtle.Turtle()
    fire.hideturtle()
    fire.speed(0)

    colors = [
        "red",
        "yellow",
        "blue",
        "green",
        "purple",
        "orange"
    ]

    for _ in range(25):

        x = random.randint(-300, 300)
        y = random.randint(-100, 250)

        fire.penup()
        fire.goto(x, y)
        fire.pendown()

        fire.color(random.choice(colors))

        for _ in range(20):
            fire.forward(40)
            fire.backward(40)
            fire.left(18)

        screen.update()
        time.sleep(0.1)

# ---------------- TYPING EFFECT ----------------

def type_message(message, y, size, color):

    writer = turtle.Turtle()
    writer.hideturtle()
    writer.color(color)

    text = ""

    for letter in message:

        text += letter

        writer.clear()

        writer.penup()
        writer.goto(0, y)

        writer.write(
            text,
            align="center",
            font=("Arial", size, "bold")
        )

        time.sleep(0.08)

# ---------------- DECORATIONS ----------------

def stars():

    star = turtle.Turtle()
    star.hideturtle()
    star.speed(0)

    for _ in range(60):

        star.penup()

        star.goto(
            random.randint(-380, 380),
            random.randint(-50, 280)
        )

        star.dot(
            random.randint(5, 10),
            random.choice(
                ["white", "yellow", "gold"]
            )
        )

# ---------------- PROGRAM START ----------------

name = screen.textinput(
    "Mother's Name",
    "Enter your mother's name:"
)

if not name:
    name = "Mom"

draw_pot()

grow_stem()

bloom_flower()

stars()

type_message(
    f"Happy Mother's Day {name}",
    180,
    24,
    "purple"
)

type_message(
    "Thank you for everything",
    140,
    18,
    "dark blue"
)

floating_hearts()

fireworks()

pen.penup()
pen.goto(0, -250)

pen.color("dark red")
pen.write(
    "With love, Your Child",
    align="center",
    font=("Arial", 16, "italic")
)

screen.mainloop()
"This is a special day to celebrate the amazing mothers in our lives. " \
"Thank you for your love, support, and sacrifices. """ )  
