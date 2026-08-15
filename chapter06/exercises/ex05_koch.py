"""
Exercise: The Koch curve is a fractal drawn recursively:

1. If x < 5, draw a straight line of length x.
2. Otherwise: draw a Koch curve of length x/3, turn left 60 degrees,
   draw a Koch curve of length x/3, turn right 120 degrees, draw a
   Koch curve of length x/3, turn left 60 degrees, draw a Koch curve
   of length x/3.

Write a function called koch that takes x as an argument and draws a
Koch curve with the given length.

Run this file in VS Code to see your Koch snowflake in a turtle window.
"""
from turtle import forward, left, right, Turtle


def koch(x: float) -> None:
    """Draw a Koch curve with the given length x."""
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    turtle = Turtle()
    turtle.speed(0)
    for i in range(3):
        koch(120)
        right(120)
    # Keep the window open until clicked
    turtle.screen.exitonclick()
