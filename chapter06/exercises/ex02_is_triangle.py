"""
Exercise: If you are given three sticks, you may or may not be able to
arrange them in a triangle. For example, if one of the sticks is 12
inches long and the other two are one inch long, you will not be able
to get the short sticks to meet in the middle. For any three lengths,
there is a test to see if it is possible to form a triangle:

    If any of the three lengths is greater than the sum of the other
    two, then you cannot form a triangle. Otherwise, you can. (If the
    sum of two lengths equals the third, they form what is called a
    "degenerate" triangle.)

Write a function named is_triangle that takes three integers as
arguments, and that prints either "Yes" or "No", depending on whether
you can or cannot form a triangle from sticks with the given lengths.

Hint: Use a chained conditional.
"""


def is_triangle(a: int, b: int, c: int) -> None:
    """Print "Yes" if sticks with the given lengths can form a triangle,
    otherwise print "No".

    >>> is_triangle(4, 5, 6)
    Yes
    >>> is_triangle(1, 2, 3)
    Yes
    >>> is_triangle(6, 2, 3)
    No
    >>> is_triangle(1, 1, 12)
    No
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
