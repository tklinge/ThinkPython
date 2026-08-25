"""
Exercise: Write an appropriately general set of functions that can
draw flowers, like the flower image in the Exercises section of the
reading.

Hint: Use arc to write a function called petal that draws one petal
of a flower.

Run this file in VS Code to see your flower in a turtle window.
"""
import math
from turtle import forward, left, right, Turtle


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

def polyline(n: int, length: float, angle: float) -> None:
    """Draws line segments with the given length and angle between them.

    n: integer number of line segments
    length: length of the line segments
    angle: angle between segments (in degrees)
    """
    for i in range(n):
        forward(length)
        left(angle)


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


def petal(radius: float, angle: float) -> None:
    """Draw one petal of a flower using two arcs.

    radius: radius of the arcs that form the petal
    angle: angle of each arc in degrees
    """
    # YOUR CODE HERE
    pass


def flower(radius: float, angle: float, n_petals: int, turn: float = 60) -> None:
    """Draw a flower made of petals.

    radius: radius of the arcs that form each petal
    angle: angle of each arc in degrees
    n_petals: number of petals
    turn: angle to turn between petals, in degrees
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    t = Turtle()
    t.speed(0)
    # Experiment with the values until your flower resembles the image
    # in the reading's Exercises section.
    flower(40, 60, 6)
    # Keep the window open until clicked
    t.screen.exitonclick()
