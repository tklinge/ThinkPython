"""
Exercise: Write a function named uses_none that takes a word and a
string of forbidden letters, and returns True if the word does not
use any of the forbidden letters.

The outline below includes two doctests. Fill in the function so it
passes these tests, and add at least one more doctest of your own.
"""


def uses_none(word: str, forbidden: str) -> bool:
    """Checks whether a word avoids forbidden letters.

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
