"""Recursive fractal tree drawn with the turtle module.

Run this script in VS Code to see a recursive tree drawing.
Close the turtle window when done.
"""
from turtle import forward, left, right, back, Turtle


def draw(length: float) -> None:
    """Draw a recursive fractal branch.

    At each level, the turtle moves forward, then branches left and right
    with shorter copies of itself, until the branch length is small enough.
    """
    angle = 50
    factor = 0.6

    if length > 5:
        forward(length)
        left(angle)
        draw(factor * length)
        right(2 * angle)
        draw(factor * length)
        left(angle)
        back(length)


turtle = Turtle()
turtle.speed(0)  # 0 = fastest drawing

# Move turtle to the bottom so the tree grows upward
turtle.penup()
turtle.goto(0, -150)
turtle.pendown()
turtle.left(90)

draw(100)

# Keep window open until clicked
turtle.screen.exitonclick()
