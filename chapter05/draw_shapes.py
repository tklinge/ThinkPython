"""Draw polygons, arcs, and circles using Python turtle graphics.

This script demonstrates the polyline, polygon, arc, and circle functions
from Chapter 5 of Think Python.

Run this script in VS Code to see the turtle draw various shapes.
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


# Draw example shapes
turtle = Turtle()
turtle.speed(1)  # Slow down for visibility

# Draw a 7-sided polygon
polygon(n=7, length=30)

# Move over and draw a circle
turtle.penup()
turtle.forward(100)
turtle.pendown()
circle(radius=30)

# Move over and draw an arc (half circle)
turtle.penup()
turtle.forward(100)
turtle.pendown()
arc(radius=30, angle=180)

# Keep the window open until clicked
turtle.screen.exitonclick()
