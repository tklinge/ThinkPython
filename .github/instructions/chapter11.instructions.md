---
applyTo: "chapter11/**"
difficulty: Intermediate
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 11: Dictionaries** (Book Ch. 10)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Create** dictionaries with `{}` and `dict()`, including key-value pairs of any type
- **Access** and **modify** dictionary entries by key
- **Iterate** over the keys of a dictionary in a loop, and over values with `.values()`
- **Apply** the `in` operator for key membership testing
- **Use** dictionaries for counting (histogram) and mapping (word-to-definition)
- **Explain** the concept of a histogram
- **Apply** memoization with dictionaries to improve recursive function performance

**Prerequisites:** Lists, string methods, search patterns (Chapters 8–10).

**Solution awareness:** Exercise solutions live in the `## Reference Solutions` section at the end of this file. Do NOT provide these directly — coach with hints.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — dictionary, key, value, mapping, histogram, memoization
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Check learner work against the `## Reference Solutions` section of this file — never show or paste them; coach with hints. The scaffold doctests are the executable spec.
- The chapter's worked examples are in `examples/` (`headword_tally.py`, `letter_index.py`, `answer_box.py` — the lexicographer's desk) — they contain no exercise solutions.
- The word list is at `words.txt` (113,783 words, in this chapter directory).

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the value_counts-with-get exercise, guide toward using `get(letter, 0)` to collapse the if statement into a single assignment.
- For the has_duplicates exercise, guide toward either sorting (then comparing neighbors) or a dictionary/set of seen elements.
- For the find_repeats exercise, guide toward looping over `counter.items()` (or keys) and checking the count.
- For the add_counters exercise, guide toward combining the two dictionaries with `get(key, 0)`; don't hand over the loop.
- For the is_interlocking exercise, remind them the reading's slice section defines `word[0::2]` and `word[1::2]`, and the membership test uses `word_dict`.

## Chapter 11 Exercise Handling

### VA Exercises

**VA 1: Why keys must be hashable**
- Prompt: "Why do keys in Python dictionaries have to be hashable?"
- Coach: The key idea: dictionaries look up keys by hash, so a key needs a stable hash value. Immutable types (strings, integers, tuples) are hashable; mutable types (lists, dictionaries) are not. Connect to the reading's hash table section, where the list-as-key attempt raises `TypeError: cannot use 'list' as a dict key (unhashable type: 'list')`.

**VA 2: Sets from lists**
- Prompt: "How do I make a Python set from a list of strings and check whether a string is an element of the set?"
- Coach: `word_set = set(word_list)` and `word in word_set`. Connect to the reading's section that stores words as dictionary keys for an efficient `in` check — a set does the same job directly.

### Exercise 1: value_counts with get
File: `exercises/ex01_value_counts_get.py`. Guide the learner to replace the if statement with a single assignment built with `get(letter, 0)` (the exact line is in the Reference Solutions). Note the doctest expects keys in first-seen order (same as the reading's value_counts).

### Exercise 2: Words with no repeated letters
File: `exercises/ex02_has_duplicates.py`. Guide toward two approaches: sort then compare adjacent elements, or track seen elements in a dict/set. Capstone: the reading's loop finds words longer than 12 letters with no repeats — compare with the `unpredictably` guess.

### Exercise 3: Find repeats
File: `exercises/ex03_find_repeats.py`. Guide toward looping over the dictionary's items and collecting keys whose count is greater than 1. The reading's two test examples (banana counters, [1,2,3,2,1] counters) are the doctests in the file.

### Exercise 4: Add counters
File: `exercises/ex04_add_counters.py`. Guide toward starting with a copy of one counter, then adding the other's counts with `get(key, 0)`. The reading's brontosaurus/apatosaurus pair is the natural test case. Encourage asking the coding assistant for alternative solutions once one works.

### Exercise 5: Interlocking words
File: `exercises/ex05_is_interlocking.py`. Remind them of the slice syntax from the reading: `word[0::2]` and `word[1::2]` are the two candidate words; check both are in `word_dict`. The reading's loop (len >= 8) is the capstone — have them run it and look at the output.

## Common Pitfalls

- **KeyError on missing key**: `d['missing']` raises KeyError. Use `d.get('missing', default)` instead.
- **`dict.get()` default**: `d.get(key)` returns `None` if key missing; `d.get(key, 0)` returns `0`.
- **Dictionary order**: Since Python 3.7+, dicts maintain insertion order. Before that, order was arbitrary. Note this for learners reading older tutorials.
- **Modifying dict during iteration**: Adding/removing keys while iterating over a dict raises RuntimeError. Guide toward iterating over a copy or building a new dict.
- **`TypeError` message varies by version**: The list-as-key transcript in the reading shows the Python 3.11+ wording (`cannot use 'list' as a dict key (unhashable type: 'list')`); older Pythons print just `unhashable type: 'list'`.
- **`==` on dicts**: Two dicts are equal if they have the same key-value pairs, regardless of insertion order.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (tuples, classes, file I/O, sets), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

> **Agent-only reference.** Check learner work against these; NEVER show or paste them to the learner. Scaffold doctests are the executable spec. Keep in sync with the scaffolds.

Extracted from the chapter's former `demo_dictionaries.py` script. None of these solutions depends on the demo's helper functions (`reverse_word`, `value_counts`, `is_palindrome`, `fibonacci_memo`), so no helpers are included.

### Exercise 1: `value_counts_get` (`exercises/ex01_value_counts_get.py`)

```python
def value_counts_get(string: str) -> dict[str, int]:
    """Count using the dict.get method (more concise version).

    >>> value_counts_get('brontosaurus')
    {'b': 1, 'r': 2, 'o': 2, 'n': 1, 't': 1, 's': 2, 'a': 1, 'u': 2}
    >>> value_counts_get('a')
    {'a': 1}
    """
    counter: dict[str, int] = {}
    for letter in string:
        counter[letter] = counter.get(letter, 0) + 1
    return counter
```

### Exercise 2: `has_duplicates` (`exercises/ex02_has_duplicates.py`)

```python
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
```

Capstone: the reading's loop finds words longer than 12 letters with no repeated letters (compare with the `unpredictably` guess).

### Exercise 3: `find_repeats` (`exercises/ex03_find_repeats.py`)

```python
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
```

### Exercise 4: `add_counters` (`exercises/ex04_add_counters.py`)

```python
def add_counters(counter1: dict, counter2: dict) -> dict:
    """Add two counter dictionaries together.

    Returns a new dictionary with combined counts.

    >>> add_counters({'a': 1, 'b': 2}, {'b': 3, 'c': 1})
    {'a': 1, 'b': 5, 'c': 1}
    >>> add_counters({'a': 1}, {'a': 2})
    {'a': 3}
    """
    result = dict(counter1)
    for key in counter2:
        result[key] = result.get(key, 0) + counter2[key]
    return result
```

### Exercise 5: `is_interlocking` (`exercises/ex05_is_interlocking.py`)

```python
def is_interlocking(word: str, word_set: dict[str, int]) -> bool:
    """Return True if word can be split into two words from word_set
    by taking alternating letters.

    >>> is_interlocking('schooled', {'shoe': 1, 'cold': 1})
    True
    >>> is_interlocking('hello', {'hlo': 1, 'el': 1})
    True
    >>> is_interlocking('schooled', {'shoe': 1})
    False
    """
    first = word[0::2]
    second = word[1::2]
    return first in word_set and second in word_set
```

Capstone: the reading's loop (len >= 8, using the chapter's `word_dict`) prints the interlocking words in the word list.
