"""
Exercise: Write a more general function called parallelogram that
draws a quadrilateral with parallel sides. Then rewrite rectangle
and rhombus to use parallelogram.

Run this file in VS Code to see all three shapes in a turtle window.
"""
from turtle import forward, left, right, Turtle


def parallelogram(width: int, height: int, angle: float) -> None:
    """Draw a quadrilateral with parallel sides.

    width: length of one pair of parallel sides
    height: length of the other pair of parallel sides
    angle: interior angle between the sides in degrees
    """
    # YOUR CODE HERE
    pass


def rectangle(width: int, height: int) -> None:
    """Draw a rectangle by calling parallelogram."""
    # YOUR CODE HERE
    pass


def rhombus(side: int, angle: float) -> None:
    """Draw a rhombus by calling parallelogram."""
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    turtle = Turtle()
    turtle.speed(0)
    # draw a rectangle
    rectangle(80, 40)
    # draw a rhombus
    rhombus(50, 60)
    # draw a general parallelogram
    parallelogram(80, 50, 60)
    # Keep the window open until clicked
    turtle.screen.exitonclick()
