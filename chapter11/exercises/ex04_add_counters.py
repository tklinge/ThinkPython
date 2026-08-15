"""
Exercise: Suppose you run value_counts with two different words and
save the results in two dictionaries, like the reading's
counter1 = value_counts('brontosaurus') and
counter2 = value_counts('apatosaurus').

Write a function called add_counters that takes two dictionaries like
this and returns a new dictionary that contains all of the letters
and the total number of times they appear in either word.

There are many ways to solve this problem. Once you have a working
solution, consider asking your coding assistant for different
solutions.
"""


def add_counters(counter1: dict, counter2: dict) -> dict:
    """Return a dictionary with the letter counts from both counters added.

    >>> add_counters({'a': 1, 'b': 2}, {'b': 3, 'c': 1})
    {'a': 1, 'b': 5, 'c': 1}
    >>> add_counters({'a': 1}, {'a': 2})
    {'a': 3}
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
