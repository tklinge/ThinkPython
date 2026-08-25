"""
Exercise: Write a Rectangle method called make_cross that:

1. Uses make_lines to get a tuple of Line objects that represent the
   four sides of the rectangle.
2. Computes the midpoints of the four lines.
3. Makes and returns a tuple of two Line objects that represent lines
   connecting opposite midpoints, forming a cross through the middle
   of the rectangle.
"""

from copy import copy


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'

    def translate(self, dx: float, dy: float) -> None:
        self.x += dx
        self.y += dy

    def translated(self, dx: float = 0, dy: float = 0) -> "Point":
        point = copy(self)
        point.translate(dx, dy)
        return point


class Line:
    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'

    def midpoint(self) -> Point:
        # Working solution from Exercise 2 — make_cross composes it.
        x = (self.p1.x + self.p2.x) / 2
        y = (self.p1.y + self.p2.y) / 2
        return Point(x, y)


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
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def make_cross(self) -> tuple[Line, Line]:
        """Make and return two Lines connecting opposite midpoints of
        the four sides, forming a cross through the middle of the
        rectangle.

        >>> corner = Point(30, 20)
        >>> rectangle = Rectangle(100, 80, corner)
        >>> lines = rectangle.make_cross()
        >>> len(lines)
        2
        >>> all(isinstance(line, Line) for line in lines)
        True
        """
        # YOUR CODE HERE
        return []


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
