"""
Exercise: We'll write a program that takes a list of words and prints
all the sets of words that are anagrams. Here is an example of what
the output might look like:

    ['deltas', 'desalt', 'lasted', 'salted', 'slated', 'staled']
    ['retainers', 'ternaries']
    ['generating', 'greatening']
    ['resmelts', 'smelters', 'termless']

Write a function called build_anagram_dict that takes a list of words
(and reads words.txt if no list is given) and returns a dictionary
that maps from each sorted-letter string to the list of words that are
anagrams of it.

Hint: For each word, sort the letters and join them back into a string.
That sorted string is the key.

The reading provides the sort_word and value_length helpers and the
loops that use your dictionary to print anagram groups.
"""


def build_anagram_dict(word_list: list[str] | None = None) -> dict[str, list[str]]:
    """Return a dictionary mapping each sorted-letter string to the
    list of words (from word_list) whose sorted letters match it.

    If word_list is None, read the words from words.txt.

    >>> build_anagram_dict(['stop', 'pots', 'tops', 'post'])
    {'opst': ['stop', 'pots', 'tops', 'post']}
    >>> build_anagram_dict(['abc'])
    {'abc': ['abc']}
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
