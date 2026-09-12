"""Draw a snail by composing generalized turtle functions.

Chapter 5 worked example — the payoff of the toolkit. This file
rebuilds the chapter's generalized functions (``polygon``, ``arc``,
and ``circle``, each itself built on ``polyline``) and then composes
them into a single living shape: a snail with a spiral body, an arc
for the head, and a tiny circle eye — one continuous line, no lifting
of the pen.

Compare the two examples in this folder: ``shapes_kit.py`` composes
its shapes with ``hop`` (pen up between parts), while this snail
flows from one shape straight into the next.

Run this file in VS Code to see the turtle draw the snail.
Close the turtle window when done.
"""
import math
from turtle import Turtle, forward, left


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
    """Draw a regular polygon with n sides of the given length.

    n: number of sides
    length: length of each side
    """
    angle = 360.0 / n
    polyline(n, length, angle)


def arc(radius: float, angle: float) -> None:
    """Draw an arc of a circle with the given radius and angle.

    radius: radius of the circle
    angle: angle of the arc in degrees (360 for a full circle)
    """
    arc_length = 2 * math.pi * radius * angle / 360
    n = 30
    length = arc_length / n
    step_angle = angle / n
    polyline(n, length, step_angle)


def circle(radius: float) -> None:
    """Draw a circle with the given radius.

    radius: radius of the circle
    """
    arc(radius, 360)


def main() -> None:
    """Draw the snail: a spiral body, an arc for the head, and a circle eye."""
    t = Turtle()
    t.speed(0)  # fast drawing

    polygon(20, 9)
    arc(70, 70)
    circle(10)

    # Keep the window open until clicked
    t.screen.exitonclick()


if __name__ == "__main__":
    main()
