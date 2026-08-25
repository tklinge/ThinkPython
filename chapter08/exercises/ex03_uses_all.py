"""
Exercise: Write a function called uses_all that takes a word and a
string of letters, and that returns True if the word contains all of
the letters in the string at least once.

The outline below includes two doctests. Fill in the function so it
passes these tests, and add at least one more doctest of your own.
"""


def uses_all(word: str, required: str) -> bool:
    """Checks whether a word uses all required letters.

    >>> uses_all('banana', 'ban')
    True
    >>> uses_all('apple', 'api')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
