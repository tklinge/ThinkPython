"""Demonstrate key concepts from Chapter 19: Python Extras.

Run this script in VS Code to see examples of sets, counters, defaultdict,
conditional expressions, list comprehensions, any/all, namedtuples,
keyword argument packing, and unittest.
"""
import math
import random
import unittest
from collections import Counter, defaultdict, namedtuple
from doctest import run_docstring_examples


# =============================================================================
# Card / Deck / Hand classes from Chapter 18 (used in examples)
# =============================================================================

class Card:
    """Represents a standard playing card."""
    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit: int, rank: int) -> None:
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'


class Deck:
    """Represents a deck of cards."""

    def __init__(self, cards: list["Card"]) -> None:
        self.cards = cards

    def __str__(self) -> str:
        # NOTE: This list-comprehension body is the complete solution to
        # Exercise 6 — coach with hints, don't paste it in.
        return '\n'.join(str(card) for card in self.cards)

    @staticmethod
    def make_cards() -> list["Card"]:
        """Create a standard 52-card deck."""
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def pop_card(self) -> "Card":
        return self.cards.pop()

    def add_card(self, card: "Card") -> None:
        self.cards.append(card)


class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards = []


class PokerHand(Hand):
    """Represents a poker hand, supports partitioning by suit."""

    # NOTE: Complete solution to Exercise 3 (`PokerHand.partition`) — coach
    # with hints, don't paste this in.
    def partition(self) -> dict:
        """Partition cards by suit using defaultdict.

        Returns:
            dict mapping suit index to Hand objects
        """
        hands = defaultdict(Hand)
        for card in self.cards:
            hands[card.suit].add_card(card)
        return dict(hands)


# =============================================================================
# Set operations
# =============================================================================

def has_duplicates_set(t: list) -> bool:
    """Check whether a sequence has duplicate elements, using sets.

    >>> has_duplicates_set('abba')
    True
    >>> has_duplicates_set('abc')
    False
    >>> has_duplicates_set([])
    False
    """
    s = set(t)
    return len(s) < len(t)


def uses_only(word: str, available: str) -> bool:
    """Check whether word uses only letters from available, using sets.

    >>> uses_only('lattes', 'setal')
    True
    >>> uses_only('steak', 'taste')
    False
    >>> uses_only('', 'abc')
    True
    """
    return set(word) <= set(available)


# =============================================================================
# Counter operations
# =============================================================================

def is_anagram(word1: str, word2: str) -> bool:
    """Check whether two words are anagrams, using Counter.

    >>> is_anagram('table', 'bleat')
    True
    >>> is_anagram('table', 'tablet')
    False
    >>> is_anagram('', '')
    True
    """
    return Counter(word1) == Counter(word2)


# =============================================================================
# defaultdict
# =============================================================================

def all_anagrams(filename: str) -> dict:
    """Map each sorted-letter signature to list of anagrams, using defaultdict.

    Args:
        filename: path to a word list file (one word per line)

    Returns:
        dict mapping sorted-letter string to list of words
    """
    d = defaultdict(list)
    for line in open(filename):
        word = line.strip().lower()
        t = sort_word(word)
        d[t].append(word)
    return d


def sort_word(word: str) -> str:
    """Return the sorted letters of a word (used as anagram key).

    Matches the sort_word helper from Chapter 12's anagram exercise.

    >>> sort_word('table')
    'abelt'
    >>> sort_word('bleat')
    'abelt'
    """
    return ''.join(sorted(word))


# =============================================================================
# Conditional expressions
# =============================================================================

def factorial(n: int) -> int:
    """Compute n! using a conditional expression.

    >>> factorial(0)
    1
    >>> factorial(5)
    120
    >>> factorial(1)
    1
    """
    return 1 if n == 0 else n * factorial(n - 1)


# =============================================================================
# List comprehensions / generator expressions
# =============================================================================

def capitalize_title(title: str) -> str:
    """Capitalize each word in a title using a list comprehension.

    >>> capitalize_title('monty python and the holy grail')
    'Monty Python And The Holy Grail'
    """
    return ' '.join(word.capitalize() for word in title.split())


def is_palindrome(word: str) -> bool:
    """Check whether a word is a palindrome.

    >>> is_palindrome('racecar')
    True
    >>> is_palindrome('hello')
    False
    >>> is_palindrome('')
    True
    """
    return list(reversed(word)) == list(word)


def get_palindromes(filename: str = 'words.txt') -> list[str]:
    """Return a list of palindromic words from a word list file.

    Args:
        filename: path to a word list file

    Returns:
        list of palindrome words
    """
    word_list = [line.strip() for line in open(filename)]
    return [word for word in word_list if is_palindrome(word)]


# =============================================================================
# any / all
# =============================================================================

def uses_none(word: str, forbidden: str) -> bool:
    """Check whether a word avoids forbidden letters, using any().

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    return not any(letter in forbidden for letter in word)


def uses_all(word: str, required: str) -> bool:
    """Check whether a word uses all required letters, using all().

    >>> uses_all('banana', 'ban')
    True
    >>> uses_all('apple', 'api')
    False
    >>> uses_all('abcdefghijklmnopqrstuvwxyz', 'abc')
    True
    """
    return all(letter in word for letter in required)


# =============================================================================
# Named tuples
# =============================================================================

Point = namedtuple('Point', ['x', 'y'])


# =============================================================================
# Packing keyword arguments
# =============================================================================

def mean(*args: int, **kwargs) -> float:
    """Compute the mean of positional args, forwarding kwargs to sum.

    >>> mean(1, 2, 3)
    2.0
    >>> mean(1, 2, start=3)
    3.0
    """
    return sum(args, **kwargs) / len(args)


# =============================================================================
# Debugging tools
# =============================================================================

def add(a: float, b: float) -> float:
    """Add two numbers.

    >>> add(2, 2)
    4
    >>> add(-1, 1)
    0
    """
    return a + b


def run_doctests(func: object) -> None:
    """Run doctest examples for a function."""
    run_docstring_examples(func, globals(), name=func.__name__)


class TestExample(unittest.TestCase):
    """Example unittest test cases for the add function."""

    def test_add(self) -> None:
        result = add(2, 2)
        self.assertEqual(result, 4)

    def test_add_negative(self) -> None:
        result = add(-1, 1)
        self.assertEqual(result, 0)

    def test_add_floats(self) -> None:
        result = add(0.1, 0.2)
        self.assertAlmostEqual(result, 0.3, places=6)


def run_unittest() -> None:
    """Run all unittest tests in this module."""
    unittest.main(argv=[''], verbosity=0, exit=False)


# =============================================================================
# Exercise solutions
# NOTE: The functions below are the complete solutions to Exercises 1, 2, 4,
# and 5 (uses_none_set, can_spell, fibonacci, binomial_coeff) — coach with
# hints, don't paste these in.
# =============================================================================

def uses_none_set(word: str, forbidden: str) -> bool:
    """Check whether a word avoids forbidden letters, using set operations.

    >>> uses_none_set('banana', 'xyz')
    True
    >>> uses_none_set('apple', 'efg')
    False
    >>> uses_none_set('', 'abc')
    True
    """
    return len(set(word) & set(forbidden)) == 0


def can_spell(letters: str, word: str) -> bool:
    """Check whether the letters can spell the word.

    Uses Counter to account for letter counts (not just presence).

    >>> can_spell('table', 'belt')
    True
    >>> can_spell('table', 'late')
    True
    >>> can_spell('table', 'beet')
    False
    >>> can_spell('abc', 'abcd')
    False
    """
    letter_counts = Counter(letters.lower())
    word_counts = Counter(word.lower())
    for letter, count in word_counts.items():
        if letter_counts[letter] < count:
            return False
    return True


def fibonacci(n: int) -> int:
    """Compute the nth Fibonacci number using nested conditional expressions.

    >>> fibonacci(0)
    0
    >>> fibonacci(1)
    1
    >>> fibonacci(10)
    55
    >>> fibonacci(20)
    6765
    """
    return 0 if n == 0 else (1 if n == 1 else fibonacci(n - 1) + fibonacci(n - 2))


def binomial_coeff(n: int, k: int, memo: dict | None = None) -> int:
    """Compute the binomial coefficient "n choose k" with memoization.

    Uses nested conditional expressions and a memo dictionary.

    Args:
        n: number of trials
        k: number of successes
        memo: optional cache for computed values

    Returns:
        int: the binomial coefficient

    >>> binomial_coeff(10, 4)
    210
    >>> binomial_coeff(5, 0)
    1
    >>> binomial_coeff(0, 1)
    0
    >>> binomial_coeff(6, 3)
    20
    """
    if memo is None:
        memo = {}
    key = (n, k)
    if key in memo:
        return memo[key]
    result = 1 if k == 0 else (0 if n == 0 else binomial_coeff(n - 1, k, memo) + binomial_coeff(n - 1, k - 1, memo))
    memo[key] = result
    return result


# =============================================================================
# Main demo
# =============================================================================

if __name__ == '__main__':
    print('=== Chapter 19: Python Extras ===')
    print()

    # Sets
    print('--- Sets ---')
    s1 = set()
    s1.add('a')
    s1.add('b')
    print(f's1 = {s1}')
    s2 = set('acd')
    print(f's2 = {s2}')
    print(f'set("banana") = {set("banana")}')
    print(f's1.union(s2) = {s1.union(s2)}')
    print(f's1 - s2 = {s1 - s2}')
    print(f'set("ab") <= set("abc") = {set("ab") <= set("abc")}')
    print()

    # Counters
    print('--- Counters ---')
    counter = Counter('banana')
    print(f'Counter("banana") = {counter}')
    print(f'counter["d"] = {counter["d"]}')
    print(f'counter.most_common() = {counter.most_common()}')
    counter2 = Counter('bans')
    print(f'Counter("bans") = {counter2}')
    print(f'counter + counter2 = {counter + counter2}')
    print()

    # defaultdict
    print('--- defaultdict ---')
    d = defaultdict(list)
    key = ('into', 'the')
    d[key].append('woods')
    print(f'd[("into", "the")] = {d[key]}')
    print()

    # Conditional expressions
    print('--- Conditional expressions ---')
    x = 5
    y = math.log(x) if x > 0 else float('nan')
    print(f'math.log({x}) if {x} > 0 else nan = {y}')
    print(f'factorial(5) = {factorial(5)}')
    print()

    # List comprehensions
    print('--- List comprehensions ---')
    title = 'monty python and the holy grail'
    print(f'capitalize_title("{title}") = {capitalize_title(title)}')
    print(f'sum(1/2**n for n in range(10)) = {sum(1/2**n for n in range(10))}')
    print()

    # any / all
    print('--- any / all ---')
    print(f'uses_none("banana", "xyz") = {uses_none("banana", "xyz")}')
    print(f'uses_none("apple", "efg") = {uses_none("apple", "efg")}')
    print(f'uses_all("banana", "ban") = {uses_all("banana", "ban")}')
    print(f'uses_all("apple", "api") = {uses_all("apple", "api")}')
    print()

    # Named tuples
    print('--- Named tuples ---')
    p = Point(1, 2)
    print(f'Point(1, 2) = {p}')
    print(f'p.x = {p.x}, p.y = {p.y}')
    print(f'p[0] = {p[0]}, p[1] = {p[1]}')
    print(f'p == Point(1, 2) = {p == Point(1, 2)}')
    d = dict(x=1, y=2)
    print(f'Point(**dict(x=1, y=2)) = {Point(**d)}')
    print()

    # Keyword argument packing
    print('--- Keyword argument packing ---')
    print(f'mean(1, 2, 3) = {mean(1, 2, 3)}')
    print(f'mean(1, 2, start=3) = {mean(1, 2, start=3)}')
    print()

    # Exercise solutions
    print('--- Exercise solutions ---')
    print(f'uses_none_set("banana", "xyz") = {uses_none_set("banana", "xyz")}')
    print(f'uses_none_set("apple", "efg") = {uses_none_set("apple", "efg")}')
    print(f'can_spell("table", "belt") = {can_spell("table", "belt")}')
    print(f'can_spell("table", "beet") = {can_spell("table", "beet")}')
    print(f'fibonacci(10) = {fibonacci(10)}')
    print(f'fibonacci(20) = {fibonacci(20)}')
    print(f'binomial_coeff(10, 4) = {binomial_coeff(10, 4)}')
    print(f'binomial_coeff(6, 3) = {binomial_coeff(6, 3)}')
    print()

    # unittest
    print('--- unittest ---')
    run_unittest()
    print()
    print('=== Demo complete ===')
