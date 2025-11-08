import turtle  # importing library

turtle.Screen().bgcolor("orange")
turtle.Screen().setup(300, 400)
square = turtle.Turtle()  # defined variable
num_sides = 4  # variable
side_length = 200
angle = 90.00

# iterate loop for total number of side
for i in range(num_sides):
    square.forward(side_length)
    square.right(angle)

turtle.done()