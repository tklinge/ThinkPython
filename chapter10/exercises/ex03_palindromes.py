"""
Exercise: Palindromes.

A palindrome is a word that is spelled the same backward and forward,
like "noon" and "rotator".

The reading showed how to reverse a word:

    ''.join(reversed(word))

Write a function called is_palindrome that takes a string argument and
returns True if it is a palindrome and False otherwise.

After your doctests pass, use the loop in the reading to find all of
the palindromes in the word list with at least 7 letters.
"""


def is_palindrome(word: str) -> bool:
    """Check if a word is a palindrome.

    >>> is_palindrome('bob')
    True
    >>> is_palindrome('alice')
    False
    >>> is_palindrome('a')
    True
    >>> is_palindrome('')
    True
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
