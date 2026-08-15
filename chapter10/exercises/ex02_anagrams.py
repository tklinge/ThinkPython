"""
Exercise: Anagrams.

Two words are anagrams if you can rearrange the letters from one to
spell the other. For example, tops is an anagram of stop.

One way to check whether two words are anagrams is to sort the
letters in both words. If the lists of sorted letters are the same,
the words are anagrams.

Write a function called is_anagram that takes two strings and returns
True if they are anagrams.

After your doctests pass, use the word list from the reading to find
all the anagrams of takes.
"""


def is_anagram(word1: str, word2: str) -> bool:
    """Checks whether two words are anagrams.

    >>> is_anagram('tops', 'stop')
    True
    >>> is_anagram('skate', 'takes')
    True
    >>> is_anagram('tops', 'takes')
    False
    >>> is_anagram('skate', 'stop')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
