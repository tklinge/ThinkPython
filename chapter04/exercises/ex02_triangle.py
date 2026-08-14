"""
Exercise: Write a function called triangle that takes a string and
an integer and draws a pyramid with the given height, made up
using copies of the string.

Example: triangle('L', 5) draws a 5-level pyramid of L's.
"""


def triangle(symbol: str, height: int) -> None:
    """Draw a pyramid with the given symbol and height.

    >>> triangle('L', 3)
       L
      LLL
     LLLLL
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
