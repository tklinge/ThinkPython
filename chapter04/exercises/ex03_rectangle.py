"""
Exercise: Write a function called rectangle that takes a string and
two integers and draws a rectangle with the given width and height,
made up using copies of the string.

Example: rectangle('H', 5, 4) draws a 5x4 rectangle of H's.
"""


def rectangle(symbol: str, width: int, height: int) -> None:
    """Draw a rectangle of the given symbol with specified width and height.

    >>> rectangle('H', 5, 4)
    HHHHH
    HHHHH
    HHHHH
    HHHHH
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
