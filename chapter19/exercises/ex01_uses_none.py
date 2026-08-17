"""
Exercise: One of the exercises in Chapter 8 asks for a function called
uses_none that takes a word and a string of forbidden letters, and
returns True if the word does not use any of the letters. The
chapter's loop-based version checks each letter one at a time.

Write a version of this function that uses set operations instead of
a for loop.

Hint: ask Copilot, "How do I compute the intersection of Python sets?"
"""


def uses_none(word: str, forbidden: str) -> bool:
    """Checks whether a word avoids forbidden letters.

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    # YOUR CODE HERE
    return False


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
