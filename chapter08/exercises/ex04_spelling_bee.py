"""
Exercise: Spelling Bee.

The New York Times publishes a daily puzzle called "Spelling Bee"
that challenges readers to spell as many words as possible using
only seven letters, where one of the letters is required. The words
must have at least four letters. Letters can be repeated, so
"ratatat" is acceptable when the letters are ACDLORT.

Write a function called check_word that checks whether a given word
is acceptable. It takes the word to check, a string of seven
available letters, and a string containing the single required
letter. You can use the functions you wrote in previous exercises.

According to the "Spelling Bee" rules:

* Four-letter words are worth 1 point each.
* Longer words earn 1 point per letter.
* Each puzzle includes at least one "pangram" which uses every
  letter. These are worth 7 extra points!

Write a function called word_score that takes a word and a string of
available letters and returns its score. You can assume that the
word is acceptable.
"""


def check_word(word: str, available: str, required: str) -> bool:
    """Check whether a word is acceptable.

    >>> check_word('color', 'ACDLORT', 'R')
    True
    >>> check_word('ratatat', 'ACDLORT', 'R')
    True
    >>> check_word('rat', 'ACDLORT', 'R')
    False
    >>> check_word('told', 'ACDLORT', 'R')
    False
    >>> check_word('bee', 'ACDLORT', 'R')
    False
    """
    # YOUR CODE HERE
    pass


def word_score(word: str, available: str) -> int:
    """Compute the score for an acceptable word.

    >>> word_score('card', 'ACDLORT')
    1
    >>> word_score('color', 'ACDLORT')
    5
    >>> word_score('cartload', 'ACDLORT')
    15
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
