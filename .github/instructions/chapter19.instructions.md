---
applyTo: "chapter19/**"
difficulty: Advanced
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 19: Python Extras** (Book Ch. 18)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Create** and **manipulate** sets using set operations (union, intersection, difference)
- **Use** `collections.Counter` for frequency counting and comparison
- **Apply** `collections.defaultdict` for automatic default values in dictionaries
- **Write** conditional expressions (`x if cond else y`) as compact alternatives to if/else
- **Use** list comprehensions and generator expressions for concise iteration
- **Apply** `any()` and `all()` for testing collections against conditions
- **Create** named tuples with `namedtuple` for lightweight data classes
- **Pack** keyword arguments with `**kwargs` for flexible function signatures
- **Write** unit tests with `unittest.TestCase` and run doctests with `doctest`

**Prerequisites:** Classes, inheritance, all core Python data structures (Chapters 10–18).

**Solution awareness:** Exercise solutions live only in the agent-only `## Reference Solutions` section at the end of this file (`uses_none`, `can_spell`, `PokerHand.partition`, `fibonacci`, `binomial_coeff`, and `Deck.__str__`). Do NOT provide these directly.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — set, counter, defaultdict, comprehension, generator, namedtuple, doctest, unittest
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Reference the worked examples in `chapter19/examples/`: `word_extras.py` (sets, `Counter`, `defaultdict`, comprehensions, and `any`/`all` over the chapter-local `words.txt`), `order_form.py` (namedtuples and `**kwargs` packing), `deck_fairness.py` (set and `Counter` statistics over a seeded card deal), and `test_word_extras.py` — the chapter's classic `unittest` suite (the Debugging-section pattern), run from the chapter19 folder with `python3 -m unittest discover -s examples -v`.
- The examples contain NO exercise solutions — the six solutions belong only in `## Reference Solutions` at the end of this file.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the `uses_none` exercise, guide toward set intersection.
- For the `can_spell` exercise, guide toward `Counter` comparison.
- For the `binomial_coeff` exercise, guide toward memoization with a dict.

## Chapter 19 Exercise Handling

### VA Exercises

**VA 1: Topic exploration**
Suggest the learner ask the assistant about any of:
- Set and Counter methods/operators
- List comprehensions vs generator expressions
- `namedtuple` vs classes
- Packing/unpacking keyword arguments
- `unittest` test discovery
- Common `unittest.TestCase` assertion methods
- Doctest vs unittest pros/cons

Coach: Pick 2-3 topics the learner finds interesting. Have the assistant explain, then try a small REPL experiment.

**VA 2: Understanding `unittest.main`**
- Prompt: Ask the assistant to explain how `unittest.main(argv=[''], verbosity=0, exit=False)` works.
- Coach: Discuss why these specific arguments are used (no sys.argv parsing, silent output, don't exit).

### Exercise 1: Set-based `uses_none`
File: `exercises/ex01_uses_none.py`. Guide toward set intersection — the word avoids the forbidden letters when the two sets share nothing. The loop-based version in the reading is the spec, not the answer.

### Exercise 2: `can_spell`
File: `exercises/ex02_can_spell.py`. Guide toward comparing letter COUNTS, not just presence — `Counter` is the natural tool (the file already imports it). The `beet` doctest (needs two E's) is the case a presence-only check gets wrong.

### Exercise 3: Partition with `defaultdict`
File: `exercises/ex03_partition.py` (includes working `Card`/`Deck`/`Hand` helpers). Guide toward a `defaultdict(Hand)` keyed by `card.suit` — no need to pre-create the four hands. The doctests build a seven-card hand by hand, so the result is deterministic; the reading's shuffled-deck test is the bigger check.

### Exercise 4: Fibonacci with conditional expressions
File: `exercises/ex04_fibonacci.py`. Guide toward nesting one conditional expression inside the other's `else` branch. The single `return` is the point — no `if` statements allowed.

### Exercise 5: Memoized binomial coefficient
File: `exercises/ex05_binomial_coeff.py`. Two parts: first rewrite the body with nested conditional expressions, then memoize as in Chapter 11 (a dict keyed on the `(n, k)` pair; the doctests accept either a module-level dict or a default-parameter dict). Warn that without memoization the recursive version recomputes the same values over and over.

### Exercise 6: Deck `__str__` with list comprehension
File: `exercises/ex06_deck_str.py` (includes working `Card`/`Deck` helpers — only `__str__` is the exercise). Guide toward `join` over a comprehension or generator expression that maps each card to `str(card)`; don't hand over the one-liner. The doctests print a two-card deck; the full 52-card deck is the bigger test.

## Common Pitfalls

- **Set operations on strings**: `set('abc') & set('bcd')` works because strings are iterable. Learners may try `set(['abc']) & set(['bcd'])` which gives empty set (comparing whole strings, not characters).
- **Counter subtraction**: `Counter(a) - Counter(b)` gives only positive counts. Use `+` for addition, `-` for removal of excess.
- **List comprehension side effects**: `[func(x) for x in items]` evaluates `func` for ALL items, even if only the result list is discarded. Use a loop if you don't need the list.
- **`any()`/`all()` short-circuiting**: `any()` stops at first True; `all()` stops at first False. This is useful for efficiency but can be surprising.
- **`defaultdict` key creation**: Accessing `d[key]` on a defaultdict creates the key automatically. Use `key in d` to check without creating.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (async/await, decorators, context managers, typing module in depth), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

Agent-only reference. Check learner work against these; NEVER show or paste them to the learner. Scaffold doctests are the executable spec. Keep in sync with the scaffolds.

### Exercise 1: Set-based `uses_none` (`exercises/ex01_uses_none.py`)

```python
def uses_none(word: str, forbidden: str) -> bool:
    return len(set(word) & set(forbidden)) == 0
```

Dependency: pure set operations — no imports needed; replaces the reading's `any()`-based version, which is the spec, not the answer.

### Exercise 2: `can_spell` (`exercises/ex02_can_spell.py`)

```python
def can_spell(letters: str, word: str) -> bool:
    letter_counts = Counter(letters.lower())
    word_counts = Counter(word.lower())
    for letter, count in word_counts.items():
        if letter_counts[letter] < count:
            return False
    return True
```

Dependency: `Counter` is already imported in the scaffold. A presence-only check fails the `beet` doctest (needs two E's).

### Exercise 3: Partition with `defaultdict` — `PokerHand.partition` (`exercises/ex03_partition.py`)

```python
    def partition(self) -> dict:
        hands = defaultdict(Hand)
        for card in self.cards:
            hands[card.suit].add_card(card)
        return dict(hands)
```

Dependency: builds on the reading's `Card`/`Deck`/`Hand` — the scaffold ships working helpers (including `Deck.shuffle`); `defaultdict` is already imported. The method goes inside the scaffold's `PokerHand` class, replacing the stub body only.

### Exercise 4: Fibonacci with conditional expressions (`exercises/ex04_fibonacci.py`)

```python
def fibonacci(n: int) -> int:
    return 0 if n == 0 else (1 if n == 1 else fibonacci(n - 1) + fibonacci(n - 2))
```

Dependency: pure function, no imports; single `return`, one conditional expression nested in the other's `else` branch.

### Exercise 5: Memoized binomial coefficient (`exercises/ex05_binomial_coeff.py`)

```python
def binomial_coeff(n: int, k: int, memo: dict | None = None) -> int:
    if memo is None:
        memo = {}
    key = (n, k)
    if key in memo:
        return memo[key]
    result = 1 if k == 0 else (0 if n == 0 else binomial_coeff(n - 1, k, memo) + binomial_coeff(n - 1, k - 1, memo))
    memo[key] = result
    return result
```

Dependency: the scaffold's signature is `(n, k)`; the default-parameter `memo` dict keeps the doctests working unchanged. A module-level `memo = {}` dict is an equally valid memoization, as the exercise allows.

### Exercise 6: Deck `__str__` with list comprehension — `Deck.__str__` (`exercises/ex06_deck_str.py`)

```python
    def __str__(self) -> str:
        return '\n'.join(str(card) for card in self.cards)
```

Dependency: replaces only the stub body of `__str__` in the scaffold's working `Deck` helper; the exercise allows a list comprehension or a generator expression, and they work identically.
