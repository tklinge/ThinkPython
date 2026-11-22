"""The clue wall: rank the letters for the month's cipher puzzle.

Chapter 12 worked example. The Anagram Club's January puzzle is a
substitution cipher, so the clue wall carries the oldest hint in the book:
which letters are most common in English? The club builds that hint from
``words.txt`` -- a Chapter 11 histogram, then the Chapter 12 move that
makes a ranking possible: turn each ``letter -> count`` pair into a
``(count, letter)`` tuple, because **tuples compare element by element**, so
sorting them sorts by count.

The tuple patterns, in order:

- ``letter_counts`` -- the Chapter 11 counter, nested loop over letters.
- ``rank_letters`` -- build ``(count, letter)`` tuples and sort them; this
  is where tuple comparison does the work.
- ``second_element`` -- a sort key function, for when you want the *second*
  element of each tuple to decide the order.
- ``invert_dict`` -- swap a dictionary around, collecting keys into lists.
- ``print_top`` / ``main`` -- unpacking ``(count, letter)`` as it prints.

Run from the chapter12 folder so the bare filename resolves:

    python3 examples/cipher_wall.py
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
    """Count how often each letter appears across all the words.

    >>> letter_counts(['ab', 'bee', 'zebra'])
    {'a': 2, 'b': 3, 'e': 3, 'z': 1, 'r': 1}
    """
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

    A tuple comparison looks at the first elements and only consults the
    second when the first are equal -- so this orders by count, and breaks
    ties with the letter, in *reverse* alphabetical order, because
    `reverse=True` flips the whole comparison.

    >>> rank_letters({'b': 1, 'a': 3, 'n': 2})
    [(3, 'a'), (2, 'n'), (1, 'b')]
    >>> rank_letters({'a': 2, 'n': 2})
    [(2, 'n'), (2, 'a')]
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
        print('Clue wall for the January cipher ('
              + str(len(words)) + ' words behind it)\n')
        counter = letter_counts(words)
        print_top(counter, 10)

        print('\n--- Rarest letter on the wall ---')
        least = min(counter.items(), key=second_element)
        print('  ' + least[0] + ': ' + str(least[1]) + ' occurrences')

        print('\n--- The wall read the other way: count -> letters ---')
        inverted = invert_dict(counter)
        solo = 0
        for count in inverted:
            if len(inverted[count]) == 1:
                solo += 1
        print('  ' + str(len(inverted)) + ' different counts among '
              + str(len(counter)) + ' letters; ' + str(solo)
              + ' of them are held by a single letter')
        for count in sorted(inverted)[-3:]:
            print('  ' + str(count) + ': ' + str(inverted[count]))

        print('\n--- Spread across the alphabet ---')
        print('  from ' + str(min(counter.values())) + ' to '
              + str(max(counter.values())) + ' occurrences; '
              + str(sum(counter.values())) + ' letters counted in all')
