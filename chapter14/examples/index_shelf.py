"""Index shelf: a word index that outlives the program.

Chapter 14 worked example. The society transcribes a box of papers every
month, and the word index it builds has to survive the month: a program
that forgets everything when it exits is no use for that. A `shelve`
database is a dictionary that stays on disk, so this program opens the
same shelf over and over, and each run adds to what the last one left.

Two things about shelves bite people, and both are in here:

- **read-modify-write.** `db[word] += 1` does not work on a value the
  shelf handed you: you read the value, change it, and must write it back
  with an assignment. Mutating it in place leaves the shelf untouched.
- **keys are strings** in the common backend, so a count is stored under a
  word, not under an arbitrary object.

Run from the chapter14 folder so the bare filename resolves:

    python3 examples/index_shelf.py

NOTE: running this program creates (or updates) a database file called
`word_counter` in the current directory. It is listed in `.gitignore`, so
it never lands in a commit; delete it to start the counts over.
"""

import shelve

STORE_FILENAME = 'word_counter'
WORDS_FILENAME = 'words.txt'


def count_words(db: shelve.Shelf) -> int:
    """Increment the shelf count for every word in WORDS_FILENAME.

    Returns the total number of word occurrences counted this run.

    Note the three-line form of the update: read, change, write back.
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
    """Sort key: (count, word), so the highest counts come first.

    >>> word_count(('fog', 3))
    (3, 'fog')
    """
    word, count = item
    return (count, word)


def top_words(items: list[tuple[str, int]], n: int) -> list[tuple[str, int]]:
    """Return the `n` most frequent (word, count) pairs, highest first.

    Pure, so the ranking can be checked without a shelf at all.

    >>> top_words([('fog', 3), ('axe', 9), ('door', 5)], 2)
    [('axe', 9), ('door', 5)]
    """
    return sorted(items, key=word_count, reverse=True)[:n]


def report(db: shelve.Shelf) -> None:
    """Print the total distinct words and the five most frequent ones."""
    print(f'Words in the store: {len(db.keys())}')

    for word, count in top_words(list(db.items()), 5):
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
        print(f'({total:,} words added to the shelf named {STORE_FILENAME!r}; '
              'delete that file to reset.)')
        print('Run it again: the same words now start one higher.')
