"""
Exercise: Write a definition for a class named Circle with attributes
center and radius, where center is a Point object and radius is a
number. Include special methods __init__ and __str__, and a method
called draw that uses turtle functions to draw the circle.

You can use the following function as a guide, which is a version of
the circle function we wrote in Chapter 5. Position the turtle at the
top of the circle (center.y - radius) before drawing.

    import math

    def draw_circle(radius: float) -> None:
        circumference = 2 * math.pi * radius
        n = 30
        length = circumference / n
        angle = 360 / n
        left(angle / 2)
        for i in range(n):
            forward(length)
            left(angle)
"""

import math
from turtle import Turtle, penup, setpos, pendown, goto, left, forward


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'


class Line:
    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'

    def draw(self) -> None:
        penup()
        setpos(self.p1.x, self.p1.y)
        pendown()
        goto(self.p2.x, self.p2.y)


class Rectangle:
    """Represents a rectangle.

    attributes: width, height, corner.
    """

    def __init__(self, width: float, height: float, corner: Point) -> None:
        self.width = width
        self.height = height
        self.corner = corner

    def __str__(self) -> str:
        return f'Rectangle({self.width}, {self.height}, {self.corner})'

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        p1 = self.corner
        p2 = Point(p1.x + self.width, p1.y)
        p3 = Point(p2.x, p2.y + self.height)
        p4 = Point(p1.x, p3.y)
        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self) -> None:
        lines = self.make_lines()
        for line in lines:
            line.draw()

    def midpoint(self) -> Point:
        # Working solution from Exercise 3 — the test below uses it.
        x = self.corner.x + self.width / 2
        y = self.corner.y + self.height / 2
        return Point(x, y)


# ---- Complete the Circle class below as part of the exercise ----

class Circle:
    """Represents a circle by center Point and radius."""

    def __init__(self, center: Point, radius: float) -> None:
        """Store center and radius as attributes."""
        # YOUR CODE HERE
        pass

    def __str__(self) -> str:
        """Return a string representation of the circle."""
        # YOUR CODE HERE
        return ''

    def draw(self) -> None:
        """Draw the circle using turtle functions (see the guide
        function in the module docstring)."""
        # YOUR CODE HERE
        pass


def main() -> None:
    """Fit a Circle inside a square Rectangle and draw both."""
    corner = Point(20, 20)
    rectangle = Rectangle(100, 100, corner)

    center = rectangle.midpoint()
    radius = rectangle.height / 2

    circle = Circle(center, radius)
    print(circle)

    turtle = Turtle()
    turtle.speed(0)
    rectangle.draw()
    circle.draw()
    turtle.screen.exitonclick()


if __name__ == '__main__':
    main()
