"""Recursive math with return values.

Chapter 7 worked example: recursion with return values (factorial and
fibonacci), input validation with isinstance, and a verbose variant of
factorial whose print scaffolding makes the flow of execution visible.
"""


def factorial(n: int) -> int | None:
    """Return the factorial of n, or None if n is not a non-negative int.

    >>> factorial(0)
    1
    >>> factorial(5)
    120
    """
    if not isinstance(n, int):
        print("factorial is only defined for integers.")
        return None
    elif n < 0:
        print("factorial is not defined for negative numbers.")
        return None
    elif n == 0:
        return 1
    else:
        return n * factorial(n - 1)


def factorial_verbose(n: int) -> int:
    """Return factorial(n), printing one line per call (scaffolding).

    >>> factorial_verbose(2)
        factorial 2
      factorial 1
    factorial 0
    returning 1
      returning 1
        returning 2
    2
    """
    space = " " * (2 * n)
    print(space + "factorial " + str(n))
    if n == 0:
        print(space + "returning 1")
        return 1
    else:
        recurse = factorial_verbose(n - 1)
        result = n * recurse
        print(space + "returning " + str(result))
        return result


def fibonacci(n: int) -> int:
    """Return the nth Fibonacci number (fibonacci(0) is 0).

    >>> fibonacci(0)
    0
    >>> fibonacci(6)
    8
    """
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print("Recursive math")
    print("factorial(0) = " + str(factorial(0)))
    print("factorial(5) = " + str(factorial(5)))
    print("factorial(-2) = " + str(factorial(-2)))
    print("factorial(1.5) = " + str(factorial(1.5)))
    print()
    print("Fibonacci numbers:")
    for i in range(10):
        print("  fibonacci(" + str(i) + ") = " + str(fibonacci(i)))
    print()
    print("Verbose factorial(3):")
    factorial_verbose(3)
