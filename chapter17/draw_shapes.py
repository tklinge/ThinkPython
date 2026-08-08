"""Draw the coordinate axes and a rectangle using turtle.

Run this script in VS Code to see geometric objects drawn on screen.
Close the turtle window when done.
"""
from turtle import Turtle, penup, setpos, pendown, goto


class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Point):
            return False
        return (self.x == other.x) and (self.y == other.y)

    def translate(self, dx: float, dy: float) -> None:
        self.x += dx
        self.y += dy

    def translated(self, dx: float = 0, dy: float = 0) -> "Point":
        x = self.x + dx
        y = self.y + dy
        return Point(x, y)


class Line:
    """Represents a line segment between two Points."""

    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'

    def draw(self) -> None:
        penup()
        setpos(self.p1.x, -self.p1.y)
        pendown()
        goto(self.p2.x, -self.p2.y)


class Rectangle:
    """Represents a rectangle by width, height, and corner Point."""

    def __init__(self, width: float, height: float, corner: Point) -> None:
        self.width = width
        self.height = height
        self.corner = corner

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)

    def draw(self) -> None:
        lines = self.make_lines()
        for line in lines:
            line.draw()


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

turtle.screen.exitonclick()
