"""The Word Vault: hunt rare words in a vault of 113,783.

Chapter 10 worked example. You've cracked open a vault holding the
entire word list (``words.txt``). The example reads the vault into a
*list* once (building a list by ``append``-ing each word in a loop —
the chapter's "making a word list" idea), then uses list and string
skills to hunt the rare gems:

- ``load_words`` reads the file into a list (``append`` in a loop).
- ``words_in_range`` filters by length (``len`` + a conditional).
- ``count_containing`` counts words that hold a letter (``in``).
- ``hidden_gems`` pulls a handful of the rarest words to show off.

Run from the chapter10 folder so the bare filename resolves:

    python3 examples/word_vault.py
"""


def load_words(filename: str) -> list[str]:
    """Read a word list file and return its words as a list.

    The list is built from empty by appending each word in a loop —
    the same pattern the reading uses to "make a word list."
    Blank lines are skipped.
    """
    words: list[str] = []
    for line in open(filename):
        word = line.strip()
        if word != '':
            words.append(word)
    return words


def words_in_range(words: list[str], min_len: int, max_len: int) -> list[str]:
    """Return the words whose length is between min_len and max_len.

    >>> words_in_range(['aa', 'stop', 'skate', 'takes'], 4, 5)
    ['stop', 'skate', 'takes']
    """
    result: list[str] = []
    for word in words:
        if min_len <= len(word) <= max_len:
            result.append(word)
    return result


def count_containing(words: list[str], letter: str) -> int:
    """Return how many of the words contain the given letter.

    >>> count_containing(['stop', 'skate', 'takes'], 'p')
    1
    """
    count = 0
    for word in words:
        if letter in word:
            count += 1
    return count


def hidden_gems(words: list[str], letter: str, limit: int) -> list[str]:
    """Return up to ``limit`` words that contain ``letter``, in file order.

    >>> hidden_gems(['zzz', 'stop', 'skate', 'takes', 'zoo'], 'z', 2)
    ['zzz', 'zoo']
    """
    gems: list[str] = []
    for word in words:
        if letter in word:
            gems.append(word)
            if len(gems) == limit:
                break
    return gems


if __name__ == '__main__':
    words = load_words('words.txt')
    if len(words) == 0:
        print('No words found in words.txt — run this from the chapter10 folder.')
    else:
        print('You cracked open the Word Vault: ' + str(len(words)) + ' words inside!')
        print('Words of 4-8 letters: ' + str(len(words_in_range(words, 4, 8))))
        z_count = count_containing(words, 'z')
        print('Rare gems containing "z": ' + str(z_count))
        print('A few to show off: ' + ', '.join(hidden_gems(words, 'z', 6)))
        print('First word: "' + words[0] + '"   Last word: "' + words[-1] + '"')
