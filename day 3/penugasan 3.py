mport turtle
t = turtle.Turtle()

# Bagian Merah
t.fillcolor("red")
t.begin_fill()
for _ in range(2): t.forward(200); t.left(90); t.forward(60); t.left(90)
t.end_fill()

# Bagian Putih
t.goto(0,0); t.right(90)
t.fillcolor("white")
t.begin_fill()
for _ in range(2): t.forward(60); t.left(90); t.forward(200); t.left(90)
t.end_fill()

turtle.done()