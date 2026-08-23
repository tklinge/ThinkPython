"""A small kit of turtle drawing functions.

Worked example from Chapter 5 (Functions and Interfaces): generalizing a
specific drawing function into a reusable one — ``square``, ``polyline``,
``polygon``, ``arc``, and ``circle`` — and then composing them in ``main``.

Run this file in VS Code to see the turtle draw a square, a heptagon,
a circle, and a half-circle arc. Close the turtle window when done.
"""
import math
from turtle import Turtle, forward, left, penup, pendown


def square(length: float) -> None:
    """Draw a square with the given side length."""
    for i in range(4):
        forward(length)
        left(90)


def polyline(n: int, length: float, angle: float) -> None:
    """Draw n line segments of the given length, turning the given angle (degrees) after each."""
    for i in range(n):
        forward(length)
        left(angle)


def polygon(n: int, length: float) -> None:
    """Draw a regular polygon with n sides of the given length.

    n: number of sides
    length: length of each side
    """
    angle = 360.0 / n
    polyline(n, length, angle)


def arc(radius: float, angle: float) -> None:
    """Draw an arc of a circle with the given radius and angle in degrees (360 for a full circle)."""
    arc_length = 2 * math.pi * radius * angle / 360
    n = 30
    length = arc_length / n
    step_angle = angle / n
    polyline(n, length, step_angle)


def circle(radius: float) -> None:
    """Draw a circle with the given radius."""
    arc(radius, 360)


def hop(distance: float) -> None:
    """Lift the pen, move forward the given distance, and set the pen down."""
    penup()
    forward(distance)
    pendown()


def main() -> None:
    """Draw a square, a heptagon, a circle, and a half-circle arc."""
    t = Turtle()
    t.speed(1)  # slow down for visibility

    square(50)
    hop(60)
    polygon(7, 30)
    hop(60)
    circle(30)
    hop(60)
    arc(30, 180)

    # Keep the window open until clicked
    t.screen.exitonclick()


if __name__ == "__main__":
    main()
