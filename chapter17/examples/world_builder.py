"""Build a tiny 2-D arcade world out of objects.

Chapter 17 worked example. You'll assemble a small game world from three
classes — a `Point` (a position on the grid), a `Line` (a laser beam), and
a `Rectangle` (a power-up box) — and use the object skills the chapter
teaches to manipulate the world:

- Composition: a `Line` holds two `Point` endpoints; a `Rectangle` holds a
  `Point` corner plus its width and height.
- Equivalence vs. identity: two boxes in the same spot are *equal*
  (`==`) but not the *same object* (`is`).
- Shallow vs. deep copy: a shallow `copy` shares the corner Point (a
  sneaky bug); a `deepcopy` gives a truly independent box (a safe
  "save game").
- Polymorphism: one `render_world` function draws every object, whatever
  its type.

The classes build on Chapter 16's method pattern: `__init__`, `__str__`,
and impure (translate/grow) versus pure (translated) methods.

Run from the chapter folder (no window needed):

    python3 examples/world_builder.py

For a visual version, run `examples/arcade_screen.py` (turtle needs a
graphical environment).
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
    """Represents a line segment (a laser beam) between two Points.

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
        """Draw the beam using turtle with raw coordinates."""
        penup()
        setpos(self.p1.x, self.p1.y)
        pendown()
        goto(self.p2.x, self.p2.y)


class Rectangle:
    """Represents a rectangle (a power-up box) by width, height, and corner.

    Attributes:
        width: float or int — width of the box
        height: float or int — height of the box
        corner: Point — upper-left corner

    >>> r = Rectangle(100, 50, Point(30, 20))
    >>> str(r)
    'Rectangle(100, 50, corner=Point(30, 20))'
    """

    def __init__(self, width: float, height: float, corner: Point) -> None:
        self.width = width
        self.height = height
        self.corner = corner

    def __str__(self) -> str:
        return f'Rectangle({self.width}, {self.height}, corner={self.corner})'

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        """Return the four corners of the box as Points (composition)."""
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        """Return the four edges of the box as Lines (composition)."""
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self) -> None:
        """Draw the box by drawing each of its edges — a polymorphic call."""
        for line in self.make_lines():
            line.draw()

    def grow(self, dwidth: float, dheight: float) -> None:
        """Grow the box by dwidth and dheight.

        Impure — modifies the object in place.

        >>> r = Rectangle(100, 50, Point(10, 10))
        >>> r.grow(60, 40)
        >>> r.width, r.height
        (160, 90)
        """
        self.width += dwidth
        self.height += dheight

    def translate(self, dx: float, dy: float) -> None:
        """Move the box by dx and dy.

        Impure — modifies the corner Point in place.

        >>> corner = Point(10, 20)
        >>> r = Rectangle(100, 50, corner)
        >>> r.translate(30, 40)
        >>> str(r.corner)
        'Point(40, 60)'
        """
        self.corner.translate(dx, dy)


def render_world(world: list[Line | Rectangle]) -> None:
    """Draw every object in the world, whatever its type.

    Polymorphism (Chapter 17): the function works with a `Line`, a
    `Rectangle`, or any other class that defines a `draw` method.
    """
    for obj in world:
        obj.draw()


def main() -> None:
    """Build a tiny arcade world and demo the object skills (no window)."""
    print('=== Build a tiny arcade world (Chapter 17) ===')

    # Spawn positions, a beam, and a power-up box (composition + attributes)
    print('\n--- Spawn a position, a laser beam, and a power-up box ---')
    origin = Point(0, 0)
    tip = origin.translated(300, 0)
    print(f'origin = {origin}  (x={origin.x}, y={origin.y})')
    beam = Line(origin, tip)
    box = Rectangle(100, 50, Point(30, 20))
    print(f'laser beam: {beam}')
    print(f'power-up box: {box}')

    # Equivalence and identity
    print('\n--- Are two boxes the same? ---')
    a = Point(200, 100)
    b = Point(200, 100)
    print(f'a == b: {a == b}  (same position, so EQUAL)')
    print(f'a is b: {a is b}  (but two different objects)')

    # Shallow copy — the subtle shared bug
    print('\n--- Shallow copy: the sneaky shared bug ---')
    box_b = copy(box)
    box_b.grow(60, 40)
    box_b.translate(30, 20)
    print(f'box_b = copy(box), then we moved and grew it')
    print(f'box.corner is box_b.corner: {box.corner is box_b.corner}  (SHARED Point!)')
    print(f'box is now {box}  (it moved too!)')

    # Deep copy — the safe "save game"
    print('\n--- Deep copy: a safe save game ---')
    box_c = Rectangle(100, 50, Point(20, 20))
    box_d = deepcopy(box_c)
    box_c.translate(50, 30)
    box_d.grow(100, 60)
    print(f'box_c.corner is box_d.corner: {box_c.corner is box_d.corner}'
          '  (independent)')
    print(f'box_c after translate: {box_c}')
    print(f'box_d after grow: {box_d}  (box_c untouched)')

    # Polymorphism
    print('\n--- Polymorphism: one render function, any object ---')
    world: list[Line | Rectangle] = [beam, box, box_d]
    for obj in world:
        print(f'  {type(obj).__name__}: {obj}  (has .draw(): {hasattr(obj, "draw")})')
    print('  render_world(world) draws every object — one call, many types')

    print('\n=== World built ===')


if __name__ == '__main__':
    main()
