import turtle

# Setup screen
screen = turtle.Screen()
screen.title("USA Flag")
screen.bgcolor("black")

# Create turtle
pen = turtle.Turtle()
pen.speed(10)

# Flag dimensions (approximate ratio 1.9:1)
flag_height = 260
flag_width = 494
stripe_height = flag_height / 13
union_height = stripe_height * 7
union_width = flag_width * 0.4

# Function to draw rectangle
def draw_rectangle(color, x, y, width, height):
    pen.up()
    pen.goto(x, y)
    pen.down()
    pen.color(color)
    pen.begin_fill()
    for _ in range(2):
        pen.forward(width)
        pen.right(90)
        pen.forward(height)
        pen.right(90)
    pen.end_fill()

# Draw 13 stripes
x_start = -flag_width / 2
y_start = flag_height / 2

for i in range(13):
    color = "red" if i % 2 == 0 else "white"
    draw_rectangle(color, x_start, y_start - i * stripe_height, flag_width, stripe_height)

# Draw the blue rectangle (union)
draw_rectangle("navy", x_start, y_start, union_width, union_height)

# Draw the 50 stars
pen.color("white")
pen.hideturtle()
pen.up()

rows = 9
stars_in_row = [6, 5] * 5  # alternating rows: 6,5,6,5...
star_size = 6

# Start positions
start_x = x_start + 12
start_y = y_start - 12

for row in range(rows):
    y = start_y - row * (union_height / 9)
    if row % 2 == 0:
        stars = 6
        x_offset = 10
    else:
        stars = 5
        x_offset = 25

    for s in range(stars):
        x = x_start + x_offset + s * 35
        pen.goto(x, y)
        pen.setheading(0)
        pen.down()
        pen.begin_fill()
        for i in range(5):
            pen.forward(star_size)
            pen.right(144)
        pen.end_fill()
        pen.up()

# Finish
pen.hideturtle()
turtle.done()