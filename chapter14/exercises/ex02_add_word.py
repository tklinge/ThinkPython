"""
Exercise: In the reading's "Storing data structures" section, we used
the shelve module to make a key-value store that maps from a sorted
string of letters to a list of anagrams.

To finish the example, write a function called add_word that takes as
arguments a string and a shelf object. It should sort the letters of
the word to make a key, then check whether the key is already in the
shelf. If not, it should make a list that contains the new word and
add it to the shelf. If so, it should append the new word to the
existing value.

The reading shows the test loop (it builds the shelf from words.txt)
and the expected result of looking up the key 'opst':

    ['opts', 'post', 'pots', 'spot', 'stop', 'tops']
"""


import os
import shelve
import tempfile


def add_word(word: str, db: shelve.Shelf) -> None:
    """Add word to the shelf db under its sorted-letter key.

    >>> tempdir = tempfile.mkdtemp()
    >>> db = shelve.open(os.path.join(tempdir, 'anagram_map'), 'n')
    >>> add_word('pots', db)
    >>> add_word('spot', db)
    >>> add_word('stop', db)
    >>> db['opst']
    ['pots', 'spot', 'stop']
    >>> add_word('hello', db)
    >>> db['ehllo']
    ['hello']
    >>> db.close()
    >>> import shutil
    >>> shutil.rmtree(tempdir)
    """
    # sort the letters of the word to make a key

    # check whether the key is already in the shelf:
    # if not, make a list that contains the new word and add it
    # if so, append the new word to the existing value
    # (remember: mutating the list alone does not update the shelf —
    #  see the reading's "Storing data structures" section)
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)

    # Capstone test from the reading (run from the chapter14 folder):
    # word_list = open('words.txt').read().split()
    # db = shelve.open('anagram_map', 'n')
    # for word in word_list:
    #     add_word(word, db)
    # print(db['opst'])
    # db.close()
