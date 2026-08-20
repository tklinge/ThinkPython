"""Demonstrate key concepts from Chapter 11: Dictionaries.

Run this script in VS Code to see examples of dictionary creation,
lookup, counting, memoization, and word puzzle exercises.
"""


def reverse_word(word: str) -> str:
    """Reverse the letters in a word.

    >>> reverse_word('hello')
    'olleh'
    >>> reverse_word('stressed')
    'desserts'
    """
    return ''.join(reversed(word))


def value_counts(string: str) -> dict[str, int]:
    """Count how many times each element appears in a sequence.

    >>> value_counts('banana')
    {'b': 1, 'a': 3, 'n': 2}
    >>> value_counts([1, 2, 3, 2, 1])
    {1: 2, 2: 2, 3: 1}
    """
    counter: dict[str, int] = {}
    for letter in string:
        if letter not in counter:
            counter[letter] = 1
        else:
            counter[letter] += 1
    return counter


# NOTE: Complete solution to Exercise 1 (`value_counts_get`) — coach with
# hints, don't paste this in.
def value_counts_get(string: str) -> dict[str, int]:
    """Count using the dict.get method (more concise version).

    >>> value_counts_get('banana')
    {'b': 1, 'a': 3, 'n': 2}
    """
    counter: dict[str, int] = {}
    for letter in string:
        counter[letter] = counter.get(letter, 0) + 1
    return counter


def is_palindrome(word: str) -> bool:
    """Check if a word is a palindrome.

    >>> is_palindrome('bob')
    True
    >>> is_palindrome('hello')
    False
    >>> is_palindrome('deified')
    True
    """
    return reverse_word(word) == word


# NOTE: Complete solution to Exercise 2 (`has_duplicates`) — coach with
# hints, don't paste this in.
def has_duplicates(t: list) -> bool:
    """Check whether any element in a sequence appears more than once.

    >>> has_duplicates('banana')
    True
    >>> has_duplicates('ambidextrously')
    False
    >>> has_duplicates([1, 2, 2])
    True
    >>> has_duplicates([1, 2, 3])
    False
    """
    seen: dict = {}
    for item in t:
        if item in seen:
            return True
        seen[item] = True
    return False


# NOTE: Complete solution to Exercise 3 (`find_repeats`) — coach with
# hints, don't paste this in.
def find_repeats(counter: dict) -> list:
    """Makes a list of keys with values greater than 1.

    counter: dictionary that maps from keys to counts

    returns: list of keys

    >>> find_repeats({'b': 1, 'a': 3, 'n': 2})
    ['a', 'n']
    >>> find_repeats({1: 2, 2: 2, 3: 1})
    [1, 2]
    """
    repeats: list = []
    for key in counter:
        if counter[key] > 1:
            repeats.append(key)
    return repeats


# NOTE: Complete solution to Exercise 4 (`add_counters`) — coach with
# hints, don't paste this in.
def add_counters(counter1: dict, counter2: dict) -> dict:
    """Add two counter dictionaries together.

    Returns a new dictionary with combined counts.

    >>> add_counters({'a': 1, 'b': 2}, {'b': 3, 'c': 1})
    {'a': 1, 'b': 5, 'c': 1}
    >>> add_counters({}, {'x': 5})
    {'x': 5}
    """
    result = dict(counter1)
    for key in counter2:
        result[key] = result.get(key, 0) + counter2[key]
    return result


# NOTE: Complete solution to Exercise 5 (`is_interlocking`) — coach with
# hints, don't paste this in.
def is_interlocking(word: str, word_set: dict | None = None) -> bool:
    """Check if a word can be split into two words by alternating letters.

    word: string to check
    word_set: set or dict of valid words (loaded from words.txt)

    Returns True if both alternating-letter subsequences are valid words.

    >>> is_interlocking('schooled', {'shoe': 1, 'cold': 1})
    True
    >>> is_interlocking('hello', {'hlo': 1, 'el': 1})
    True
    """
    if word_set is None:
        word_set = {}
    first = word[0::2]
    second = word[1::2]
    return first in word_set and second in word_set


# Memoized fibonacci
known: dict[int, int] = {0: 0, 1: 1}


def fibonacci_memo(n: int) -> int:
    """Compute the nth Fibonacci number using memoization.

    >>> fibonacci_memo(0)
    0
    >>> fibonacci_memo(1)
    1
    >>> fibonacci_memo(5)
    5
    >>> fibonacci_memo(10)
    55
    """
    if n in known:
        return known[n]

    res = fibonacci_memo(n - 1) + fibonacci_memo(n - 2)
    known[n] = res
    return res


if __name__ == '__main__':
    print('=== Chapter 11: Dictionaries Demo ===')

    # Basic dictionary operations
    print('\n--- Basic dictionary ---')
    numbers = {'zero': 0, 'one': 1, 'two': 2}
    print(f"numbers = {numbers}")
    print(f"numbers['one'] = {numbers['one']}")
    print(f"len(numbers) = {len(numbers)}")
    print(f"'one' in numbers = {'one' in numbers}")
    print(f"1 in numbers = {1 in numbers}")
    print(f"1 in numbers.values() = {1 in numbers.values()}")

    # Dictionary creation methods
    print('\n--- Creating dictionaries ---')
    empty = dict()
    print(f"dict() = {empty}")
    copy = dict(numbers)
    print(f"dict(numbers) = {copy}")

    # Counter example
    print('\n--- value_counts ---')
    counter = value_counts('brontosaurus')
    print(f"value_counts('brontosaurus') = {counter}")
    counter_get = value_counts_get('brontosaurus')
    print(f"value_counts_get('brontosaurus') = {counter_get}")

    # Looping through dictionaries
    print('\n--- Looping through a dictionary ---')
    banana_counter = value_counts('banana')
    print(f"value_counts('banana') = {banana_counter}")
    print('Keys:')
    for key in banana_counter:
        print(f'  {key}')
    print('Key-value pairs:')
    for key in banana_counter:
        print(f'  {key}: {banana_counter[key]}')

    # get method
    print('\n--- dict.get ---')
    print(f"counter.get('b', 0) = {counter.get('b', 0)}")
    print(f"counter.get('z', 0) = {counter.get('z', 0)}")

    # Lists and dictionaries
    print('\n--- Lists and dictionaries ---')
    d = {4: ['r', 'o', 'u', 's']}
    print(f"{{4: ['r', 'o', 'u', 's']}} = {d}")

    # Palindrome check
    print('\n--- Palindromes ---')
    print(f"is_palindrome('deified') = {is_palindrome('deified')}")
    print(f"is_palindrome('hello') = {is_palindrome('hello')}")

    # has_duplicates
    print('\n--- has_duplicates ---')
    print(f"has_duplicates('banana') = {has_duplicates('banana')}")
    print(f"has_duplicates('ambidextrously') = {has_duplicates('ambidextrously')}")

    # find_repeats
    print('\n--- find_repeats ---')
    banana_counter = value_counts('banana')
    print(f"find_repeats({banana_counter}) = {find_repeats(banana_counter)}")

    # add_counters
    print('\n--- add_counters ---')
    c1 = value_counts('brontosaurus')
    c2 = value_counts('apatosaurus')
    combined = add_counters(c1, c2)
    print(f"value_counts('brontosaurus') = {c1}")
    print(f"value_counts('apatosaurus') = {c2}")
    print(f"add_counters(...) = {combined}")

    # is_interlocking
    print('\n--- is_interlocking ---')
    word_dict: dict[str, int] = {}
    with open('words.txt') as f:
        for line in f:
            word_dict[line.strip()] = 1
    print(f"is_interlocking('schooled') = {is_interlocking('schooled', word_dict)}")

    # Memoized fibonacci
    print('\n--- Memoized fibonacci ---')
    print(f"fibonacci_memo(10) = {fibonacci_memo(10)}")
    print(f"fibonacci_memo(20) = {fibonacci_memo(20)}")
    print(f"fibonacci_memo(40) = {fibonacci_memo(40)}")

    print('\n=== Demo complete ===')
