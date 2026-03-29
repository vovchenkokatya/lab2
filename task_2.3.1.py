import turtle

class Petal:
    def __init__(self, size, color):
        self.size = size
        self.color = color

    def draw(self, t):
        t.color(self.color)
        t.begin_fill()
        for _ in range(2):
            t.circle(self.size, 60)
            t.left(120)
        t.end_fill()


class Leaf:
    def __init__(self, size, color):
        self.size = size
        self.color = color

    def draw(self, t):
        t.color(self.color)
        t.begin_fill()
        t.circle(self.size, 90)
        t.left(90)
        t.circle(self.size, 90)
        t.end_fill()


class Stem:
    def __init__(self, length, color):
        self.length = length
        self.color = color

    def draw(self, t):
        t.color(self.color)
        t.setheading(-90)
        t.forward(self.length)


class Flower:
    def __init__(self, x, y, petal, leaf, stem, count):
        self.x = x
        self.y = y
        self.petal = petal
        self.leaf = leaf
        self.stem = stem
        self.count = count

    def draw(self, t):
        t.penup()
        t.goto(self.x, self.y)
        t.setheading(0)
        t.pendown()

        for _ in range(self.count):
            self.petal.draw(t)
            t.left(360 / self.count)

        t.penup()
        t.goto(self.x, self.y)
        t.setheading(-90)
        t.pendown()
        self.stem.draw(t)

        t.penup()
        t.goto(self.x, self.y)
        t.setheading(-90)
        t.forward(self.stem.length / 2)
        t.pendown()
        t.left(45)
        self.leaf.draw(t)

        t.penup()
        t.goto(self.x, self.y)
        t.setheading(-90)
        t.forward(self.stem.length / 2)
        t.pendown()
        t.right(90)
        self.leaf.draw(t)


screen = turtle.Screen()
t = turtle.Turtle()
t.speed(0)

f1 = Flower(-150, 100, Petal(50, "red"), Leaf(30, "green"), Stem(120, "green"), 6)
f2 = Flower(0, 120, Petal(40, "blue"), Leaf(25, "green"), Stem(100, "green"), 7)
f3 = Flower(150, 100, Petal(45, "yellow"), Leaf(28, "green"), Stem(110, "green"), 8)

f1.draw(t)
f2.draw(t)
f3.draw(t)

turtle.done()