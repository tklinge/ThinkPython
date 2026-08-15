"""
Exercise: A word is "interlocking" if we can split it into two words
by taking alternating letters. For example, "schooled" is an
interlocking word because it can be split into "shoe" and "cold".

Write a function called is_interlocking that takes a word and a
collection of valid words (like the reading's word_dict, a dictionary
with words as keys) and returns True if the word can be split into two
valid words by taking alternating letters.

After your doctests pass, use the loop in the reading to find the
interlocking words in the word list.
"""


def is_interlocking(word: str, word_set: dict[str, int]) -> bool:
    """Return True if word can be split into two words from word_set
    by taking alternating letters.

    >>> is_interlocking('schooled', {'shoe': 1, 'cold': 1})
    True
    >>> is_interlocking('hello', {'hlo': 1, 'el': 1})
    True
    >>> is_interlocking('schooled', {'shoe': 1})
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
