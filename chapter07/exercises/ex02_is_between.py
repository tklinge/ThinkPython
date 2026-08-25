"""
Exercise: Write a boolean function, is_between(x, y, z), that returns
True if x < y < z or if z < y < x, and False otherwise.

You can use these examples to test your function.
"""


def is_between(x: float, y: float, z: float) -> bool:
    """Return True if y is strictly between x and z (in either order).

    >>> is_between(1, 2, 3)
    True
    >>> is_between(3, 2, 1)
    True
    >>> is_between(1, 3, 2)
    False
    >>> is_between(2, 3, 1)
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
