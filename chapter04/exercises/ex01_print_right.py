"""
Exercise: Write a function named print_right that takes a string
and prints the string with enough leading spaces that the last
letter is in column 40.

Hint: Use len(), string concatenation (+), and string repetition (*).
"""


def print_right(text: str) -> None:
    """Print text right-aligned to column 40.

    >>> print_right("Monty")
                                       Monty
    >>> print_right("Python's")
                                    Python's
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
