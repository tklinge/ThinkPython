"""
Exercise: The Ackermann function, A(m, n), is defined:

    A(m, n) = n + 1                if m = 0
             A(m - 1, 1)           if m > 0 and n = 0
             A(m - 1, A(m, n - 1)) if m > 0 and n > 0

Write a function named ackermann that evaluates the Ackermann
function.

You can use these examples to test your function.

If you call this function with values bigger than 4, you get a
RecursionError, for example calling ackermann(5, 5) ends with:

    RecursionError: maximum recursion depth exceeded

To see why, add a print statement to the beginning of the function to
display the values of the parameters, and then run the examples again.
"""


def ackermann(m: int, n: int) -> int:
    """Return the value of the Ackermann function A(m, n).

    >>> ackermann(3, 2)
    29
    >>> ackermann(3, 3)
    61
    >>> ackermann(3, 4)
    125
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
