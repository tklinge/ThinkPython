"""Letter drawers: an index of the dictionary, one drawer per letter.

Chapter 11 worked example. The next job on the lexicographer's desk is
physical: the slips have to go into drawers, one per first letter, so an
editor can pull 'q' and see everything that starts with it. That makes a
dictionary whose **values are lists** -- the chapter's accumulation
pattern with a list instead of a count.

The patterns this file is built on:

- ``build_index`` -- ``index[key] = index.get(key, []) + [word]``, the
  accumulate-into-a-list-of-values pattern.
- ``words_in_drawer`` -- ``index.get(letter, [])`` so a letter with no
  drawer returns an empty list instead of raising ``KeyError``.
- ``has_drawer`` -- the ``in`` operator, which tests *keys*, never values.
- ``rare_drawers`` -- looping over a dictionary and sorting the survivors.

Run from the chapter11 folder so the bare filename resolves:

    python3 examples/letter_index.py
"""


def load_words(filename: str) -> list[str]:
    """Read a word list file and return its words as a list.

    Blank lines are skipped.
    """
    words: list[str] = []
    for line in open(filename):
        word = line.strip()
        if word != '':
            words.append(word)
    return words


def build_index(words: list[str]) -> dict[str, list[str]]:
    """Build a dictionary mapping each first letter to its list of words.

    If the letter has no drawer yet, ``get`` hands back an empty list; the
    new word is added to a *copy* of that list, which is then stored back
    under the key. The list of words keeps them in the order they appear
    in the file.

    >>> index = build_index(['abandon', 'abbey', 'zoo'])
    >>> index['a']
    ['abandon', 'abbey']
    >>> index['z']
    ['zoo']
    """
    index: dict[str, list[str]] = {}
    for word in words:
        first = word[0]
        index[first] = index.get(first, []) + [word]
    return index


def words_in_drawer(index: dict[str, list[str]], letter: str) -> list[str]:
    """Return the indexed words starting with letter.

    A letter with no drawer yields the empty list rather than a
    ``KeyError``, because ``get`` supplies the default.

    >>> index = {'a': ['abandon']}
    >>> words_in_drawer(index, 'a')
    ['abandon']
    >>> words_in_drawer(index, 'q')
    []
    """
    return index.get(letter, [])


def has_drawer(index: dict[str, list[str]], letter: str) -> bool:
    """Return True if the index has a drawer for letter.

    ``in`` on a dictionary tests keys. Testing values instead means
    looping over the lists yourself -- see ``find_headword``.

    >>> index = {'a': ['abandon'], 'q': []}
    >>> has_drawer(index, 'q'), has_drawer(index, 'z')
    (True, False)
    """
    return letter in index


def find_headword(index: dict[str, list[str]], word: str) -> bool:
    """Return True if word is in the drawer its first letter names.

    A membership test on *values*: only one drawer can hold the word, so
    look in that drawer alone instead of searching the whole index.

    >>> index = {'a': ['abandon', 'abbey'], 'z': ['zoo']}
    >>> find_headword(index, 'abbey'), find_headword(index, 'abbot')
    (True, False)
    """
    drawer = index.get(word[0:1], [])
    return word in drawer


def rare_drawers(index: dict[str, list[str]], threshold: int) -> list[str]:
    """Return the letters with fewer than threshold words, in letter order.

    >>> index = {'s': ['a', 'b', 'c'], 'q': ['a'], 'z': ['a', 'b']}
    >>> rare_drawers(index, 2)
    ['q']
    """
    rare: list[str] = []
    for letter in index:
        if len(index[letter]) < threshold:
            rare.append(letter)
    return sorted(rare)


if __name__ == '__main__':
    words = load_words('words.txt')
    if len(words) == 0:
        print('No words found in words.txt — run this from the chapter11 folder.')
    else:
        print("Lexicographer's drawers")
        print('Slips to file: ' + str(len(words)))
        index = build_index(words)
        print('Drawers in use: ' + str(len(index)) + ' of 26 letters')

        s_words = words_in_drawer(index, 's')
        print('The "s" drawer holds ' + str(len(s_words)) + ' slips '
              '(first: "' + s_words[0] + '", last: "' + s_words[-1] + '")')

        print('Drawer for "1" (a letter the index never has): '
              + str(words_in_drawer(index, '1')))
        print('"q" has a drawer: ' + str(has_drawer(index, 'q'))
              + '   "1" has a drawer: ' + str(has_drawer(index, '1')))

        probe = 'abandon'
        print('Is "' + probe + '" filed where it should be? '
              + str(find_headword(index, probe)))

        rare = rare_drawers(index, 1000)
        if len(rare) == 0:
            print('No drawer holds fewer than 1,000 slips.')
        else:
            print('Thinnest drawers:')
            for letter in rare:
                print('  "' + letter + '": ' + str(len(index[letter])))
