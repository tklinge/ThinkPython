"""
Exercise: Write a Rectangle method called midpoint that finds the
point in the center of a rectangle and returns the result as a Point
object.
"""


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'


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

    def midpoint(self) -> Point:
        """Find the point in the center of the rectangle and return
        it as a Point object.

        >>> corner = Point(30, 20)
        >>> rectangle = Rectangle(100, 80, corner)
        >>> mid = rectangle.midpoint()
        >>> print(mid)
        Point(80.0, 60.0)
        """
        # YOUR CODE HERE
        return Point(0, 0)


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
