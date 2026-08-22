"""Demonstrate key concepts from Chapter 17: Classes and Objects.

Run this script in VS Code to see examples of geometric objects (Point, Line,
Rectangle, Circle), shallow vs. deep copy, equivalence vs. identity, and
polymorphism. For visual output, run draw_shapes.py in this folder.
"""

from copy import copy, deepcopy
import math
from turtle import Turtle, penup, setpos, pendown, goto, left, forward


# --- Chapter classes ---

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
        """Draw the line using turtle.

        Uses penup/goto so repeated calls don't leave artifacts.
        """
        penup()
        setpos(self.p1.x, self.p1.y)
        pendown()
        goto(self.p2.x, self.p2.y)

    # NOTE: Complete solution to Exercise 1 (`Line.__eq__`) — coach with
    # hints, don't paste this in.
    def __eq__(self, other: object) -> bool:
        """Two Lines are equal if their endpoints match, in either order.

        >>> l1 = Line(Point(0, 0), Point(10, 10))
        >>> l2 = Line(Point(0, 0), Point(10, 10))
        >>> l1 == l2
        True
        >>> l3 = Line(Point(10, 10), Point(0, 0))
        >>> l1 == l3
        True
        >>> l4 = Line(Point(0, 0), Point(5, 5))
        >>> l1 == l4
        False
        """
        if not isinstance(other, Line):
            return False
        return (self.p1 == other.p1 and self.p2 == other.p2) or \
               (self.p1 == other.p2 and self.p2 == other.p1)

    # NOTE: Complete solution to Exercise 2 (`Line.midpoint`) — coach with
    # hints, don't paste this in.
    def midpoint(self) -> Point:
        """Return the midpoint of the line segment as a Point.

        >>> line = Line(Point(0, 0), Point(300, 0))
        >>> str(line.midpoint())
        'Point(150.0, 0.0)'
        >>> line2 = Line(Point(0, 0), Point(0, 150))
        >>> str(line2.midpoint())
        'Point(0.0, 75.0)'
        """
        x = (self.p1.x + self.p2.x) / 2
        y = (self.p1.y + self.p2.y) / 2
        return Point(x, y)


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

    def __str__(self) -> str:
        return f'Rectangle({self.width}, {self.height}, {self.corner})'

    def draw(self) -> None:
        """Draw the four sides of the rectangle using turtle.

        Delegates to each Line's draw method — a polymorphic call.
        """
        lines = self.make_lines()
        for line in lines:
            line.draw()

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        """Return four Points representing the four corners, starting from
        the upper-left corner and moving clockwise.

        >>> r = Rectangle(100, 50, Point(10, 10))
        >>> points = r.make_points()
        >>> str(points[0])
        'Point(10, 10)'
        >>> str(points[1])
        'Point(110, 10)'
        >>> str(points[2])
        'Point(110, 60)'
        >>> str(points[3])
        'Point(10, 60)'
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

    # NOTE: Complete solution to Exercise 3 (`Rectangle.midpoint`) — coach
    # with hints, don't paste this in.
    def midpoint(self) -> Point:
        """Return the center point of the rectangle.

        >>> r = Rectangle(100, 80, Point(30, 20))
        >>> str(r.midpoint())
        'Point(80.0, 60.0)'
        """
        x = self.corner.x + self.width / 2
        y = self.corner.y + self.height / 2
        return Point(x, y)

    # NOTE: Complete solution to Exercise 4 (`Rectangle.make_cross`) — coach
    # with hints, don't paste this in.
    def make_cross(self) -> tuple[Line, Line]:
        """Return two Line objects connecting opposite midpoints of the sides,
        forming a cross through the middle of the rectangle.

        >>> r = Rectangle(100, 80, Point(30, 20))
        >>> cross = r.make_cross()
        >>> len(cross)
        2
        >>> all(isinstance(l, Line) for l in cross)
        True
        """
        lines = self.make_lines()
        midpoints = [line.midpoint() for line in lines]
        # midpoints[0] = top side, midpoints[1] = right side
        # midpoints[2] = bottom side, midpoints[3] = left side
        return Line(midpoints[0], midpoints[2]), Line(midpoints[1], midpoints[3])


# NOTE: The Circle class below is the complete solution to Exercise 5 —
# coach with hints, don't paste it in.

class Circle:
    """Represents a circle by center Point and radius.

    Attributes:
        center: Point — center of the circle
        radius: float or int — radius of the circle

    >>> c = Circle(Point(50, 50), 25)
    >>> str(c)
    'Circle(Point(50, 50), 25)'
    """

    def __init__(self, center: Point, radius: float) -> None:
        self.center = center
        self.radius = radius

    def __str__(self) -> str:
        return f'Circle({self.center}, {self.radius})'

    def draw(self) -> None:
        """Draw the circle using turtle (exercise solution).

        Approximates the circle as a 30-sided polygon, matching the
        `draw_circle` helper from the Chapter 17 exercises.
        """
        radius = self.radius
        circumference = 2 * math.pi * radius
        n = 30
        length = circumference / n
        angle = 360 / n
        penup()
        setpos(self.center.x, self.center.y - radius)
        pendown()
        left(angle / 2)
        for i in range(n):
            forward(length)
            left(angle)


# --- Demonstration ---

if __name__ == '__main__':
    print('=== Chapter 17: Classes and Objects Demo ===')

    # Creating a Point
    print('\n--- Creating a Point ---')
    start = Point(0, 0)
    print(f"Point(0, 0) => {start}")

    end1 = copy(start)
    end1.translate(300, 0)
    print(f"After copy + translate(300, 0) => {end1}")

    end2 = start.translated(0, 150)
    print(f"start.translated(0, 150) => {end2}")
    print(f"start (unchanged) => {start}")

    # Creating a Line
    print('\n--- Creating a Line ---')
    line1 = Line(start, end1)
    print(f"Line(start, end1) => {line1}")

    line2 = Line(start, end2)
    print(f"Line(start, end2) => {line2}")

    # Equivalence and identity
    print('\n--- Equivalence and identity ---')
    p1 = Point(200, 100)
    p2 = Point(200, 100)
    print(f"p1 = Point(200, 100)")
    print(f"p2 = Point(200, 100)")
    print(f"p1 == p2: {p1 == p2}  (value equality via __eq__)")
    print(f"p1 is p2: {p1 is p2}  (identity — different objects)")

    # Creating a Rectangle
    print('\n--- Creating a Rectangle ---')
    corner = Point(30, 20)
    box1 = Rectangle(100, 50, corner)
    print(f"Rectangle(100, 50, Point(30, 20)) => {box1}")

    # Shallow copy — the subtle bug
    print('\n--- Shallow copy: the subtle bug ---')
    box2 = copy(box1)
    box2.grow(60, 40)
    print(f"box2 = copy(box1); box2.grow(60, 40) => {box2}")
    print(f"box1 is box2: {box1 is box2}  (different Rectangle objects)")
    print(f"box1.corner is box2.corner: {box1.corner is box2.corner}  (SHARED Point!)")

    print("Translating box2 by (30, 20)...")
    box2.translate(30, 20)
    print(f"box2 => {box2}")
    print(f"box1 => {box1}  (also moved! shared corner)")

    # Deep copy — the fix
    print('\n--- Deep copy: the fix ---')
    corner = Point(20, 20)
    box3 = Rectangle(100, 50, corner)
    print(f"box3 = Rectangle(100, 50, Point(20, 20)) => {box3}")

    box4 = deepcopy(box3)
    print(f"box4 = deepcopy(box3)")
    print(f"box3.corner is box4.corner: {box3.corner is box4.corner}  (separate Points)")

    box3.translate(50, 30)
    box4.grow(100, 60)
    print(f"After box3.translate(50, 30) => {box3}")
    print(f"After box4.grow(100, 60) => {box4}")

    # Polymorphism
    print('\n--- Polymorphism ---')
    line1 = Line(Point(0, 0), Point(300, 0))
    line2 = Line(Point(0, 0), Point(0, 150))
    corner = Point(20, 20)
    box3 = Rectangle(100, 50, corner)
    box4 = deepcopy(box3)
    shapes: list[Line | Rectangle] = [line1, line2, box3, box4]
    for shape in shapes:
        print(f"  {type(shape).__name__}: {shape} — has .draw(): {hasattr(shape, 'draw')}")

    # Circle class (exercise solution)
    print('\n--- Exercise: Circle class ---')
    c = Circle(Point(50, 50), 25)
    print(f"Circle(Point(50, 50), 25) => {c}")

    # Line.__eq__ (exercise solution)
    print('\n--- Exercise: Line.__eq__ ---')
    start1 = Point(0, 0)
    start2 = Point(0, 0)
    end = Point(200, 100)
    line_a = Line(start1, end)
    line_b = Line(start2, end)
    line_c = Line(end, start1)
    line_d = Line(start1, start2)
    print(f"line_a == line_b (same order): {line_a == line_b}")
    print(f"line_a == line_c (reverse order): {line_a == line_c}")
    print(f"line_b == line_c (transitive): {line_b == line_c}")
    print(f"line_a == line_d (different): {line_a == line_d}")

    # Line.midpoint (exercise solution)
    print('\n--- Exercise: Line.midpoint ---')
    line1 = Line(Point(0, 0), Point(300, 0))
    line2 = Line(Point(0, 0), Point(0, 150))
    mid1 = line1.midpoint()
    mid2 = line2.midpoint()
    print(f"Line((0,0), (300,0)).midpoint() => {mid1}")
    print(f"Line((0,0), (0,150)).midpoint() => {mid2}")

    # Rectangle.midpoint (exercise solution)
    print('\n--- Exercise: Rectangle.midpoint ---')
    rect = Rectangle(100, 80, Point(30, 20))
    mid = rect.midpoint()
    print(f"Rectangle(100, 80, Point(30,20)).midpoint() => {mid}")

    # Rectangle.make_cross (exercise solution)
    print('\n--- Exercise: Rectangle.make_cross ---')
    rect = Rectangle(100, 80, Point(30, 20))
    cross = rect.make_cross()
    print(f"Cross lines through Rectangle(100, 80, Point(30,20)):")
    for line in cross:
        print(f"  {line}")

    print('\n=== Demo complete ===')
    print('For visual output, run draw_shapes.py in this folder.')
