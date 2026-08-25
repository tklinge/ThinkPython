"""
Exercise: Reducible words (bonus).

This is a bonus exercise that is more challenging than the other
exercises in this chapter — consider asking your coding assistant for
help, or come back to it after you've read a few more chapters.

From the Car Talk Puzzlers:

    What is the longest English word, that remains a valid English
    word, as you remove its letters one at a time? Letters can be
    removed from either end, or the middle, but you can't rearrange
    any of the letters. Every time you drop a letter, you wind up
    with another English word. If you do that, you're eventually
    going to wind up with one letter and that too is going to be an
    English word. I want to know what's the longest word and how many
    letters does it have?

    Example: Sprite. You start off with sprite, you take a letter
    off, one from the interior of the word, take the r away, and we're
    left with the word spite, then we take the e off the end, we're
    left with spit, we take the s off, we're left with pit, it, and I.

Write a program to find all words that can be reduced in this way,
and then find the longest one.

Suggestions (from the reading):

1. Write get_children, which takes a word and computes a list of all
   the words that can be formed by removing one letter — the
   "children" of the word.

2. Recursively, a word is reducible if any of its children are
   reducible. As a base case, you can consider the empty string (and
   one-letter words) reducible.

3. The word list doesn't contain single letter words, so if you use
   words.txt you might have to add "I" and "a" to the set of valid
   words.

4. To improve the performance of your program, you might want to
   memoize the words that are known to be reducible.
"""


def get_children(word: str) -> list[str]:
    """Return a list of the words formed by removing one letter from
    word (one child per position, in position order).

    >>> get_children('cat')
    ['at', 'ct', 'ca']
    >>> sorted(get_children('sprite'))
    ['prite', 'spite', 'sprie', 'sprit', 'sprte', 'srite']
    """
    # YOUR CODE HERE
    pass


def is_reducible(word: str, word_set: set[str]) -> bool:
    """Return True if word can be reduced to one letter or the empty
    string by repeatedly removing one letter, where every intermediate
    result is in word_set.

    >>> word_set = {'spite', 'spit', 'pit', 'it', 't', 'i', ''}
    >>> is_reducible('sprite', word_set)
    True
    >>> is_reducible('zzzzz', word_set)
    False
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
