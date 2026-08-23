"""Geometry helpers built from return values.

Chapter 7 worked example: pure functions with return values, the
math module, and using one function's return value as part of an
expression.
"""
import math


def circle_area(radius: float) -> float:
    """Return the area of a circle with the given radius.

    >>> circle_area(1.0)
    3.141592653589793
    """
    return math.pi * radius**2


def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Return the straight-line distance between two points.

    >>> distance(1, 2, 4, 6)
    5.0
    """
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    return math.sqrt(dsquared)


def is_same_point(x1: float, y1: float, x2: float, y2: float) -> bool:
    """Return True if both points share the same coordinates.

    >>> is_same_point(3, 4, 3, 4)
    True
    >>> is_same_point(3, 4, 4, 4)
    False
    """
    return distance(x1, y1, x2, y2) == 0.0


if __name__ == "__main__":
    print("Geometry helpers")
    radius = math.sqrt(42 / math.pi)
    print(f"radius = {radius}")
    print(f"circle_area({radius}) = {circle_area(radius)}")
    print(f"distance(1, 2, 4, 6) = {distance(1, 2, 4, 6)}")
    print(f"is_same_point(1.0, 2.0, 1, 2) = {is_same_point(1.0, 2.0, 1, 2)}")
