"""Draw a square using Python turtle graphics.

Run this script in VS Code to see the turtle draw a square.
Close the turtle window when done.
"""
from turtle import forward, left, Turtle


def square(length: int) -> None:
    """Draw a square with the given side length."""
    for i in range(4):
        forward(length)
        left(90)


turtle = Turtle()
square(50)

# Keep the window open until clicked
turtle.screen.exitonclick()
