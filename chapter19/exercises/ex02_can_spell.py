"""
Exercise: Scrabble is a board game where the objective is to use letter
tiles to spell words. For example, if we have tiles with the letters
T, A, B, L, E, we can spell BELT and LATE using a subset of the tiles
— but we can't spell BEET because we don't have two E's.

Write a function that takes a string of letters and a word, and checks
whether the letters can spell the word, taking into account how many
times each letter appears.
"""
from collections import Counter


def can_spell(letters: str, word: str) -> bool:
    """Check whether the letters can spell the word.

    >>> can_spell('table', 'belt')
    True
    >>> can_spell('table', 'late')
    True
    >>> can_spell('table', 'beet')
    False
    """
    # YOUR CODE HERE
    return False


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
