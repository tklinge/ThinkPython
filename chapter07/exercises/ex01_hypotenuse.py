"""
Exercise: Use incremental development to write a function called hypot
that returns the length of the hypotenuse of a right triangle given
the lengths of the other two legs as arguments.

Note: There's a function in the math module called hypot that does
the same thing, but you should not use it for this exercise!

Even if you can write the function correctly on the first try, start
with a function that always returns 0 and practice making small
changes, testing as you go.
When you are done, the function should only return a value -- it
should not display anything.
"""

import math


def hypot(a: float, b: float) -> float:
    """Return the length of the hypotenuse of a right triangle with legs a and b.

    >>> hypot(3.0, 4.0)
    5.0
    >>> hypot(5.0, 12.0)
    13.0
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
