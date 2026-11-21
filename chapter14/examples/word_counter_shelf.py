"""Persistent word counter backed by a shelve database.

Chapter 14 worked example: a program whose state survives between runs.
The shelf maps each word in `words.txt` to how many times it has been
counted. On the first run the counts start at 1; on every later run the
existing counts are incremented — this is the read-modify-write pattern
from the "Storing data structures" section (mutating the value alone
does not update the shelf, so each count is written back with an
assignment).

NOTE: running this program creates (or updates) a database file called
`word_counter` in the current directory. Delete that file to start the
counts over.

Run from the chapter14 folder so the bare filename resolves:

    python3 examples/word_counter_shelf.py
"""

import os
import shelve

STORE_FILENAME = 'word_counter'
WORDS_FILENAME = 'words.txt'


def count_words(db: shelve.Shelf) -> int:
    """Increment the shelf count for every word in WORDS_FILENAME.

    Returns the total number of word occurrences counted this run.
    """
    word_list = open(WORDS_FILENAME).read().split()
    total = 0

    for word in word_list:
        word = word.lower()
        if word in db:
            count = db[word]
            count += 1
            db[word] = count
        else:
            db[word] = 1
        total += 1

    return total


def word_count(item: tuple[str, int]) -> tuple[int, str]:
    """Sort key: (count, word), so the highest counts come first."""
    word, count = item
    return (count, word)


def report(db: shelve.Shelf) -> None:
    """Print the total distinct words and the five most frequent ones."""
    print(f'Words in the store: {len(db.keys())}')

    # Sort the (word, count) pairs by count and show the top five.
    items = sorted(db.items(), key=word_count, reverse=True)
    for word, count in items[:5]:
        print(f'  {word}: {count}')


if __name__ == '__main__':
    try:
        db = shelve.open(STORE_FILENAME, 'c')
        total = count_words(db)
        report(db)
        db.close()
    except FileNotFoundError:
        print(f'Error: {WORDS_FILENAME!r} not found. '
              'Run this from the chapter14 folder.')
    else:
        print(f'(Counts were saved to {STORE_FILENAME!r}; delete it to reset.)')
