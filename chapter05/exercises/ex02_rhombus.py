"""
Exercise: Write a function called rhombus that draws a rhombus with a
given side length and a given interior angle. For example, a rhombus
with side length 50 and an interior angle of 60 degrees.

Run this file in VS Code to see your rhombus in a turtle window.
"""
from turtle import forward, left, right, Turtle


def rhombus(side: int, angle: float) -> None:
    """Draw a rhombus with the given side length and interior angle.

    side: length of each of the four sides
    angle: interior angle in degrees
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    turtle = Turtle()
    turtle.speed(0)
    rhombus(50, 60)
    # Keep the window open until clicked
    turtle.screen.exitonclick()
