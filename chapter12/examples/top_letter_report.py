"""Ranked report: the most common letters in the words.txt word list.

Chapter 12 worked example: building a histogram (Chapter 11's
counters) over the chapter-local `words.txt`, then turning the
`letter -> count` items into `(count, letter)` key tuples and sorting
them, so the most frequent letters rank first — Chapter 12 tuple
comparison combined with Chapter 11 dictionaries. Also uses
`second_element` as a sort key and `invert_dict` to group letters by
count.

Run from the chapter12 folder so the bare filename resolves:

    python3 examples/top_letter_report.py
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


def letter_counts(words: list[str]) -> dict[str, int]:
    """Count how often each letter appears across all the words."""
    counter: dict[str, int] = {}
    for word in words:
        for letter in word:
            if letter.isalpha():
                counter[letter.lower()] = counter.get(letter.lower(), 0) + 1
    return counter


def second_element(t: tuple) -> int:
    """Return the second element of a tuple (a count).

    Used as a sort key for the `(letter, count)` items returned by
    `dict.items()`.

    >>> second_element(('a', 3))
    3
    >>> second_element(('x', 10))
    10
    """
    return t[1]


def rank_letters(counter: dict[str, int]) -> list[tuple[int, str]]:
    """Return (count, letter) tuples sorted most frequent first.

    Ties are broken alphabetically by the letter.

    >>> rank_letters({'b': 1, 'a': 3, 'n': 2})
    [(3, 'a'), (2, 'n'), (1, 'b')]
    """
    items = [(count, letter) for letter, count in counter.items()]
    return sorted(items, reverse=True)


def invert_dict(d: dict) -> dict:
    """Invert a dictionary, mapping values to lists of keys.

    >>> invert_dict({'p': 1, 'a': 1, 'r': 2})
    {1: ['p', 'a'], 2: ['r']}
    """
    new: dict = {}
    for key, value in d.items():
        if value not in new:
            new[value] = [key]
        else:
            new[value].append(key)
    return new


def print_top(counter: dict[str, int], n: int = 10) -> None:
    """Print the `n` most frequent letters as (count, letter) tuples."""
    print('Top ' + str(n) + ' letters in the word list:')
    for count, letter in rank_letters(counter)[:n]:
        print('  ' + letter + ': ' + str(count))


if __name__ == '__main__':
    words = load_words('words.txt')
    if len(words) == 0:
        print('No words found in words.txt — run this from the chapter12 folder.')
    else:
        print('Word list: ' + str(len(words)) + ' words\n')
        counter = letter_counts(words)
        print_top(counter, 10)

        print('\n--- Least common letter ---')
        least = min(counter.items(), key=second_element)
        print('  ' + least[0] + ': ' + str(least[1]) + ' occurrences')

        print('\n--- Counts of the letters, inverted ---')
        inverted = invert_dict(counter)
        for count in sorted(inverted):
            print('  ' + str(count) + ': ' + str(inverted[count]))

        print('\n--- Occurrences per letter ---')
        print('  range: ' + str(min(counter.values())) + ' to '
              + str(max(counter.values()))
              + '; total: ' + str(sum(counter.values())))
