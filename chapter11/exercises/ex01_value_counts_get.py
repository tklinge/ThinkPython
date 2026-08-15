"""
Exercise: Dictionaries have a method called get that takes a key and
a default value. If the key appears in the dictionary, get returns
the corresponding value; otherwise it returns the default value.

Use get to write a more concise version of value_counts (from the
reading). You should be able to eliminate the if statement.
"""


def value_counts_get(string: str) -> dict[str, int]:
    """Return a dictionary mapping each character in string to its count.

    Keys appear in the order the characters are first seen, just like
    the reading's value_counts.

    >>> value_counts_get('brontosaurus')
    {'b': 1, 'r': 2, 'o': 2, 'n': 1, 't': 1, 's': 2, 'a': 1, 'u': 2}
    >>> value_counts_get('a')
    {'a': 1}
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
