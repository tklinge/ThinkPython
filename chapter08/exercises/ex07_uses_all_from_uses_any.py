"""
Exercise: uses_all from uses_any.

Write uses_all based on uses_any: return True if the word uses ALL
letters from a required set (allowing repeats).

A working version of uses_any is included below. If you get stuck,
ask your coding assistant how to reuse uses_any for this — but be
sure to test the result!
"""


def uses_any(word: str, letters: str) -> bool:
    """Checks if a word uses any of a list of letters.

    >>> uses_any('banana', 'aeiou')
    True
    >>> uses_any('apple', 'xyz')
    False
    """
    # Working helper from the reading's Doctest section — included so you can build on it.
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False


def uses_all(word: str, required: str) -> bool:
    """Checks whether a word uses all required letters.

    >>> uses_all('banana', 'ban')
    True
    >>> uses_all('apple', 'api')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
