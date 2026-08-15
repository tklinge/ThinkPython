"""
Exercise: Write a function called uses_only that takes a word and a
string of letters, and that returns True if the word contains only
letters in the string.

The outline below includes two doctests. Fill in the function so it
passes these tests, and add at least one more doctest of your own.
"""


def uses_only(word: str, available: str) -> bool:
    """Checks whether a word uses only the available letters.

    >>> uses_only('banana', 'ban')
    True
    >>> uses_only('apple', 'apl')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
