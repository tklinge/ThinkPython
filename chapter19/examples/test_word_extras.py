"""Unit tests for word_extras.py — the chapter's `unittest` pattern.

Classic `test_*.py` layout, as taught in the chapter's Debugging section:
`unittest.TestCase` subclasses with methods named `test_*`, found and
run automatically by `unittest`'s test discovery. Run from the
chapter19 folder:

    python3 -m unittest discover -s examples -v
"""

import unittest
from collections import Counter

from word_extras import (anagram_groups, is_palindrome, load_words,
                         palindromes, uses_all, uses_none, uses_only,
                         vowel_count, words_with_all_vowels)


class TestIsPalindrome(unittest.TestCase):
    """Tests for is_palindrome."""

    def test_palindrome(self) -> None:
        self.assertTrue(is_palindrome('racecar'))

    def test_not_palindrome(self) -> None:
        self.assertFalse(is_palindrome('hello'))

    def test_empty_string_is_palindrome(self) -> None:
        self.assertTrue(is_palindrome(''))


class TestVowelCount(unittest.TestCase):
    """Tests for vowel_count."""

    def test_counts_vowels(self) -> None:
        self.assertEqual(vowel_count('banana')['a'], 3)

    def test_missing_vowel_counts_as_zero(self) -> None:
        self.assertEqual(vowel_count('rhythm')['e'], 0)

    def test_case_insensitive(self) -> None:
        self.assertEqual(vowel_count('AaEe'), Counter('aaee'))


class TestLetterPredicates(unittest.TestCase):
    """Tests for the uses_only / uses_all / uses_none predicates."""

    def test_uses_only_true(self) -> None:
        self.assertTrue(uses_only('lattes', 'setal'))

    def test_uses_only_false(self) -> None:
        self.assertFalse(uses_only('steak', 'taste'))

    def test_uses_all_true(self) -> None:
        self.assertTrue(uses_all('banana', 'ban'))

    def test_uses_all_false(self) -> None:
        self.assertFalse(uses_all('apple', 'api'))

    def test_uses_none_true(self) -> None:
        self.assertTrue(uses_none('banana', 'xyz'))

    def test_uses_none_false(self) -> None:
        self.assertFalse(uses_none('apple', 'efg'))


class TestWordFilters(unittest.TestCase):
    """Tests for the list-filtering functions."""

    def test_palindromes_filters(self) -> None:
        self.assertEqual(palindromes(['hello', 'level', 'eye', 'world']),
                         ['level', 'eye'])

    def test_words_with_all_vowels(self) -> None:
        self.assertEqual(words_with_all_vowels(['sequoia']), ['sequoia'])

    def test_words_with_all_vowels_none_match(self) -> None:
        self.assertEqual(words_with_all_vowels(['hello']), [])


class TestAnagramGroups(unittest.TestCase):
    """Tests for anagram_groups."""

    def test_groups_anagrams(self) -> None:
        groups = anagram_groups(['table', 'bleat', 'tab'])
        self.assertEqual(sorted(groups['abelt']), ['bleat', 'table'])
        self.assertIn('tab', groups['abt'])

    def test_empty_input_gives_empty_dict(self) -> None:
        self.assertEqual(anagram_groups([]), {})


class TestLoadWords(unittest.TestCase):
    """Error-path tests for load_words."""

    def test_missing_file_raises(self) -> None:
        with self.assertRaises(FileNotFoundError):
            load_words('definitely_not_a_file.txt')


if __name__ == '__main__':
    unittest.main()
