import turtle
t = turtle.Turtle()

def gambar_isi(warna):
    t.fillcolor(warna)
    t.begin_fill()

# Persegi Panjang - Merah
t.penup(); t.goto(-200, 100); t.pendown()
gambar_isi("red")
for _ in range(2): t.forward(100); t.left(90); t.forward(50); t.left(90)
t.end_fill()

# Segitiga - Kuning
t.penup(); t.goto(-50, 100); t.pendown()
gambar_isi("yellow")
for _ in range(3): t.forward(80); t.left(120)
t.end_fill()

# Trapezium - Hijau
t.penup(); t.goto(100, 100); t.pendown()
gambar_isi("green")
t.forward(100); t.left(120); t.forward(50); t.left(60); t.forward(50); t.left(60); t.forward(50)
t.end_fill()

# Segilima - Ungu
t.penup(); t.goto(-50, -50); t.pendown()
gambar_isi("purple")
for _ in range(5): t.forward(60); t.left(72)
t.end_fill()

turtle.done()