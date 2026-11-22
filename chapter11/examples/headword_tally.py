"""Headword tally: counting the slips on the lexicographer's desk.

Chapter 11 worked example. You are compiling the next edition of a
dictionary, and your desk holds the raw pile: 113,783 candidate headwords
in ``words.txt``. Before you can lay out the pages you need the dull
editorial facts -- which letters are going to be busy, which letters will
be nearly empty, how long the entries run -- and every one of them is a
**counter**: a dictionary that maps each key to a count.

The chapter's patterns, in the order they appear:

- ``count_first_letters`` / ``count_lengths`` -- build a histogram with
  ``counter[key] = counter.get(key, 0) + 1``.
- ``key_with_max_count`` -- loop over the keys to find the biggest count.
- ``report`` -- iterate the keys of a dictionary in sorted order.
- ``letters_by_count`` -- the same counters, read the other way round.

Run from the chapter11 folder so the bare filename resolves:

    python3 examples/headword_tally.py
"""


def load_words(filename: str) -> list[str]:
    """Read a word list file and return its words as a list.

    Blank lines are skipped. Not pure -- it reads a file -- so it has no
    doctests; the reading builds the same list at the start of Chapter 10.
    """
    words: list[str] = []
    for line in open(filename):
        word = line.strip()
        if word != '':
            words.append(word)
    return words


def count_first_letters(words: list[str]) -> dict[str, int]:
    """Count how many headwords start with each letter (a histogram).

    The accumulation line is the chapter's pattern: if the key is not
    there yet, ``get`` supplies 0 and the count starts at 1.

    >>> count_first_letters(['abandon', 'abbey', 'zoo'])
    {'a': 2, 'z': 1}
    >>> count_first_letters([])
    {}
    """
    counter: dict[str, int] = {}
    for word in words:
        first = word[0]
        counter[first] = counter.get(first, 0) + 1
    return counter


def count_lengths(words: list[str]) -> dict[int, int]:
    """Count how many headwords have each length (a histogram of lengths).

    Keys do not have to be strings -- here they are integers.

    >>> count_lengths(['a', 'an', 'the', 'ox'])
    {1: 1, 2: 2, 3: 1}
    """
    counter: dict[int, int] = {}
    for word in words:
        counter[len(word)] = counter.get(len(word), 0) + 1
    return counter


def key_with_max_count(counter: dict) -> str | int:
    """Return the key whose count is the largest in the dictionary.

    The starting key comes from ``sorted(counter)[0]`` so the loop has
    something to compare against; the first key wins ties.

    >>> key_with_max_count({'e': 3, 'a': 9, 't': 5})
    'a'
    >>> key_with_max_count({1: 4, 2: 11, 3: 7})
    2
    """
    best_key = sorted(counter)[0]
    for key in counter:
        if counter[key] > counter[best_key]:
            best_key = key
    return best_key


def letters_by_count(counter: dict[str, int], threshold: int) -> list[str]:
    """Return the letters whose count is below threshold, in letter order.

    This is the ``in``-free way to ask the question the desk cares about:
    which drawers are nearly empty? A dictionary loop already visits every
    key exactly once, so no ``in`` test is needed here.

    >>> letters_by_count({'a': 9, 'q': 2, 'z': 4}, 5)
    ['q', 'z']
    """
    rare: list[str] = []
    for letter in counter:
        if counter[letter] < threshold:
            rare.append(letter)
    return sorted(rare)


def report(counter: dict[str, int], label: str) -> None:
    """Print a table of counts for every key, in sorted key order.

    Iterating ``sorted(counter)`` walks the keys; ``counter[key]`` looks up
    the value each one maps to.
    """
    print('--- ' + label + ' ---')
    for key in sorted(counter):
        print('  ' + str(key) + ': ' + str(counter[key]))


if __name__ == '__main__':
    words = load_words('words.txt')
    if len(words) == 0:
        print('No words found in words.txt — run this from the chapter11 folder.')
    else:
        print("Lexicographer's desk: " + str(len(words)) + ' candidate headwords')
        first_letters = count_first_letters(words)
        report(first_letters, 'Headwords per first letter')
        top_letter = key_with_max_count(first_letters)
        print('Busiest drawer: "' + top_letter + '" '
              '(' + str(first_letters[top_letter]) + ' headwords)')

        lengths = count_lengths(words)
        print('Most common entry length: ' + str(key_with_max_count(lengths))
              + ' letters')
        print('Longest headword in the pile: ' + str(max(lengths)) + ' letters')

        thin = letters_by_count(first_letters, 1000)
        if len(thin) == 0:
            print('No letter has fewer than 1,000 headwords.')
        else:
            print('Thin drawers (fewer than 1,000 headwords):')
            for letter in thin:
                print('  "' + letter + '": ' + str(first_letters[letter]))
