"""
Exercise: In this chapter we made a dictionary that maps from each
letter to its index in the alphabet:

    letters = 'abcdefghijklmnopqrstuvwxyz'
    letter_map = dict(zip(letters, range(len(letters))))

We can use letter_map and letters to encode and decode words using a
Caesar cipher. A Caesar cipher is a weak form of encryption that
involves shifting each letter by a fixed number of places in the
alphabet, wrapping around to the beginning if necessary. For example,
'a' shifted by 2 is 'c' and 'z' shifted by 1 is 'a'.

Write a function called shift_word that takes as parameters a string
and an integer, and returns a new string that contains the letters
from the string shifted by the given number of places.

Hints: Use the modulus operator to wrap around from 'z' back to 'a'.
Loop through the letters of the word, shift each one, and append the
result to a list of letters. Then use join to concatenate the letters
into a string.
"""


def shift_word(word: str, n: int) -> str:
    """Shift the letters of `word` by `n` places.

    >>> shift_word('cheer', 7)
    'jolly'
    >>> shift_word('melon', 16)
    'cubed'
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
