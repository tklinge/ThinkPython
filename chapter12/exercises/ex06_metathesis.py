"""
Exercise: "Metathesis" is the transposition of letters in a word.
Two words form a "metathesis pair" if you can transform one into the
other by swapping two letters, like converse and conserve.

Write a function called is_metathesis that takes two words and
returns True if the second can be made from the first by swapping
exactly two letters (words that differ in zero or more than two
places are not metathesis pairs).

Then write a program that finds all of the metathesis pairs in the
word list.

Hint: The words in a metathesis pair must be anagrams of each other —
start from the anagram groups you built in the previous exercise and
check each pair with is_metathesis (or with word_distance == 2).

Credit: This exercise is inspired by an example at http://puzzlers.org.
"""


def is_metathesis(word1: str, word2: str) -> bool:
    """Return True if word2 can be made from word1 by swapping exactly
    two letters.

    >>> is_metathesis('converse', 'conserve')
    True
    >>> is_metathesis('apple', 'papel')
    False
    >>> is_metathesis('abc', 'abc')
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
