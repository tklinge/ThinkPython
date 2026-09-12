---
applyTo: "chapter07/**"
difficulty: Intermediate
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 7: Return Values** (Book Ch. 6)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Differentiate** between fruitful functions (return a value) and void functions (return `None`)
- **Write** `return` statements with values and understand that code after `return` doesn't execute
- **Apply** incremental development: write a little, test a little, fix a little
- **Explain** stack diagrams for functions that return values
- **Use** `math` module functions (e.g. `math.sqrt`) in calculations
- **Apply** type annotations for return types (`-> float`, `-> None`)

**Prerequisites:** Functions, conditionals, recursion, boolean expressions (Chapters 4–6).

**Solution awareness:** The worked programs in `examples/` (`hero_map.py`, `recursive_math.py`, `leap_year.py`) are complete worked examples of the chapter's concepts — they do NOT contain any exercise solutions. Do not paste them as exercise answers; coach the learner with hints and let them write their own versions. Exercise solutions live in the `## Reference Solutions` section at the end of this file. Do NOT provide these directly — coach with hints.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — return value, fruitful function, void function, incremental development, stub
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Examples: `examples/hero_map.py` (pure functions with return values, boolean function, composition via `radius_for_area`), `examples/recursive_math.py` (recursion with return values, `isinstance` input validation), `examples/leap_year.py` (boolean functions, conditionals + `input()`).
- Check learner work against the `## Reference Solutions` section of this file — never show or paste them. The scaffold doctests are the executable spec.
- Do not rely on notebook-only magics.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the `hypot` exercise, do NOT let them use `math.hypot` — the point is incremental development with `math.sqrt`.
- For the `is_between` exercise, guide toward chained comparisons.
- For the `ackermann` exercise, do not hand over the function — have them translate the three cases of the definition one at a time.
- For the `is_power` exercise, nudge them to think about the base case (`a == 1`) before the recursive step.
- For the `gcd` exercise, point them at the observation in the reading ($gcd(a, b) = gcd(b, r)$); do not write the recursion for them.

## Chapter 7 Exercise Handling

### VA Exercises

**VA 1: Debugging return functions**
- Prompt: Ask a VA what's wrong with `absolute_value_wrong` from the reading (it returns `-x` if `x < 0` and `x` if `x > 0`). What happens when `x == 0`?
- Prompt: Ask a VA what's wrong with the `return 'This is dead code.'` at the end of `absolute_value_extra_return` from the reading.
- Prompt: Ask how to make the reading's `is_divisible` (an if/else with `return True` / `return False`) more idiomatic.
- Coach: The key ideas: every path through a function must return a value, code after a `return` is unreachable, and boolean functions can return the boolean expression directly (`return x % y == 0`).

**VA 2: Writing a distance function**
- Prompt: "Write a function that takes coordinates of two points and computes the distance between them."
- Coach: Compare the VA's version with the `distance` function developed in the reading's Incremental development section. Discuss the different approaches the VA might take.

### Exercise 1: Hypotenuse
File: `exercises/ex01_hypotenuse.py`. Guide the learner to start with a function that always returns `0` (incremental development), then build up to `math.sqrt(a * a + b * b)`. Remind them: do not use `math.hypot` — that is the point of the exercise. The function must return the value, not display it.

### Exercise 2: Is between
File: `exercises/ex02_is_between.py`. Guide the learner to write `is_between(x, y, z)` using chained comparisons: `x < y < z` or `z < y < x`. Note that "between" is strict — equal values return `False`.

### Exercise 3: Ackermann function
File: `exercises/ex03_ackermann.py`. Guide the learner to translate the three cases of the definition (in the reading) into three branches: the base case `m == 0`, then `n == 0`, then the recursive case. Have them test against the doctests in the file (`ackermann(3, 2)` should be 29). Then explore: what happens with `ackermann(5, 5)`? Have them add a print statement at the top of the function to watch the argument values.

### Exercise 4: Is power
File: `exercises/ex04_is_power.py`. Guide the learner to think about the base case first: what do `is_power(1, 17)` and similar examples tell them? Then the recursive step: if `a` is divisible by `b`, is `a // b` a power of `b`? The doctests include the tricky `a == 1` case.

### Exercise 5: Greatest common divisor
File: `exercises/ex05_gcd.py`. Point the learner at the reading's observation: $gcd(a, b) = gcd(b, r)$ where $r$ is the remainder of $a$ divided by $b$, with base case $gcd(a, 0) = a$. Have them write the two branches and test with `gcd(12, 8)` → 4.

## Common Pitfalls

- **Forgetting `return`**: `def hypot(a, b): math.sqrt(a * a + b * b)` — without `return`, the function returns `None`. This is the #1 issue.
- **`None` return value**: Learners expect void functions to "not return" — they return `None`. Show with `result = print('hello')` → `result` is `None`.
- **Code after `return`**: Statements after `return` never execute. This catches beginners off guard.
- **Math module import**: Forgetting `import math` before `math.sqrt`. The error is `NameError: name 'math' is not defined`.
- **Missing or wrong base case in recursion**: In `ackermann` and `gcd`, a missing or wrong base case causes `RecursionError`. In `is_power`, forgetting that `a == 1` is a base case gives wrong answers (or infinite recursion) for values like 1.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (strings, lists, file I/O), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

> **Agent-only reference.** Check learner work against these; NEVER show or paste them to the learner. The scaffold doctests are the executable spec — a correct solution must pass them. Keep in sync with the scaffolds.

### Exercise 1: Hypotenuse (`exercises/ex01_hypotenuse.py`)

```python
def hypot(a: float, b: float) -> float:
    """Return the length of the hypotenuse of a right triangle with legs a and b.

    >>> hypot(3.0, 4.0)
    5.0
    >>> hypot(5.0, 12.0)
    13.0
    """
    return math.sqrt(a * a + b * b)
```

Using `math.hypot(a, b)` would pass the doctests but defeats the exercise — incremental development with `math.sqrt` is the point.

### Exercise 2: Is between (`exercises/ex02_is_between.py`)

```python
def is_between(x: float, y: float, z: float) -> bool:
    """Return True if y is strictly between x and z (in either order).

    >>> is_between(1, 2, 3)
    True
    >>> is_between(3, 2, 1)
    True
    >>> is_between(1, 3, 2)
    False
    >>> is_between(2, 3, 1)
    False
    """
    return x < y < z or z < y < x
```

Strict betweenness: equal values return `False`.

### Exercise 3: Ackermann function (`exercises/ex03_ackermann.py`)

```python
def ackermann(m: int, n: int) -> int:
    """Return the value of the Ackermann function A(m, n).

    >>> ackermann(3, 2)
    29
    >>> ackermann(3, 3)
    61
    >>> ackermann(3, 4)
    125
    """
    if m == 0:
        return n + 1
    elif n == 0:
        return ackermann(m - 1, 1)
    else:
        return ackermann(m - 1, ackermann(m, n - 1))
```

The three branches are the three cases of the definition in the reading, in order. `ackermann(5, 5)` exceeds the recursion limit — that is expected.

### Exercise 4: Is power (`exercises/ex04_is_power.py`)

```python
def is_power(a: int, b: int) -> bool:
    """Return True if a is a power of b.

    >>> is_power(65536, 2)
    True
    >>> is_power(27, 3)
    True
    >>> is_power(24, 2)
    False
    >>> is_power(1, 17)
    True
    """
    if a == 1:
        return True
    elif a % b != 0:
        return False
    else:
        return is_power(a // b, b)
```

`a == 1` is the base case the exercise points at; without it, values like 1 (and other edge inputs) loop forever or come out wrong.

### Exercise 5: Greatest common divisor (`exercises/ex05_gcd.py`)

```python
def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b.

    >>> gcd(12, 8)
    4
    >>> gcd(13, 17)
    1
    """
    if b == 0:
        return a
    else:
        return gcd(b, a % b)
```
