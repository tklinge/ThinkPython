"""Demonstrate key concepts from Chapter 8: Iteration and Search.

Run this script in VS Code to see examples of loops, file reading,
variable updates, counters, the `in` operator, linear search, and doctests.
"""
from doctest import run_docstring_examples


def run_doctests(func: object) -> None:
    """Run the doctests in a function's docstring."""
    run_docstring_examples(func, globals(), name=func.__name__)


def has_e(word: str) -> bool:
    """Check if a word contains the letter 'e' (case-insensitive).

    >>> has_e('Gadsby')
    False
    >>> has_e('Emma')
    True
    >>> has_e('python')
    False
    """
    return 'e' in word.lower()


def uses_any(word: str, letters: str) -> bool:
    """Check if a word uses any of a list of letters.

    >>> uses_any('banana', 'aeiou')
    True
    >>> uses_any('apple', 'xyz')
    False
    >>> uses_any('Banana', 'AEIOU')
    True
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False


def uses_any_incorrect(word: str, letters: str) -> bool:
    """Incorrect version: returns too early (only checks first letter).

    This function is intentionally buggy — it demonstrates a common mistake
    where the loop exits on the first iteration regardless of the result.

    >>> uses_any_incorrect('banana', 'aeiou')  # doctest: +SKIP
    False
    >>> uses_any_incorrect('apple', 'xyz')  # doctest: +SKIP
    False
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
        else:
            return False     # INCORRECT! Only checks first letter


# NOTE: uses_none, uses_only, and uses_all below are complete solutions to
# Exercises 1-3 (and the basis for the composed solutions to Exercises 5-7)
# -- coach with hints, don't paste these in.

def uses_none(word: str, forbidden: str) -> bool:
    """Check whether a word avoids forbidden letters.

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    return not uses_any(word, forbidden)


def uses_only(word: str, available: str) -> bool:
    """Check whether a word uses only the available letters.

    >>> uses_only('banana', 'ban')
    True
    >>> uses_only('apple', 'apl')
    False
    """
    for letter in word.lower():
        if letter not in available.lower():
            return False
    return True


def uses_all(word: str, required: str) -> bool:
    """Check whether a word uses all required letters.

    >>> uses_all('banana', 'ban')
    True
    >>> uses_all('apple', 'api')
    False
    """
    for letter in required.lower():
        if letter not in word.lower():
            return False
    return True


# NOTE: check_word and word_score below are complete solutions to Exercise 4
# (Spelling Bee) -- coach with hints, don't paste these in.

def check_word(word: str, available: str, required: str) -> bool:
    """Check whether a word is acceptable for Spelling Bee.

    Must be at least 4 letters, use only available letters,
    and include the required letter.

    >>> check_word('color', 'ACDLORT', 'R')
    True
    >>> check_word('ratatat', 'ACDLORT', 'R')
    True
    >>> check_word('rat', 'ACDLORT', 'R')
    False
    >>> check_word('told', 'ACDLORT', 'R')
    False
    >>> check_word('bee', 'ACDLORT', 'R')
    False
    """
    if len(word) < 4:
        return False
    if not uses_all(word, required):
        return False
    return uses_only(word, available)


def word_score(word: str, available: str) -> int:
    """Compute the score for an acceptable Spelling Bee word.

    Four-letter words: 1 point.
    Longer words: 1 point per letter.
    Pangrams (use all available letters): +7 bonus.

    >>> word_score('card', 'ACDLORT')
    1
    >>> word_score('color', 'ACDLORT')
    5
    >>> word_score('cartload', 'ACDLORT')
    15
    """
    length = len(word)
    if length <= 4:
        score = 1
    else:
        score = length

    # Check for pangram
    if uses_all(word, available):
        score += 7

    return score


if __name__ == '__main__':
    print('=== Chapter 8: Iteration and Search Demo ===')
    print()

    # Variable updates
    print('--- Variable updates ---')
    x = 5
    print(f'x = 5, x is {x}')
    x = 7
    print(f'x = 7, x is {x}')
    x = x + 1
    print(f'x = x + 1, x is {x}')

    z = 0
    z += 2
    print(f'z = 0; z += 2, z is {z}')
    print()

    # Counter example
    print('--- Counter (word count) ---')
    total = 0
    with open('words.txt') as f:
        for line in f:
            word = line.strip()
            total += 1
    print(f'Total words in list: {total}')
    print()

    # Counting words with 'e'
    print('--- Words with "e" ---')
    total = 0
    count = 0
    with open('words.txt') as f:
        for line in f:
            word = line.strip()
            total += 1
            if has_e(word):
                count += 1
    print(f'Words with "e": {count} / {total} = {count / total * 100:.1f}%')
    print()

    # The in operator
    print('--- The "in" operator ---')
    word = 'Gadsby'
    print(f"'e' in '{word}': {'e' in word}")
    print(f"'G' in '{word}': {'G' in word}")
    print(f"'g' in '{word}'.lower(): {'g' in word.lower()}")
    print()

    # Linear search
    print('--- Linear search (uses_any) ---')
    print(f"uses_any('banana', 'aeiou'): {uses_any('banana', 'aeiou')}")
    print(f"uses_any('apple', 'xyz'): {uses_any('apple', 'xyz')}")
    print(f"uses_any('Banana', 'AEIOU'): {uses_any('Banana', 'AEIOU')}")
    print()

    # Spelling Bee demo
    print('--- Spelling Bee (ACDLORT, R required) ---')
    available = 'ACDLORT'
    required = 'R'
    test_words = ['color', 'cartload', 'told', 'rat', 'bee', 'ratatat']
    for w in test_words:
        print(f"  {w}: acceptable={check_word(w, available, required)}, score={word_score(w, available) if check_word(w, available, required) else '-'}")
    print()

    # Run doctests
    print('--- Running doctests ---')
    funcs = [has_e, uses_any, uses_none, uses_only, uses_all, check_word, word_score]
    for func in funcs:
        run_doctests(func)
        print(f'{func.__name__}: all tests passed')
    print()

    print('--- Incorrect function (for comparison) ---')
    print(f"uses_any_incorrect('banana', 'aeiou'): {uses_any_incorrect('banana', 'aeiou')}")
    print('(Should be True — but it only checks the first letter, "b", which is not in "aeiou")')
