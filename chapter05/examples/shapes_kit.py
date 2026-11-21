"""Space scene: build the shape toolkit, then compose it into a tiny sky.

Chapter 5 worked example. This file first walks the chapter's
generalization chain — ``square`` -> ``polyline`` -> ``polygon`` ->
``arc`` -> ``circle`` — turning each specific drawing into a
generalized, parameterized function. Then ``main`` composes those
functions into a small space scene, using ``hop`` (penup/pendown) to
move the turtle between parts without drawing a stray line:

- a 5-point **star** (``polyline`` with a 144-degree turn),
- a **planet** (``circle``),
- a **satellite** (``polygon``),
- a **comet** (``arc`` for the tail).

Each part is just a toolkit function with different arguments — that
reuse is the payoff of generalization.

Run it from the chapter folder (turtle needs a graphical environment):

    python3 examples/shapes_kit.py
"""
import math
from turtle import Turtle, forward, left, penup, pendown


def square(length: float) -> None:
    """Draw a square with the given side length."""
    for i in range(4):
        forward(length)
        left(90)


def polyline(n: int, length: float, angle: float) -> None:
    """Draw n line segments, each length units, turning angle degrees after each.

    n: integer number of segments
    length: length of each segment
    angle: turn after each segment, in degrees
    """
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
    """Draw an arc of a circle with the given radius and angle.

    The angle is in degrees; 360 draws a full circle.
    """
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


def star(length: float) -> None:
    """Draw a 5-pointed star by turning 144 degrees after each of 5 segments."""
    polyline(5, length, 144)


def main() -> None:
    """Draw a star, a planet, a satellite, and a comet in a row."""
    t = Turtle()
    t.speed(1)  # slow down for visibility

    # The star — polyline reused with a star-shaped turn.
    star(30)
    hop(50)

    # The planet — a full circle, and its little moon.
    circle(30)
    hop(40)
    circle(8)
    hop(50)

    # The satellite — a 4-sided polygon.
    polygon(4, 20)
    hop(50)

    # The comet — a dot body with an arc for its tail.
    circle(6)
    hop(12)
    arc(20, 180)

    # Keep the window open until clicked
    t.screen.exitonclick()


if __name__ == "__main__":
    main()
