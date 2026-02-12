import turtle

def draw_square(t, side):
    for i in range(4):
        t.forward(side)
        t.left(90)


def draw_triangle(t, side):
    for i in range(3):
        t.forward(side)
        t.left(120)


def draw_house(t):
    # Draw square base
    draw_square(t, 150)

    # Move turtle to top of square
    t.left(90)
    t.forward(150)
    t.right(90)

    # Draw triangle roof
    draw_triangle(t, 150)


if __name__ == "__main__":
    t = turtle.Turtle()
    t.speed(1)

    draw_house(t)

    turtle.done()
