"""
Exercise: The greatest common divisor (GCD) of a and b is the largest
number that divides both of them with no remainder.

One way to find the GCD of two numbers is based on the observation
that if r is the remainder when a is divided by b, then gcd(a, b) =
gcd(b, r). As a base case, we can use gcd(a, 0) = a.

Write a function called gcd that takes parameters a and b and returns
their greatest common divisor.

You can use these examples to test your function.
"""


def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b.

    >>> gcd(12, 8)
    4
    >>> gcd(13, 17)
    1
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
