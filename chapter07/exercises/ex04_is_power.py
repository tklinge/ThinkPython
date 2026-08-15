"""
Exercise: A number, a, is a power of b if it is divisible by b and
a/b is a power of b. Write a function called is_power that takes
parameters a and b and returns True if a is a power of b.

Note: you will have to think about the base case.

You can use these examples to test your function.
"""


def is_power(a: int, b: int) -> bool:
    """Return True if a is a power of b.

    >>> is_power(65536, 2)
    True
    >>> is_power(27, 3)
    True
    >>> is_power(24, 2)
    False
    >>> is_power(1, 17)
    True
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
