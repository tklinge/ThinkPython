"""
Exercise: Wordle.

"Wordle" is an online word game where the objective is to guess a
five-letter word in six or fewer attempts. After each attempt, you
get information about which of the letters you guessed appear in the
target word, and which ones are in the correct position.

Suppose you have guessed the words SPADE and CLERK, and you've
learned that E is in the word, but not in either of those positions,
and none of the other letters appear in the word.

Write a function called check_word that takes a five-letter word and
checks whether it could be the target word, given these guesses.

You can use any of the functions from the previous chapter, like
uses_any (a working version is included below).
"""


def uses_any(word: str, letters: str) -> bool:
    """Checks if a word uses any of a list of letters.

    >>> uses_any('banana', 'aeiou')
    True
    >>> uses_any('apple', 'xyz')
    False
    """
    # Working helper from the previous chapter — included so you can build on it.
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False


def check_word(word: str) -> bool:
    """Return True if the five-letter word could be the target word,
    given the SPADE and CLERK guesses described in the module docstring.

    >>> check_word('emmet')
    True
    >>> check_word('emote')
    False
    >>> check_word('enemy')
    False
    >>> check_word('bingo')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
