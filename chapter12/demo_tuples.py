"""Demonstrate key concepts from Chapter 12: Tuples.

Run this script in VS Code to see examples of tuple creation, tuple assignment,
packing/unpacking, zip, sorting with keys, dictionary inversion, and exercise solutions.
"""

import os


# --- Reading functions ---

def min_max(t: list) -> tuple:
    """Return the minimum and maximum values in a sequence as a tuple.

    >>> min_max([2, 4, 1, 3])
    (1, 4)
    >>> min_max([5])
    (5, 5)
    """
    return min(t), max(t)


def mean(*args: int) -> float:
    """Compute the arithmetic mean of any number of arguments.

    >>> mean(1, 2, 3)
    2.0
    >>> mean(10, 20, 30, 40)
    25.0
    """
    return sum(args) / len(args)


def trimmed_mean(*args: int) -> float:
    """Compute the mean after removing the lowest and highest values.

    >>> trimmed_mean(1, 2, 3, 10)
    2.5
    >>> trimmed_mean(5, 10, 15)
    10.0
    """
    low, high = min_max(args)
    trimmed = list(args)
    trimmed.remove(low)
    trimmed.remove(high)
    return mean(*trimmed)


def value_counts(string: str) -> dict[str, int]:
    """Count how many times each element appears in a sequence.

    >>> value_counts('banana')
    {'b': 1, 'a': 3, 'n': 2}
    >>> value_counts('parrot')
    {'p': 1, 'a': 1, 'r': 2, 'o': 1, 't': 1}
    """
    counter: dict[str, int] = {}
    for letter in string:
        if letter not in counter:
            counter[letter] = 1
        else:
            counter[letter] += 1
    return counter


def second_element(t: tuple) -> int:
    """Return the second element of a tuple.

    Used as a sort key for tuples where the second element is a count.

    >>> second_element(('a', 3))
    3
    >>> second_element(('x', 10))
    10
    """
    return t[1]


def invert_dict(d: dict) -> dict:
    """Invert a dictionary, mapping values to lists of keys.

    If multiple keys map to the same value, they are collected into a list.

    >>> invert_dict({'p': 1, 'a': 1, 'r': 2, 'o': 1, 't': 1})
    {1: ['p', 'a', 'o', 't'], 2: ['r']}
    >>> invert_dict({'a': 1, 'b': 2})
    {1: ['a'], 2: ['b']}
    """
    new: dict = {}
    for key, value in d.items():
        if value not in new:
            new[value] = [key]
        else:
            new[value].append(key)
    return new


# --- Exercise solutions ---

def shift_word(word: str, n: int) -> str:
    """Shift the letters of `word` by `n` places (Caesar cipher).

    Letters wrap around from 'z' to 'a'. Non-alphabetic characters
    are left unchanged.

    >>> shift_word('cheer', 7)
    'jolly'
    >>> shift_word('melon', 16)
    'cubed'
    >>> shift_word('a', 25)
    'z'
    >>> shift_word('z', 1)
    'a'
    """
    letters = 'abcdefghijklmnopqrstuvwxyz'
    letter_map = dict(zip(letters, range(26)))
    result: list[str] = []
    for letter in word:
        if letter in letter_map:
            new_index = (letter_map[letter] + n) % 26
            result.append(letters[new_index])
        else:
            result.append(letter)
    return ''.join(result)


def most_frequent_letters(string: str) -> None:
    """Print the letters in `string` in decreasing order of frequency.

    Usage:
        >>> most_frequent_letters('banana')
        a 3
        n 2
        b 1
    """
    counter = value_counts(string)
    sorted_items = sorted(counter.items(), key=second_element, reverse=True)
    for letter, count in sorted_items:
        print(f"{letter} {count}")


def sort_word(word: str) -> str:
    """Sort the letters of a word alphabetically and return as a string.

    >>> sort_word('stop')
    'opst'
    >>> sort_word('hello')
    'ehllo'
    """
    return ''.join(sorted(word))


def build_anagram_dict(word_list: list[str] | None = None) -> dict[str, list[str]]:
    """Build a dictionary mapping sorted letters to lists of anagram words.

    Args:
        word_list: list of words (defaults to data/words.txt)

    Returns:
        dict mapping sorted-letter strings to lists of words

    >>> d = build_anagram_dict(['stop', 'pots', 'tops', 'post'])
    >>> sorted(d.get('opst', []))
    ['post', 'pots', 'stop', 'tops']
    """
    if word_list is None:
        data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
        with open(os.path.join(data_dir, 'words.txt')) as f:
            word_list = f.read().split()

    anagram_dict: dict[str, list[str]] = {}
    for word in word_list:
        key = sort_word(word)
        if key not in anagram_dict:
            anagram_dict[key] = [word]
        else:
            anagram_dict[key].append(word)
    return anagram_dict


def value_length(pair: tuple) -> int:
    """Return the length of the value in a key-value pair.

    Used as a sort key to find the longest lists of anagrams.

    >>> value_length(('key', [1, 2, 3, 4]))
    4
    >>> value_length(('x', ['a']))
    1
    """
    key, value = pair
    return len(value)


def find_anagram_groups(word_list: list[str] | None = None, min_group_size: int = 2) -> list[list[str]]:
    """Find all groups of words that are anagrams of each other.

    Args:
        word_list: list of words to search (defaults to data/words.txt)
        min_group_size: minimum number of words in a group (default 2)

    Returns:
        list of lists, each containing words that are mutual anagrams,
        sorted by group size descending.

    >>> groups = find_anagram_groups(['stop', 'pots', 'tops', 'cat', 'act'])
    >>> len(groups)
    2
    >>> all(len(g) >= 2 for g in groups)
    True
    """
    anagram_dict = build_anagram_dict(word_list)
    anagram_items = sorted(
        anagram_dict.items(),
        key=value_length,
        reverse=True
    )
    groups: list[list[str]] = []
    for key, value in anagram_items:
        if len(value) >= min_group_size:
            groups.append(value)
    return groups


def word_distance(word1: str, word2: str) -> int:
    """Computes the number of places where two words differ.

    The words must be the same length. Uses zip to compare
    corresponding letters.

    >>> word_distance("hello", "hxllo")
    1
    >>> word_distance("ample", "apply")
    2
    >>> word_distance("kitten", "mutton")
    3
    >>> word_distance("same", "same")
    0
    """
    count = 0
    for c1, c2 in zip(word1, word2):
        if c1 != c2:
            count += 1
    return count


def find_metathesis_pairs(word_list: list[str] | None = None) -> list[tuple[str, str]]:
    """Find all pairs of words that differ by exactly two letters (a swap).

    A metathesis pair consists of two words that are anagrams of each
    other and differ by exactly two letter positions.

    Args:
        word_list: list of words to search (defaults to data/words.txt)

    Returns:
        list of (word1, word2) tuples, each a metathesis pair

    >>> pairs = find_metathesis_pairs(['converse', 'conserve', 'apple', 'papel'])
    >>> len(pairs)
    1
    >>> sorted(pairs[0])
    ['conserve', 'converse']
    """
    anagram_dict = build_anagram_dict(word_list)
    pairs: list[tuple[str, str]] = []
    for key, words in anagram_dict.items():
        if len(words) > 1:
            for i in range(len(words)):
                for j in range(i + 1, len(words)):
                    if len(words[i]) == len(words[j]) and word_distance(words[i], words[j]) == 2:
                        pairs.append((words[i], words[j]))
    return pairs


def get_children(word: str) -> list[str]:
    """Generate all words formed by removing one letter from `word`.

    >>> sorted(get_children('sprite'))
    ['prite', 'spite', 'sprie', 'sprit', 'sprte', 'srite']
    >>> get_children('cat')
    ['at', 'ct', 'ca']
    """
    children: list[str] = []
    for i in range(len(word)):
        children.append(word[:i] + word[i+1:])
    return children


def is_reducible(word: str, word_dict: dict | None = None, memo: dict | None = None) -> bool:
    """Check if a word is reducible (can be reduced to single letters by removing one at a time).

    A word is reducible if removing any one letter produces another valid
    word that is also reducible. Base case: empty string or single letter.

    Args:
        word: string to check
        word_dict: dict of valid words (defaults to data/words.txt + 'a', 'I')
        memo: dict for memoization (created if not provided)

    Returns:
        True if the word can be fully reduced through valid words

    >>> is_reducible('start')  # start -> star -> tar -> ar -> a
    True
    >>> is_reducible('zzzzz')
    False
    """
    if memo is None:
        memo = {}
    if word in memo:
        return memo[word]
    if len(word) <= 1:
        memo[word] = True
        return True
    if word_dict is None:
        data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
        word_dict = {}
        with open(os.path.join(data_dir, 'words.txt')) as f:
            for w in f:
                word_dict[w.strip()] = True
        word_dict['a'] = True
        word_dict['I'] = True

    for child in get_children(word):
        if child in word_dict and is_reducible(child, word_dict, memo):
            memo[word] = True
            return True
    memo[word] = False
    return False


def find_reducible_words(min_length: int = 3, word_list: list[str] | None = None) -> list[str]:
    """Find all words that can be fully reduced by removing letters one at a time.

    Args:
        min_length: minimum word length to include (default 3)
        word_list: list of words to search (defaults to data/words.txt)

    Returns:
        list of reducible words, sorted by length descending

    >>> words = find_reducible_words(5, ['start', 'star', 'tar', 'ar', 'a', 'hello'])
    >>> 'start' in words
    True
    >>> 'hello' in words
    False
    """
    if word_list is None:
        data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
        with open(os.path.join(data_dir, 'words.txt')) as f:
            word_list = f.read().split()

    data_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
    word_dict: dict[str, bool] = {}
    with open(os.path.join(data_dir, 'words.txt')) as f:
        for w in f:
            word_dict[w.strip()] = True
    word_dict['a'] = True
    word_dict['I'] = True

    memo: dict[str, bool] = {}
    reducible: list[str] = []
    for word in word_list:
        if len(word) >= min_length and is_reducible(word, word_dict, memo):
            reducible.append(word)

    return sorted(reducible, key=len, reverse=True)


if __name__ == '__main__':
    print('=== Chapter 12: Tuples Demo ===')

    # Tuple creation
    print('\n--- Tuple creation ---')
    t = 'l', 'u', 'p', 'i', 'n'
    print(f"t = {t}")
    print(f"type(t) = {type(t).__name__}")

    t = tuple('lupin')
    print(f"tuple('lupin') = {t}")

    print(f"tuple() = {tuple()}")
    print(f"('p',) = {('p',)}, type = {type(('p',)).__name__}")
    print(f"('p') = {('p')}, type = {type(('p')).__name__}  # not a tuple!")

    # Tuple operations
    print('\n--- Tuple operations ---')
    t = tuple('lupin')
    print(f"t[0] = {t[0]!r}")
    print(f"t[1:3] = {t[1:3]}")
    print(f"tuple('lup') + ('i', 'n') = {tuple('lup') + ('i', 'n')}")
    print(f"tuple('spam') * 2 = {tuple('spam') * 2}")
    print(f"sorted(t) = {sorted(t)}")
    print(f"tuple(reversed(t)) = {tuple(reversed(t))}")

    # Tuples are immutable
    print('\n--- Tuples are immutable ---')
    print("t[0] = 'L' -> TypeError: 'tuple' object does not support item assignment")
    print("t.remove('l') -> AttributeError: 'tuple' has no attribute 'remove'")

    # Tuples as dictionary keys
    print('\n--- Tuples as dictionary keys ---')
    d: dict = {}
    d[1, 2] = 3
    d[3, 4] = 7
    print(f"d[(1,2)] = {d[1, 2]}")
    print(f"d[(3,4)] = {d[3, 4]}")

    # Tuple assignment
    print('\n--- Tuple assignment ---')
    a, b = 1, 2
    print(f"a, b = {a, b}")

    email = 'monty@python.org'
    username, domain = email.split('@')
    print(f"email.split('@') -> username={username!r}, domain={domain!r}")

    # Swapping
    a, b = 1, 2
    a, b = b, a
    print(f"After a, b = b, a -> a={a}, b={b}")

    # Tuples as return values
    print('\n--- Tuples as return values ---')
    print(f"divmod(7, 3) = {divmod(7, 3)}")
    print(f"min_max([2, 4, 1, 3]) = {min_max([2, 4, 1, 3])}")

    # Argument packing/unpacking
    print('\n--- Argument packing/unpacking ---')
    print(f"mean(1, 2, 3) = {mean(1, 2, 3)}")
    print(f"mean(1, 2, 3, 10) = {mean(1, 2, 3, 10)}")
    print(f"trimmed_mean(1, 2, 3, 10) = {trimmed_mean(1, 2, 3, 10)}")
    print(f"divmod(*(7, 3)) = {divmod(*(7, 3))}")

    # Zip
    print('\n--- Zip ---')
    scores1 = [1, 2, 4, 5, 1, 5, 2]
    scores2 = [5, 5, 2, 2, 5, 2, 3]
    print(f"list(zip(scores1, scores2)) = {list(zip(scores1, scores2))}")

    wins = 0
    for team1, team2 in zip(scores1, scores2):
        if team1 > team2:
            wins += 1
    print(f"Team 1 wins: {wins}")

    # Enumerate
    print('\n--- Enumerate ---')
    print("list(enumerate('abc')) =", list(enumerate('abc')))

    # Comparing and sorting tuples
    print('\n--- Comparing and sorting ---')
    print(f"(0, 1, 2) < (0, 3, 4) = {(0, 1, 2) < (0, 3, 4)}")
    print(f"(0, 1, 2000000) < (0, 3, 4) = {(0, 1, 2000000) < (0, 3, 4)}")

    counter = value_counts('banana')
    print(f"value_counts('banana') = {counter}")
    items = sorted(counter.items(), key=second_element)
    print(f"sorted by count: {items}")
    print(f"max by count: {max(counter.items(), key=second_element)}")

    # Inverting a dictionary
    print('\n--- Inverting a dictionary ---')
    d = value_counts('parrot')
    print(f"value_counts('parrot') = {d}")
    print(f"invert_dict(d) = {invert_dict(d)}")

    # Exercise: shift_word
    print('\n--- shift_word (Caesar cipher) ---')
    print(f"shift_word('cheer', 7) = {shift_word('cheer', 7)!r}")
    print(f"shift_word('melon', 16) = {shift_word('melon', 16)!r}")

    # Exercise: most_frequent_letters
    print('\n--- most_frequent_letters ---')
    print("most_frequent_letters('brontosaurus'):")
    most_frequent_letters('brontosaurus')

    # Exercise: word_distance
    print('\n--- word_distance ---')
    print(f"word_distance('hello', 'hxllo') = {word_distance('hello', 'hxllo')}")
    print(f"word_distance('ample', 'apply') = {word_distance('ample', 'apply')}")
    print(f"word_distance('kitten', 'mutton') = {word_distance('kitten', 'mutton')}")

    # Exercise: anagram groups (sample)
    print('\n--- Anagram groups (top 5 largest) ---')
    groups = find_anagram_groups()
    for g in groups[:5]:
        print(f"  {len(g)} words: {g[:8]}{'...' if len(g) > 8 else ''}")

    # Exercise: metathesis pairs (sample)
    print('\n--- Metathesis pairs (first 10) ---')
    pairs = find_metathesis_pairs()
    for p in pairs[:10]:
        print(f"  {p[0]} -- {p[1]}")
    print(f"  ... total: {len(pairs)} pairs")

    # Exercise: reducible words (bonus)
    print('\n--- Reducible words (top 5 longest) ---')
    reducible = find_reducible_words()
    max_len = len(reducible[0])
    longest: list[str] = []
    for w in reducible:
        if len(w) == max_len:
            longest.append(w)
    print(f"  Longest ({max_len} letters): {longest}")

    print('\n=== Demo complete ===')
