"""Draw a snail-like shape using the polyline-based drawing functions.

This script combines polygon, arc, and circle to draw an interesting shape
demonstrating function composition from Chapter 5.

Run this script in VS Code to see the turtle draw the snail.
Close the turtle window when done.
"""
import math
from turtle import forward, left, Turtle


def polyline(n: int, length: float, angle: float) -> None:
    """Draws line segments with the given length and angle between them.

    n: integer number of line segments
    length: length of the line segments
    angle: angle between segments (in degrees)
    """
    for i in range(n):
        forward(length)
        left(angle)


def polygon(n: int, length: float) -> None:
    """Draw a regular polygon with n sides of the given length."""
    angle = 360.0 / n
    polyline(n, length, angle)


def arc(radius: float, angle: float) -> None:
    """Draw an arc of a circle with the given radius and angle."""
    arc_length = 2 * math.pi * radius * angle / 360
    n = 30
    length = arc_length / n
    step_angle = angle / n
    polyline(n, length, step_angle)


def circle(radius: float) -> None:
    """Draw a circle with the given radius."""
    arc(radius, 360)


# Draw the snail shape
turtle = Turtle()
turtle.speed(0)  # Fast drawing

polygon(n=20, length=9)
arc(radius=70, angle=70)
circle(radius=10)

# Keep the window open until clicked
turtle.screen.exitonclick()
