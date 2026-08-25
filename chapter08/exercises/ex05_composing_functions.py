"""
Exercise: Composing functions.

You might have noticed that the functions you wrote in the previous
exercises had a lot in common. In fact, they are so similar you can
often use one function to write another.

The reading showed that uses_none can be written as:

    return not uses_any(word, forbidden)

There is also a similarity between uses_only and uses_all that you
can take advantage of. Write a version of uses_all that calls
uses_only. A working version of uses_only is included below.
"""


# ---- Working helper from Exercise 2 (not part of the exercise) ----
def uses_only(word: str, available: str) -> bool:
    """Checks whether a word uses only the available letters.

    >>> uses_only('banana', 'ban')
    True
    >>> uses_only('apple', 'apl')
    False
    """
    for letter in word.lower():
        if letter not in available.lower():
            return False
    return True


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
