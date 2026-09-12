"""Hero's map: answer quest questions by returning values.

Chapter 7 worked example. The hero stands on a grid map; instead of
printing, each function *returns* a value, so the program can combine
them — that reuse of a return value inside another expression is what
this chapter calls composition.

- ``distance`` measures how far the hero walks between two points
  (the Pythagorean theorem — the reading's incremental-development
  example, finished as a pure function).
- ``is_same_spot`` is a boolean function that *reuses* ``distance``.
- ``circle_area`` and its inverse ``radius_for_area`` show two more
  pure functions working together.

Run it from the chapter folder:

    python3 examples/hero_map.py
"""
import math


def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Return the straight-line distance between two points on the map.

    >>> distance(1, 2, 4, 6)
    5.0
    """
    dx = x2 - x1
    dy = y2 - y1
    return math.sqrt(dx * dx + dy * dy)


def is_same_spot(x1: float, y1: float, x2: float, y2: float) -> bool:
    """Return True if the two points are the same spot (distance zero).

    A boolean function that reuses distance's return value.

    >>> is_same_spot(3, 4, 3, 4)
    True
    >>> is_same_spot(3, 4, 4, 4)
    False
    """
    return distance(x1, y1, x2, y2) == 0.0


def circle_area(radius: float) -> float:
    """Return the area of a circle with the given radius.

    >>> circle_area(2)
    12.566370614359172
    """
    return math.pi * radius * radius


def radius_for_area(area: float) -> float:
    """Return the radius whose circle covers the given area (inverse of circle_area).

    >>> radius_for_area(circle_area(3))
    3.0
    """
    return math.sqrt(area / math.pi)


def main() -> None:
    """Report a little quest: walk distance, arrival check, lantern size."""
    print("Hero's Map")
    print("The hero is at (1, 2); the treasure is at (4, 6).")
    print()
    walk = distance(1, 2, 4, 6)
    print("Walk distance to the treasure:", walk)
    print("Is the hero already at the treasure?", is_same_spot(1, 2, 4, 6))
    print("Is (1, 2) the same spot as (1, 2)?", is_same_spot(1, 2, 1, 2))
    print()
    glow = radius_for_area(100)
    print("A lantern that covers 100 square units needs radius",
          round(glow, 2))


if __name__ == "__main__":
    main()
