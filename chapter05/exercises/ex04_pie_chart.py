"""
Exercise: Write an appropriately general set of functions that can
draw pie chart shapes, like the pie chart image in the Exercises
section of the reading.

Hint: Write a function called triangle that draws one triangular
segment, and then a function called draw_pie that uses triangle.

Run this file in VS Code to see your pie chart in a turtle window.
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


def triangle(radius: float, angle: float) -> None:
    """Draw one triangular pie segment with the given radius and angle.

    radius: distance from the center of the pie to its edge
    angle: angle of the segment in degrees
    """
    # YOUR CODE HERE
    pass


def draw_pie(radius: float, n_segments: int = 6) -> None:
    """Draw a pie chart made of triangular segments.

    radius: distance from the center of the pie to its edge
    n_segments: number of segments (the example has 6)
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    t = Turtle()
    t.speed(0)
    draw_pie(50)
    # Keep the window open until clicked
    t.screen.exitonclick()
