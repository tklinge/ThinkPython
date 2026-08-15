"""
Exercise: Total length.

Write a function called total_length that takes a list of strings and
returns the total length of the strings.

For the word list built in the reading's "Making a word list" section
(113,783 words from words.txt), the total length should be 902,728.
Build word_list in the chapter10 folder and check your function
against that number.
"""


def total_length(str_list: list[str]) -> int:
    """Return the total length of the strings in a list.

    >>> total_length(['a', 'bb', 'ccc'])
    6
    >>> total_length([])
    0
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
