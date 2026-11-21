"""Render the arcade's coordinate grid and a power-up box using turtle.

Chapter 17 worked example: a visual `turtle` version of the `Point`,
`Line`, and `Rectangle` objects from `world_builder.py`. Here the two
axes are `Line` beams and the power-up box is a `Rectangle`. One wrinkle:
the reading's inline turtle calls use raw coordinates, while this file
flips the y-axis when drawing (each Point's y is negated), so the
pictures line up with the object diagrams' "y grows down" screen
convention.

Run this file in VS Code to see the grid and the box drawn on screen.
Close the turtle window when done.
"""
from turtle import Turtle, penup, setpos, pendown, goto


class Point:
    """Represents a point in 2-D space, in screen coordinates (y grows down).

    Attributes:
        x: float or int — x coordinate
        y: float or int — y coordinate

    >>> p = Point(3, 4)
    >>> str(p)
    'Point(3, 4)'
    >>> Point(3, 4) == Point(3, 4)
    True
    """

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'

    def __eq__(self, other: object) -> bool:
        """Two Points are equal if both coordinates match.

        >>> Point(200, 100) == Point(200, 100)
        True
        >>> Point(200, 100) == Point(200, 101)
        False
        """
        if not isinstance(other, Point):
            return False
        return (self.x == other.x) and (self.y == other.y)

    def translate(self, dx: float, dy: float) -> None:
        """Modify the Point in place by adding dx to x and dy to y.

        Impure — modifies the object.

        >>> p = Point(10, 20)
        >>> p.translate(5, -3)
        >>> str(p)
        'Point(15, 17)'
        """
        self.x += dx
        self.y += dy

    def translated(self, dx: float = 0, dy: float = 0) -> "Point":
        """Return a new Point shifted by dx and dy, leaving self alone.

        Pure — does not modify self.

        >>> p = Point(10, 20)
        >>> str(p.translated(5, -3))
        'Point(15, 17)'
        >>> str(p)
        'Point(10, 20)'
        """
        x = self.x + dx
        y = self.y + dy
        return Point(x, y)


class Line:
    """Represents a line segment (a laser beam) between two Points.

    Attributes:
        p1: Point — one endpoint
        p2: Point — the other endpoint

    >>> beam = Line(Point(0, 0), Point(300, 0))
    >>> str(beam)
    'Line(Point(0, 0), Point(300, 0))'
    """

    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'

    def draw(self) -> None:
        """Draw this beam on the turtle canvas."""
        # Note the negated y: the turtle's y-axis points up, but the
        # object diagrams use a screen convention where y grows down.
        penup()
        setpos(self.p1.x, -self.p1.y)
        pendown()
        goto(self.p2.x, -self.p2.y)


class Rectangle:
    """Represents a rectangle (a power-up box) by width, height, and corner.

    Attributes:
        width: float or int — horizontal size
        height: float or int — vertical size
        corner: Point — upper-left corner (screen coordinates)

    >>> box = Rectangle(100, 50, Point(30, -20))
    >>> box.width, box.height
    (100, 50)
    """

    def __init__(self, width: float, height: float, corner: Point) -> None:
        self.width = width
        self.height = height
        self.corner = corner

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        """Return the four corners, going clockwise from the stored corner.

        >>> box = Rectangle(100, 50, Point(30, -20))
        >>> [str(p) for p in box.make_points()]
        ['Point(30, -20)', 'Point(130, -20)', 'Point(130, 30)', 'Point(30, 30)']
        """
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        """Return the four sides of the box, in the same order as make_points.

        >>> box = Rectangle(100, 50, Point(30, -20))
        >>> sides = box.make_lines()
        >>> len(sides)
        4
        >>> str(sides[0])
        'Line(Point(30, -20), Point(130, -20))'
        """
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self) -> None:
        """Draw the box by drawing its four sides."""
        for line in self.make_lines():
            line.draw()


def main() -> None:
    """Draw the x-axis, the y-axis, and a power-up box."""
    # Create the geometric objects
    start = Point(0, 0)
    end1 = start.translated(300, 0)
    end2 = start.translated(0, -150)

    line1 = Line(start, end1)  # x axis
    line2 = Line(start, end2)  # y axis

    corner = Point(30, -20)
    box = Rectangle(100, 50, corner)

    # Draw
    turtle = Turtle()
    turtle.speed(1)

    line1.draw()
    line2.draw()
    box.draw()

    # Keep the window open until clicked
    turtle.screen.exitonclick()


if __name__ == '__main__':
    main()
