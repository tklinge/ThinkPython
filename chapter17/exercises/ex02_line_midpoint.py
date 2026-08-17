"""
Exercise: Write a Line method called midpoint that computes the
midpoint of a line segment and returns the result as a Point object.
"""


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

    def midpoint(self) -> Point:
        """Compute the midpoint of the line segment and return it
        as a Point object.

        >>> start = Point(0, 0)
        >>> end1 = Point(300, 0)
        >>> line1 = Line(start, end1)
        >>> mid1 = line1.midpoint()
        >>> print(mid1)
        Point(150.0, 0.0)
        >>> end2 = Point(0, 150)
        >>> line2 = Line(start, end2)
        >>> mid2 = line2.midpoint()
        >>> print(mid2)
        Point(0.0, 75.0)
        """
        # YOUR CODE HERE
        return Point(0, 0)


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
