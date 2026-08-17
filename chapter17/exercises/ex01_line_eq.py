"""
Exercise: Write an __eq__ method for the Line class that returns True
if the Line objects refer to Point objects that are equivalent, in
either order.

Equivalence should always be transitive — that is, if line_a and
line_b are equivalent, and line_a and line_c are equivalent, then
line_b and line_c should also be equivalent.
"""


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'

    def __eq__(self, other: object) -> bool:
        # From the chapter's "Equivalence and identity" section.
        return (self.x == other.x) and (self.y == other.y)


class Line:
    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'

    def __eq__(self, other: object) -> bool:
        """Return True if the Line objects refer to equivalent Point
        objects, in either order.

        >>> start1 = Point(0, 0)
        >>> start2 = Point(0, 0)
        >>> end = Point(200, 100)
        >>> line_a = Line(start1, end)
        >>> line_b = Line(start2, end)
        >>> line_a == line_b
        True
        >>> line_c = Line(end, start1)
        >>> line_a == line_c
        True
        >>> line_b == line_c
        True
        >>> line_d = Line(start1, start2)
        >>> line_a == line_d
        False
        """
        # YOUR CODE HERE
        return None


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
