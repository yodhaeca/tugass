import turtle
import time

# Setup layar
screen = turtle.Screen()
screen.title("Tugas Turtle - Pattern")
screen.bgcolor("white")

t = turtle.Turtle()
t.speed(3)

# ================= FUNCTION =================

def persegi_panjang(p, l, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for _ in range(2):
        t.forward(p)
        t.left(90)
        t.forward(l)
        t.left(90)
    t.end_fill()

def segitiga(sisi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for _ in range(3):
        t.forward(sisi)
        t.left(120)
    t.end_fill()

def jajar_genjang(p, l, warna):
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(p)
    t.left(60)
    t.forward(l)
    t.left(120)
    t.forward(p)
    t.left(60)
    t.forward(l)
    t.end_fill()

def trapesium(a, b, tinggi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    t.forward(a)
    t.left(120)
    t.forward(tinggi)
    t.left(60)
    t.forward(b)
    t.left(60)
    t.forward(tinggi)
    t.left(120)
    t.end_fill()

def belah_ketupat(sisi, warna):
    t.fillcolor(warna)
    t.begin_fill()
    for _ in range(2):
        t.forward(sisi)
        t.left(60)
        t.forward(sisi)
        t.left(120)
    t.end_fill()

def bendera_indonesia():
    # Merah
    t.fillcolor("red")
    t.begin_fill()
    for _ in range(2):
        t.forward(300)
        t.left(90)
        t.forward(75)
        t.left(90)
    t.end_fill()

    # Putih
    t.left(90)
    t.forward(75)
    t.right(90)

    t.fillcolor("white")
    t.begin_fill()
    for _ in range(2):
        t.forward(300)
        t.left(90)
        t.forward(75)
        t.left(90)
    t.end_fill()

# ================= GAMBAR =================

t.penup()
t.goto(-350, 150)
t.pendown()
persegi_panjang(120, 80, "red")

t.penup()
t.goto(-150, 150)
t.pendown()
segitiga(100, "yellow")

t.penup()
t.goto(50, 150)
t.pendown()
trapesium(120, 60, 70, "green")

t.penup()
t.goto(-350, -20)
t.pendown()
jajar_genjang(120, 60, "blue")

t.penup()
t.goto(-150, -20)
t.pendown()
belah_ketupat(70, "purple")

# Bendera Indonesia
t.penup()
t.goto(-150, -200)
t.setheading(0)
t.pendown()
bendera_indonesia()

# Selesai
t.hideturtle()
time.sleep(5)
turtle.done()