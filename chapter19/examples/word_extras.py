"""Word-list statistics with Chapter 19's Python extras.

Chapter 19 worked example: set operations, `collections.Counter`,
`defaultdict`, list comprehensions, conditional expressions, and
`any`/`all` applied to the chapter-local `words.txt` word list. The
functions are re-homed from the chapter's reading, minus the exercise
solutions, and are deliberately small and testable.

Run from the chapter19 folder so the bare filename resolves:

    python3 examples/word_extras.py

This module has a unit-test suite in `test_word_extras.py`, using the
`unittest` pattern from the chapter's Debugging section. Run it from the
chapter19 folder:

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
    """Return a Counter of the vowels in a word (case-insensitive)."""
    return Counter(letter for letter in word.lower() if letter in VOWELS)


def is_palindrome(word: str) -> bool:
    """Check whether a word reads the same forwards and backwards."""
    return list(reversed(word)) == list(word)


def palindromes(words: list[str]) -> list[str]:
    """Return the palindromic words, in the input order."""
    return [word for word in words if is_palindrome(word)]


def uses_only(word: str, available: str) -> bool:
    """Check whether word uses only letters from available (set subset)."""
    return set(word) <= set(available)


def uses_all(word: str, required: str) -> bool:
    """Check whether word contains every required letter (using all())."""
    return all(letter in word for letter in required)


def uses_none(word: str, forbidden: str) -> bool:
    """Check whether word avoids every forbidden letter (using any())."""
    return not any(letter in forbidden for letter in word)


def words_with_all_vowels(words: list[str]) -> list[str]:
    """Return the words that contain every vowel, in the input order."""
    return [word for word in words if uses_all(word, VOWELS)]


def anagram_groups(words: list[str]) -> dict[str, list[str]]:
    """Group anagrams with defaultdict: sorted-letter key -> list of words."""
    groups = defaultdict(list)
    for word in words:
        groups[''.join(sorted(word))].append(word)
    return dict(groups)


def main() -> None:
    """Print a summary report over the chapter-local words.txt."""
    try:
        words = load_words('words.txt')
    except FileNotFoundError:
        raise SystemExit('words.txt not found — run this from the chapter19 folder.')

    pals = palindromes(words)
    print(f'{len(words)} words loaded')
    print(f'{len(pals)} palindromes, e.g. {pals[:5]}')

    all_vowels = words_with_all_vowels(words)
    print(f'{len(all_vowels)} words use all five vowels, e.g. {all_vowels[:5]}')

    lattes = [word for word in words if uses_only(word, 'setal')]
    print(f'{len(lattes)} words use only the letters in "setal", e.g. {lattes[:5]}')

    anagram_lists = [g for g in anagram_groups(words).values() if len(g) > 1]
    anagram_lists.sort(key=len, reverse=True)
    print(f'{len(anagram_lists)} anagram groups; largest: {anagram_lists[0]}')

    print(f'vowel_count("banana") = {dict(vowel_count("banana"))}')


if __name__ == '__main__':
    main()
