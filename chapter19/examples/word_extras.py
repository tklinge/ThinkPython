"""Word checks for the word locks -- Chapter 19's extras, in one module.

Chapter 19 worked example. The escape-room designer's bench has a shelf of
word-lock puzzles whose answers have to be *checked* against a word list
before the room opens: is it a palindrome, does it use only the letters on
the tiles, does it contain every vowel? Every one of those checks is a
different chapter-19 tool, and that is the point of the module -- each
function is small enough to see the tool inside it:

- ``vowel_count`` -- ``collections.Counter`` over a generator.
- ``uses_only`` -- sets, and ``<=`` as "is a subset of".
- ``uses_all`` -- ``all()`` over a generator.
- ``uses_none`` -- ``any()``, negated (the reading's version; note it is
  *not* the set-based answer to Exercise 1).
- ``palindromes`` / ``words_with_all_vowels`` -- list comprehensions.
- ``anagram_groups`` -- ``defaultdict(list)``, so no key-exists branch.

The functions are deliberately small and pure so they can be tested, and
they are: there is a `unittest` suite next door. Keep the signatures if you
edit this module -- ``test_word_extras.py`` imports every one of them.

Run from the chapter19 folder so the bare filename resolves:

    python3 examples/word_extras.py

Run the tests from the chapter19 folder:

    python3 -m unittest discover -s examples -v
"""

from collections import Counter, defaultdict

VOWELS: frozenset[str] = frozenset('aeiou')


def load_words(filename: str) -> list[str]:
    """Read a word list file (one word per line), skipping blank lines.

    Raises FileNotFoundError if the file does not exist.
    """
    return [line.strip() for line in open(filename) if line.strip() != '']


def vowel_count(word: str) -> Counter[str]:
    """Return a Counter of the vowels in a word (case-insensitive).

    >>> vowel_count('banana')['a']
    3
    >>> vowel_count('rhythm')['e']
    0
    """
    return Counter(letter for letter in word.lower() if letter in VOWELS)


def is_palindrome(word: str) -> bool:
    """Check whether a word reads the same forwards and backwards.

    >>> is_palindrome('racecar')
    True
    >>> is_palindrome('key')
    False
    >>> is_palindrome('')
    True
    """
    return list(reversed(word)) == list(word)


def palindromes(words: list[str]) -> list[str]:
    """Return the palindromic words, in the input order.

    >>> palindromes(['key', 'level', 'eye', 'door'])
    ['level', 'eye']
    """
    return [word for word in words if is_palindrome(word)]


def uses_only(word: str, available: str) -> bool:
    """Check whether word uses only letters from available (set subset).

    >>> uses_only('lattes', 'setal')
    True
    >>> uses_only('steak', 'taste')
    False
    """
    return set(word) <= set(available)


def uses_all(word: str, required: str) -> bool:
    """Check whether word contains every required letter (using all()).

    >>> uses_all('banana', 'ban')
    True
    >>> uses_all('apple', 'api')
    False
    """
    return all(letter in word for letter in required)


def uses_none(word: str, forbidden: str) -> bool:
    """Check whether word avoids every forbidden letter (using any()).

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    """
    return not any(letter in forbidden for letter in word)


def words_with_all_vowels(words: list[str]) -> list[str]:
    """Return the words that contain every vowel, in the input order.

    >>> words_with_all_vowels(['sequoia', 'key'])
    ['sequoia']
    """
    return [word for word in words if uses_all(word, VOWELS)]


def anagram_groups(words: list[str]) -> dict[str, list[str]]:
    """Group anagrams with defaultdict: sorted-letter key -> list of words.

    The keys are not known in advance, which is exactly when `defaultdict`
    pays for itself: no "if key not in dict" branch.

    >>> groups = anagram_groups(['table', 'bleat', 'tab'])
    >>> sorted(groups['abelt'])
    ['bleat', 'table']
    >>> list(groups['abt'])
    ['tab']
    """
    groups = defaultdict(list)
    for word in words:
        groups[''.join(sorted(word))].append(word)
    return dict(groups)


def main() -> None:
    """Print a stocktake of the word-lock shelf over the chapter's words.txt."""
    try:
        words = load_words('words.txt')
    except FileNotFoundError:
        raise SystemExit('words.txt not found — run this from the chapter19 folder.')

    pals = palindromes(words)
    print(f'{len(words)} candidate answers on the shelf')
    print(f'{len(pals)} read the same backwards, e.g. {pals[:5]}')

    all_vowels = words_with_all_vowels(words)
    print(f'{len(all_vowels)} use all five vowels, e.g. {all_vowels[:5]}')

    lattes = [word for word in words if uses_only(word, 'setal')]
    print(f'{len(lattes)} fit the five tiles "setal", e.g. {lattes[:5]}')

    anagram_lists = [g for g in anagram_groups(words).values() if len(g) > 1]
    anagram_lists.sort(key=len, reverse=True)
    print(f'{len(anagram_lists)} answer sets that are anagrams of each other;'
          f' biggest pile: {anagram_lists[0]}')

    print(f'vowel_count("banana") = {dict(vowel_count("banana"))}')


if __name__ == '__main__':
    main()
