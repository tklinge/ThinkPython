"""
Exercise: What is the longest word you can think of where each letter
appears only once? Let's see if we can find one longer than
unpredictably.

Write a function named has_duplicates that takes a sequence — like a
list or string — as a parameter and returns True if there is any
element that appears in the sequence more than once.

After your doctests pass, use the loop in the reading to find the
longest words with no repeated letters.
"""


def has_duplicates(t: list) -> bool:
    """Check whether any element in a sequence appears more than once.

    >>> has_duplicates('banana')
    True
    >>> has_duplicates('ambidextrously')
    False
    >>> has_duplicates([1, 2, 2])
    True
    >>> has_duplicates([1, 2, 3])
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
