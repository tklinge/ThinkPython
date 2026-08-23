"""Shape library: the chapter's `Point`, `Line`, and `Rectangle` classes.

Chapter 17 worked example: the reading's geometry classes re-homed as a
self-contained library. It shows composition (a `Rectangle` contains a
`Point` corner, a `Line` contains two `Point` endpoints), equivalence
versus identity (`==` compares values, `is` compares objects), shallow
versus deep copy (`copy.copy` vs. `copy.deepcopy` — Chapter 15), and
polymorphism (one `render_shapes` function that accepts any of the shape
types — Chapter 17). The classes build on Chapter 16's method pattern:
`__init__`, `__str__`, invariant checking with `assert`, and impure
(translate/grow) versus pure (`translated`) methods.

Run from anywhere:

    python3 examples/shape_library.py

For a visual version, run `examples/axes_and_rectangle.py` (turtle
requires a graphical environment).
"""

from copy import copy, deepcopy
from turtle import penup, setpos, pendown, goto


class Point:
    """Represents a point in 2-D space.

    Attributes:
        x: float or int — x coordinate
        y: float or int — y coordinate

    >>> p = Point(3, 4)
    >>> str(p)
    'Point(3, 4)'
    >>> Point(3, 4) == Point(3, 4)
    True
    >>> Point(3, 4) == Point(3, 5)
    False
    """

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'

    def __eq__(self, other: object) -> bool:
        """Two Points are equal if their coordinates match.

        >>> Point(200, 100) == Point(200, 100)
        True
        >>> Point(200, 100) == Point(200, 101)
        False
        """
        if not isinstance(other, Point):
            return False
        return (self.x == other.x) and (self.y == other.y)

    def translate(self, dx: float, dy: float) -> None:
        """Modify the Point by adding dx to x and dy to y.

        Impure — modifies the object in place.

        >>> p = Point(10, 20)
        >>> p.translate(5, -3)
        >>> str(p)
        'Point(15, 17)'
        """
        self.x += dx
        self.y += dy

    def translated(self, dx: float = 0, dy: float = 0) -> "Point":
        """Return a new Point translated by dx and dy.

        Pure — does not modify self.

        >>> p = Point(10, 20)
        >>> str(p.translated(5, -3))
        'Point(15, 17)'
        >>> str(p)
        'Point(10, 20)'
        """
        point = copy(self)
        point.translate(dx, dy)
        return point


class Line:
    """Represents a line segment between two Points.

    Attributes:
        p1: Point — first endpoint
        p2: Point — second endpoint

    >>> line = Line(Point(0, 0), Point(10, 10))
    >>> str(line)
    'Line(Point(0, 0), Point(10, 10))'
    """

    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'

    def draw(self) -> None:
        """Draw the line using turtle with raw coordinates."""
        penup()
        setpos(self.p1.x, self.p1.y)
        pendown()
        goto(self.p2.x, self.p2.y)


class Rectangle:
    """Represents a rectangle by width, height, and corner Point.

    Attributes:
        width: float or int — width of the rectangle
        height: float or int — height of the rectangle
        corner: Point — upper-left corner

    >>> r = Rectangle(100, 50, Point(30, 20))
    >>> str(r)
    'Rectangle(100, 50, Point(30, 20))'
    """

    def __init__(self, width: float, height: float, corner: Point) -> None:
        self.width = width
        self.height = height
        self.corner = corner
        assert width > 0 and height > 0, 'width and height must be positive'

    def __str__(self) -> str:
        return f'Rectangle({self.width}, {self.height}, {self.corner})'

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        """Return four Points representing the four corners, starting from
        the upper-left corner and moving clockwise.

        >>> r = Rectangle(100, 50, Point(10, 10))
        >>> points = r.make_points()
        >>> str(points[0])
        'Point(10, 10)'
        >>> str(points[1])
        'Point(110, 10)'
        """
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        """Return four Line objects representing the four sides.

        >>> r = Rectangle(10, 20, Point(5, 5))
        >>> lines = r.make_lines()
        >>> len(lines)
        4
        >>> all(isinstance(l, Line) for l in lines)
        True
        """
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self) -> None:
        """Draw the four sides using turtle.

        Delegates to each Line's draw method — a polymorphic call.
        """
        for line in self.make_lines():
            line.draw()

    def grow(self, dwidth: float, dheight: float) -> None:
        """Grow the rectangle by dwidth and dheight.

        Impure — modifies the object in place.

        >>> r = Rectangle(100, 50, Point(10, 10))
        >>> r.grow(60, 40)
        >>> r.width, r.height
        (160, 90)
        """
        self.width += dwidth
        self.height += dheight

    def translate(self, dx: float, dy: float) -> None:
        """Move the rectangle by dx and dy.

        Impure — modifies the corner Point in place.

        >>> corner = Point(10, 20)
        >>> r = Rectangle(100, 50, corner)
        >>> r.translate(30, 40)
        >>> str(r.corner)
        'Point(40, 60)'
        """
        self.corner.translate(dx, dy)


def render_shapes(shapes: list[Line | Rectangle]) -> None:
    """Draw every shape, whatever its type.

    Polymorphism (Chapter 17): the function works with `Line`, `Rectangle`,
    or any other class that defines a `draw` method.
    """
    for shape in shapes:
        shape.draw()


def main() -> None:
    """Print a demo of attributes, copies, and polymorphism (no turtle window)."""
    print('=== Chapter 17: Shape Library Demo ===')

    # Creating objects and accessing attributes
    print('\n--- Creating a Point ---')
    start = Point(0, 0)
    end1 = start.translated(300, 0)
    print(f'start = Point(0, 0) => {start}')
    print(f'start.x = {start.x}, end1.y = {end1.y}')

    line1 = Line(start, end1)
    box = Rectangle(100, 50, Point(30, 20))
    print(f'line1 = Line(start, end1) => {line1}')
    print(f'box.corner.x = {box.corner.x}, box.width = {box.width}')

    # Equivalence and identity
    print('\n--- Equivalence and identity ---')
    p1 = Point(200, 100)
    p2 = Point(200, 100)
    print(f'p1 == p2: {p1 == p2}  (value equality via __eq__)')
    print(f'p1 is p2: {p1 is p2}  (identity — different objects)')

    # Shallow copy — the subtle bug
    print('\n--- Shallow copy: the subtle bug ---')
    box2 = copy(box)
    box2.grow(60, 40)
    box2.translate(30, 20)
    print(f'box2 = copy(box); box2.grow(60, 40); box2.translate(30, 20) => {box2}')
    print(f'box1 corner is box2 corner: {box.corner is box2.corner}  (SHARED Point!)')
    print(f'box => {box}  (also moved! shared corner)')

    # Deep copy — the fix
    print('\n--- Deep copy: the fix ---')
    box3 = Rectangle(100, 50, Point(20, 20))
    box4 = deepcopy(box3)
    box3.translate(50, 30)
    box4.grow(100, 60)
    print(f'box3.corner is box4.corner: {box3.corner is box4.corner}  (separate Points)')
    print(f'After box3.translate(50, 30) => {box3}')
    print(f'After box4.grow(100, 60) => {box4}  (box3 untouched)')

    # Polymorphism
    print('\n--- Polymorphism ---')
    shapes: list[Line | Rectangle] = [line1, box, box4]
    for shape in shapes:
        print(f'  {type(shape).__name__}: {shape} — has .draw(): {hasattr(shape, "draw")}')
    print('  render_shapes(shapes) would turtle-draw all of them — same call, different types')

    print('\n=== Demo complete ===')


if __name__ == '__main__':
    main()
