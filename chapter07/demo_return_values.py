"""Test return values: circle_area, distance, factorial, and fibonacci.

Run this script in VS Code to see examples of functions that return values.
"""
import math


def circle_area(radius: float) -> float:
    """Compute the area of a circle with the given radius."""
    return math.pi * radius**2


def repeat_string(word: str, n: int) -> str:
    """Return the word repeated n times (pure function version)."""
    return word * n


def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    """Compute the distance between two points."""
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    return math.sqrt(dsquared)


def factorial(n: int) -> int | None:
    """Compute the factorial of n with input validation."""
    if not isinstance(n, int):
        print('factorial is only defined for integers.')
        return None
    elif n < 0:
        print('factorial is not defined for negative numbers.')
        return None
    elif n == 0:
        return 1
    else:
        return n * factorial(n - 1)  # type: ignore[return-value]


def fibonacci(n: int) -> int:
    """Compute the nth Fibonacci number."""
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


def factorial_verbose(n: int) -> int:
    """Compute factorial with debug scaffolding showing call depth."""
    space = ' ' * (4 * n)
    print(space, 'factorial', n)
    if n == 0:
        print(space, 'returning 1')
        return 1
    else:
        recurse = factorial_verbose(n - 1)
        result = n * recurse
        print(space, 'returning', result)
        return result


# Demonstrate return values
if __name__ == '__main__':
    print('=== Return Values Demo ===')
    print()

    # circle_area
    r = 3.0
    a = circle_area(r)
    print(f'circle_area({r}) = {a}')
    print()

    # repeat_string (pure function)
    line = repeat_string('Spam, ', 4)
    print(f'repeat_string result: {line}')
    print()

    # distance
    d = distance(1, 2, 4, 6)
    print(f'distance(1, 2, 4, 6) = {d}')
    print()

    # factorial
    print(f'factorial(0) = {factorial(0)}')
    print(f'factorial(1) = {factorial(1)}')
    print(f'factorial(5) = {factorial(5)}')
    print()

    # factorial with bad input
    print('Bad inputs:')
    print(f'factorial(1.5) = {factorial(1.5)}')  # type: ignore[arg-type]
    print(f'factorial(-2) = {factorial(-2)}')
    print(f"factorial('hello') = {factorial('hello')}")  # type: ignore[arg-type]
    print()

    # fibonacci
    print('Fibonacci numbers:')
    for i in range(10):
        print(f'  fibonacci({i}) = {fibonacci(i)}')
    print()

    # verbose factorial (scaffolding demo)
    print('Verbose factorial(3):')
    factorial_verbose(3)
