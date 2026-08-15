"""
Exercise: Write a function called word_distance that takes two words
with the same length and returns the number of places where the two
words differ.

Hint: Use zip to loop through the corresponding letters of the words.
"""


def word_distance(word1: str, word2: str) -> int:
    """Computes the number of places where two words differ.

    >>> word_distance("hello", "hxllo")
    1
    >>> word_distance("ample", "apply")
    2
    >>> word_distance("kitten", "mutton")
    3
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
