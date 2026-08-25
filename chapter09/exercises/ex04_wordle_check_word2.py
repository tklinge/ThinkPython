"""
Exercise: Wordle, continued.

Continuing the previous exercise, you guessed the words SPADE and
CLERK and learned that E is in the word, but not in either of those
positions, and none of the other letters appear in the word.

Now suppose you guess the word TOTEM and learn that the E is *still*
not in the right place, but the M is.

Write a function called check_word2 that takes a five-letter word and
checks whether it could still be the target word, given all three
guesses. Use the same test loop as the previous exercise (from the
reading), calling check_word2 instead of check_word. How many words
are left?

You can use any of the functions from the previous chapter, like
uses_any (a working version is included below). Your `check_word`
from Exercise 3 must also be in this file for the doctests to run.
"""


# ---- Working helper from the previous chapter (not part of the exercise) ----
def uses_any(word: str, letters: str) -> bool:
    """Checks if a word uses any of a list of letters.

    >>> uses_any('banana', 'aeiou')
    True
    >>> uses_any('apple', 'xyz')
    False
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False


def check_word2(word: str) -> bool:
    """Return True if the five-letter word could be the target word,
    given the SPADE, CLERK, and TOTEM guesses.

    >>> check_word2('begum')
    True
    >>> check_word2('enzym')
    True
    >>> check_word2('benny')
    False
    >>> check_word2('emmet')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
