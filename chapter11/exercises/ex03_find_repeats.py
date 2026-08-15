"""
Exercise: Write a function called find_repeats that takes a dictionary
that maps from each key to a counter, like the result from
value_counts. It should loop through the dictionary and return a list
of keys that have counts greater than 1.
"""


def find_repeats(counter: dict) -> list:
    """Makes a list of keys with values greater than 1.

    counter: dictionary that maps from keys to counts

    returns: list of keys, in the order the dictionary stores them

    >>> find_repeats({'b': 1, 'a': 3, 'n': 2})
    ['a', 'n']
    >>> find_repeats({1: 2, 2: 2, 3: 1})
    [1, 2]
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
