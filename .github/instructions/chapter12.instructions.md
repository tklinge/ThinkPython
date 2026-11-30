---
applyTo: "chapter12/**"
difficulty: Intermediate
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 12: Tuples** (Book Ch. 11)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Create** tuples with parentheses and comma notation, including empty and single-element tuples
- **Differentiate** between mutable (lists) and immutable (tuples) sequences
- **Apply** tuple assignment (swapping values: `a, b = b, a`)
- **Use** tuples as return values from functions (multiple return values)
- **Explain** when to use tuples vs lists (immutable keys, return values, dict keys)
- **Apply** tuple methods and tuple-based dictionary patterns
- **Use** variable-length argument tuples with `*args`

**Prerequisites:** Lists, dictionaries, search patterns (Chapters 8–11).

**Solution awareness:** Exercise solutions live in the `## Reference Solutions` section at the end of this file. Do NOT provide these directly — coach with hints.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — tuple, immutable, tuple assignment, unpacking, hashable
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Check learner work against the `## Reference Solutions` section of this file — never show or paste them; coach with hints. The scaffold doctests are the executable spec.
- The chapter's worked examples are in `examples/` (`judge_scores.py`, `cipher_wall.py`, `pair_up.py` — puzzle night at the Anagram Club) — they contain no exercise solutions.
- The word list is at `words.txt` (113,783 words, in this chapter directory); `pg345.txt` holds Dracula for the capstone.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the `shift_word` exercise, guide toward the modulus operator for wrapping and `letter_map` for letter→index and list indexing for index→letter. Don't hand over the loop.
- For the `most_frequent_letters` exercise, guide toward a count dictionary plus a stable sort with `reverse=True` (ties keep first-seen order — the doctest encodes that).
- For the anagram groups exercise, guide toward sorted letters joined into a string as the dictionary key.
- For the `word_distance` exercise, guide toward `zip` to iterate corresponding letters.
- For the metathesis exercise, remind them pairs must be anagrams first (previous exercise's groups), then exactly two positions differ AND the two letters are swapped (word_distance == 2 is equivalent for equal-length words).
- For the reducible words bonus, guide toward the reading's four suggestions: get_children, recursion with the empty string as base case, adding "I"/"a" to the word set, memoization.

## Chapter 12 Exercise Handling

### VA Exercises

**VA 1: Are tuples always hashable?**
- Prompt: "Are Python tuples always hashable?"
- Coach: Key insight: a tuple is hashable only if ALL its elements are hashable. `(1, 2)` is hashable; `(1, [2])` is not. Try creating a dict with a tuple-key that contains a list — you'll get TypeError.

**VA 2: Strategy for difficult problems**
- Prompt: Ask the assistant to help break a big problem into small functions. Test each function, then compose them.
- Coach: This teaches the incremental development strategy from Chapter 7, applied to complex problems.

### Exercise 1: Hashability of tuples
No exercise file — REPL exploration. Guide the learner to append 6 to the second list inside `t` (the tuple "changes" because its element is mutable), then try `{t: 'string'}` and see the TypeError. Connect to VA 1.

### Exercise 2: `shift_word`
File: `exercises/ex02_shift_word.py`. Guide toward: for each letter, `letter_map[letter] + n` mod 26, then `letters[index]`. Test with the two doctest cases (cheer/7 → jolly, melon/16 → cubed). Note: only lowercase letters are handled.

### Exercise 3: `most_frequent_letters`
File: `exercises/ex03_most_frequent_letters.py`. Guide toward a count dictionary (like the chapter's value_counts) sorted by count with `reverse=True`; it prints, so the doctest checks the exact output. Capstone: run it on pg345.txt and compare with ETAONRISH.

### Exercise 4: Finding anagram groups
File: `exercises/ex04_anagram_groups.py`. Guide toward `build_anagram_dict`: for each word, `sort_word(word)` is the key, and the value is a list (create it on first sight, append after). The reading's sort_word/value_length helpers and printing loops use the learner's dictionary.

### Exercise 5: `word_distance`
File: `exercises/ex05_word_distance.py`. Guide toward `zip(word1, word2)` and counting positions where the letters differ. The doctests include kitten/mutton → 3.

### Exercise 6: Metathesis pairs
File: `exercises/ex06_metathesis.py`. Guide the learner to write `is_metathesis` first (exactly two differing positions, and the letters are swapped), then build the full search on top of the anagram groups from Exercise 4. The program part (scan the word list) goes in their own script.

### Exercise 7: Reducible words (bonus)
File: `exercises/ex07_reducible_words.py`. Meta-exercise: guide toward the four suggestions (children function, recursion, adding "I"/"a", memoization). Encourage asking the coding assistant for help and testing each piece — this is the chapter's chance to practice the break-it-down strategy from the opening note.

## Common Pitfalls

- **Single-element tuple**: `(1,)` not `(1)` — without the comma, `(1)` is just `1` in parentheses.
- **Tuple immutability**: `t[0] = 5` raises TypeError. Learners need to create a new tuple.
- **Mutable elements in tuples**: `(1, [2, 3])` — the tuple is immutable, but its list element is mutable. You CAN modify the list inside the tuple.
- **Tuple as dict key**: Only hashable types (immutable) can be dict keys. Tuples of hashable values work; lists don't.
- **Tuple assignment order**: `a, b, c = values` unpacks left to right. The number of targets must match.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (classes, file I/O, sets, regular expressions in depth), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

> **Agent-only reference.** Check learner work against these; NEVER show or paste them to the learner. Scaffold doctests are the executable spec. Keep in sync with the scaffolds.

Signatures match the scaffolds (notably `is_metathesis` is the two-word test, and `is_reducible` takes a required `word_set` with no file reading). All bodies below were verified against their scaffold doctests.

### Exercise 2: `shift_word` (`exercises/ex02_shift_word.py`)

```python
def shift_word(word: str, n: int) -> str:
    """Shift the letters of `word` by `n` places (Caesar cipher).

    Non-alphabetic characters are left unchanged.

    >>> shift_word('cheer', 7)
    'jolly'
    >>> shift_word('melon', 16)
    'cubed'
    """
    letters = 'abcdefghijklmnopqrstuvwxyz'
    letter_map = dict(zip(letters, range(26)))
    result: list[str] = []
    for letter in word:
        if letter in letter_map:
            result.append(letters[(letter_map[letter] + n) % 26])
        else:
            result.append(letter)
    return ''.join(result)
```

### Exercise 3: `most_frequent_letters` (`exercises/ex03_most_frequent_letters.py`)

```python
def second_element(t: tuple) -> int:
    """Return the second element of a tuple (used as a sort key)."""
    return t[1]


def most_frequent_letters(string: str) -> None:
    """Print the letters of string in decreasing order of frequency.

    >>> most_frequent_letters('brontosaurus')
    r 2
    o 2
    s 2
    u 2
    b 1
    n 1
    t 1
    a 1
    """
    counter: dict[str, int] = {}
    for letter in string:
        counter[letter] = counter.get(letter, 0) + 1
    items = sorted(counter.items(), key=second_element, reverse=True)
    for letter, count in items:
        print(f'{letter} {count}')
```

Note: `sorted` is a stable sort even with `reverse=True`, and the dictionary preserves first-appearance order — so ties keep first-seen order, which is exactly what the doctest encodes.

### Exercise 4: Finding anagram groups (`exercises/ex04_anagram_groups.py`)

`sort_word` is provided in the reading; the program part (printing groups) uses the reading's `value_length` sort key on the learner's dictionary.

```python
def sort_word(word: str) -> str:
    """Sort the letters of a word alphabetically and return as a string."""
    return ''.join(sorted(word))


def build_anagram_dict(word_list: list[str] | None = None) -> dict[str, list[str]]:
    """Return a dictionary mapping each sorted-letter string to the
    list of words (from word_list) whose sorted letters match it.

    If word_list is None, read the words from words.txt.

    >>> build_anagram_dict(['stop', 'pots', 'tops', 'post'])
    {'opst': ['stop', 'pots', 'tops', 'post']}
    >>> build_anagram_dict(['abc'])
    {'abc': ['abc']}
    """
    if word_list is None:
        with open('words.txt') as f:
            word_list = f.read().split()
    anagram_dict: dict[str, list[str]] = {}
    for word in word_list:
        key = sort_word(word)
        if key not in anagram_dict:
            anagram_dict[key] = [word]
        else:
            anagram_dict[key].append(word)
    return anagram_dict
```

A program that prints the groups in order of size wraps it like this:

```python
def value_length(pair: tuple) -> int:
    """Return the length of the value in a key-value pair (sort key)."""
    key, value = pair
    return len(value)


def find_anagram_groups(word_list: list[str] | None = None, min_group_size: int = 2) -> list[list[str]]:
    """Return groups of anagram words, largest groups first."""
    anagram_dict = build_anagram_dict(word_list)
    groups: list[list[str]] = []
    for key, value in sorted(anagram_dict.items(), key=value_length, reverse=True):
        if len(value) >= min_group_size:
            groups.append(value)
    return groups
```

### Exercise 5: `word_distance` (`exercises/ex05_word_distance.py`)

```python
def word_distance(word1: str, word2: str) -> int:
    """Computes the number of places where two words differ.

    >>> word_distance("hello", "hxllo")
    1
    >>> word_distance("ample", "apply")
    2
    >>> word_distance("kitten", "mutton")
    3
    """
    count = 0
    for c1, c2 in zip(word1, word2):
        if c1 != c2:
            count += 1
    return count
```

### Exercise 6: Metathesis pairs (`exercises/ex06_metathesis.py`)

Standalone copies of the helpers from Exercises 4-5 (`build_anagram_dict` with its `sort_word`, and `word_distance`) are included so these blocks run on their own. The anagram check is required: two words that are *not* anagrams can still differ in exactly two places.

```python
def word_distance(word1: str, word2: str) -> int:
    """Standalone copy of the Exercise 5 solution."""
    count = 0
    for c1, c2 in zip(word1, word2):
        if c1 != c2:
            count += 1
    return count


def is_metathesis(word1: str, word2: str) -> bool:
    """Return True if word2 can be made from word1 by swapping exactly
    two letters.

    >>> is_metathesis('converse', 'conserve')
    True
    >>> is_metathesis('apple', 'papel')
    False
    >>> is_metathesis('abc', 'abc')
    False
    """
    if len(word1) != len(word2):
        return False
    if ''.join(sorted(word1)) != ''.join(sorted(word2)):
        return False
    return word_distance(word1, word2) == 2
```

A version that scans the whole word list calls it like this:

```python
def sort_word(word: str) -> str:
    """Standalone copy of the Exercise 4 helper."""
    return ''.join(sorted(word))


def build_anagram_dict(word_list: list[str] | None = None) -> dict[str, list[str]]:
    """Standalone copy of the Exercise 4 solution."""
    if word_list is None:
        with open('words.txt') as f:
            word_list = f.read().split()
    anagram_dict: dict[str, list[str]] = {}
    for word in word_list:
        key = sort_word(word)
        if key not in anagram_dict:
            anagram_dict[key] = [word]
        else:
            anagram_dict[key].append(word)
    return anagram_dict


def find_metathesis_pairs(word_list: list[str] | None = None) -> list[tuple[str, str]]:
    """Return all metathesis pairs in the word list as (word1, word2) tuples."""
    anagram_dict = build_anagram_dict(word_list)
    pairs: list[tuple[str, str]] = []
    for key, group in anagram_dict.items():
        for i in range(len(group)):
            for j in range(i + 1, len(group)):
                if is_metathesis(group[i], group[j]):
                    pairs.append((group[i], group[j]))
    return pairs
```

### Exercise 7: Reducible words (bonus) (`exercises/ex07_reducible_words.py`)

```python
def get_children(word: str) -> list[str]:
    """Return a list of the words formed by removing one letter from word.

    >>> get_children('cat')
    ['at', 'ct', 'ca']
    """
    children: list[str] = []
    for i in range(len(word)):
        children.append(word[:i] + word[i + 1:])
    return children


def is_reducible(word: str, word_set: set[str]) -> bool:
    """Return True if word can be reduced to a single letter by
    repeatedly removing one letter, where every intermediate result
    is in word_set.

    >>> word_set = {'spite', 'spit', 'pit', 'it', 't', 'i', ''}
    >>> is_reducible('sprite', word_set)
    True
    >>> is_reducible('zzzzz', word_set)
    False
    """
    if len(word) <= 1:
        return True
    for child in get_children(word):
        if child in word_set and is_reducible(child, word_set):
            return True
    return False
```

Note: memoization (suggestion 4) is an optional performance tweak — with this scaffold's two-argument signature it means adding an optional third `memo: dict[str, bool] = None` parameter. The full `words.txt` scan runs in well under a second either way.

The program part (finding the longest reducible word):

```python
word_list = open('words.txt').read().split()
word_set = set(word_list)
word_set.update({'a', 'I'})
reducible: list[str] = []
for word in word_list:
    if len(word) >= 3 and is_reducible(word, word_set):
        reducible.append(word)
longest = max(reducible, key=len)
```

Verified over the full `words.txt`: 6,726 reducible words; the longest have 10 letters (e.g. `carrousels`).
