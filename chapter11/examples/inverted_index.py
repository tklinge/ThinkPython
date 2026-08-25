"""Inverted index: map each first letter to the list of words with it.

Chapter 11 worked example: a dictionary whose values are lists — the
accumulation pattern `d[key] = d.get(key, []) + [value]` — plus
KeyError-safe lookups with `.get(key, [])` and membership tests with
`in`.

Run from the chapter11 folder so the bare filename resolves:

    python3 examples/inverted_index.py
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
    """Build a dictionary mapping each first letter to its words.

    The list of words keeps them in the order they appear in the file.
    """
    index: dict[str, list[str]] = {}
    for word in words:
        first = word[0]
        index[first] = index.get(first, []) + [word]
    return index


def words_starting_with(index: dict[str, list[str]], letter: str) -> list[str]:
    """Return the indexed words starting with letter (safe for missing keys)."""
    return index.get(letter, [])


def letters_with_rare_words(index: dict[str, list[str]], threshold: int) -> list[str]:
    """Return the letters with fewer than threshold words, in letter order."""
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
        print('Word list: ' + str(len(words)) + ' words')
        index = build_index(words)
        print('Index has ' + str(len(index)) + ' letters')
        s_words = words_starting_with(index, 's')
        print('Words starting with "s": ' + str(len(s_words)) + ' '
              '(first: "' + s_words[0] + '", last: "' + s_words[-1] + '")')
        missing = words_starting_with(index, '1')
        print('Lookup for "1" (a key the index never has): ' + str(missing))
        rare = letters_with_rare_words(index, 10000)
        print('Letters with fewer than 10,000 words:')
        for letter in rare:
            print('  "' + letter + '": ' + str(len(index[letter])) + ' words')
