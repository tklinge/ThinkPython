---
applyTo: "chapter06/**"
difficulty: Foundational
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 6: Conditionals and Recursion** (Book Ch. 5)

**Learning Outcomes.** By the end of this chapter, the learner will be
able to:
- **Write** `if`, `if-else`, and `if-elif-else` statements for branching logic
- **Evaluate** boolean expressions using comparison and logical operators (`==`, `!=`, `and`, `or`, `not`)
- **Define** recursive functions with a base case and recursive case
- **Trace** recursive calls using stack diagrams
- **Explain** the difference between `=` (assignment) and `==` (comparison)
- **Trace** recursive functions with multiple parameters (e.g., accumulator pattern)

**Prerequisites:** Functions, parameters, `for` loops, type annotations (Chapters 2–4).

**Solution awareness:** The worked programs in `examples/` (`rocket_launch.py`, `fractal_tree.py`, `guess_the_number.py`) are complete worked examples of the chapter's concepts — they do NOT contain any exercise solutions. Do not paste them as exercise answers; coach the learner with hints and let them write their own versions. Exercise solutions live in the `## Reference Solutions` section at the end of this file. Do NOT provide these directly — coach with hints.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — condition, boolean, recursion, base case, recursive case
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Examples: `examples/rocket_launch.py` (recursion), `examples/fractal_tree.py` (recursive turtle drawing; requires a graphical environment), `examples/guess_the_number.py` (conditionals + `input()`).
- Check learner work against the `## Reference Solutions` section of this file — never show or paste them. The scaffold doctests (Exercise 2) are the executable spec; the turtle/visual exercises (Exercise 5) are judged by what the window draws.
- Do not rely on notebook-only magics.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the recursion exercises, guide learners to identify the base case first.

## Chapter 6 Exercise Handling

### VA Exercises

**VA 1: Uses of modulus**
- Prompt: "What are some uses of the modulus operator?"
- Coach: A good answer covers divisibility testing (`x % y == 0`) and extracting right-most digits (`x % 10`). Connect to the chapter's clock arithmetic example.

**VA 2: Logical xor**
- Prompt: "What is the logical xor operation and how do I compute it in Python?"
- Coach: xor is true when exactly one operand is true. For booleans, `a != b` computes xor. Build the truth table in the REPL and compare with `and` and `or`.

**VA 3: Converting conditionals**
- Prompt: Using the nested conditional from the reading's Nested Conditionals section, ask: "Convert this statement to a chained conditional."
- Prompt: Using the nested `0 < x` / `x < 10` example from the reading, ask: "Rewrite this statement with a single conditional."
- Prompt: "Simplify this condition: `not x <= 0 and not x >= 10`" (it expresses the same positive-single-digit check)
- Coach: The third one simplifies to the chained comparison `0 < x < 10` — the form the chapter recommends. Have the learner verify each rewrite produces the same output.

**VA 4: Debugging recursion**
- Prompt: Ask a VA what's wrong with this function that counts down by two:

  ```python
  def countdown_by_two(n: int) -> None:
      if n == 0:
          print('Blastoff!')
      else:
          print(n)
          countdown_by_two(n-2)
  ```

- Coach: It works for even `n`. Ask what happens with an odd `n` (e.g., 5): the values go 5 → 3 → 1 → -1 → ... and never reach the base case, so this is infinite recursion. The fix is to check `n <= 0` instead of `n == 0`. Have the learner test the fix with both even and odd values.

### Exercise 1: Modulus operator
File: `exercises/ex01_modulus_time.py`. Guide the learner to use `time()` with `//` and `%` to compute days since the Unix epoch and the current time of day. Remind them: 60 seconds/minute, 60 minutes/hour, 24 hours/day. Note that `time()` returns a float — use `int()`. The output depends on when the program runs, so verify by reasoning about the values rather than exact output.

### Exercise 2: Triangle test (`is_triangle`)
File: `exercises/ex02_is_triangle.py`. Guide the learner to write `is_triangle(a, b, c)` using the triangle inequality: if any side > sum of other two, print "No", else "Yes". Suggest using a chained conditional or a single boolean expression. Note the degenerate case (sum equals third side) — the doctests in the file cover it.

### Exercise 3: Stack diagram for `recurse`
No exercise file — the trace and stack-diagram answer are in the reading. Guide the learner to trace `recurse(n, s)` on paper: each recursive call decrements `n` and adds `n` to `s`. For `recurse(3, 0)`, the calls are: (3,0) → (2,3) → (1,5) → (0,6) → prints 6. Ask them to draw a stack diagram showing frames.

### Exercise 4: Fractal tree (`fractal_tree`)
No exercise file — this exploration uses the `examples/fractal_tree.py` worked program. Guide the learner to read it and predict what it draws before running. Discuss how changing `angle` and `factor` affect the tree shape. The key insight: each recursive call draws a smaller branch at an angle, then turns back.

### Exercise 5: Koch curve
File: `exercises/ex05_koch.py`. Guide the learner to write `koch(x)` recursively: if x < 5, draw a straight line; otherwise draw 4 segments with turns (left 60°, right 120°, left 60°). Base case is critical.

### Exercise 6: Sierpinski triangle
File: `exercises/ex06_sierpinski.py` (paste target for the VA-generated program). Meta-exercise: Ask a VA for a Sierpiński triangle using `turtle`. Guide the learner to debug any issues and understand how the VA's code works.

## Common Pitfalls

- **`=` vs `==`**: The most common error. `if x = 5:` is a SyntaxError. Guide learners to read the error message.
- **Infinite recursion**: Forgetting the base case, or the base case never being reached. Show how to identify the pattern.
- **`and`/`or` precedence**: `not` binds tightest, then `and`, then `or`. Parentheses help.
- **Chain vs. nested conditionals**: `if x > 0 and x < 10` is clearer than nested `if`s. Guide toward chain conditionals when appropriate.
- **Boolean comparisons**: `if x == True:` works but `if x:` is more Pythonic. Introduce the latter gently.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (lists, dictionaries, file I/O), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

> **Agent-only reference.** Check learner work against these; NEVER show or paste them to the learner. The scaffold doctests are the executable spec where they exist. Keep in sync with the scaffolds.

### Exercise 1: Modulus operator (`exercises/ex01_modulus_time.py`)

No doctest (the output depends on when the program runs — judge by reasoning about the values). Reference body for `main`:

```python
def main() -> None:
    """Compute and print the number of days since January 1, 1970 and
    the current time of day in hours, minutes, and seconds.

    The output depends on when you run it, so this file has no doctest.
    """
    now = int(time())
    seconds_per_day = 24 * 60 * 60
    seconds_per_hour = 60 * 60
    seconds_per_minute = 60

    days = now // seconds_per_day
    seconds_today = now % seconds_per_day
    hours = seconds_today // seconds_per_hour
    minutes = (seconds_today % seconds_per_hour) // seconds_per_minute
    seconds = seconds_today % seconds_per_minute

    print("Days since January 1, 1970:", days)
    print("Time of day:", hours, "hours,", minutes, "minutes,", seconds, "seconds")
```

Any decomposition that correctly pairs `//` and `%` at the day/hour/minute/second levels is correct — accept equivalent orderings.

### Exercise 2: Triangle test (`is_triangle`) (`exercises/ex02_is_triangle.py`)

```python
def is_triangle(a: int, b: int, c: int) -> None:
    """Print "Yes" if sticks with the given lengths can form a triangle,
    otherwise print "No".

    >>> is_triangle(4, 5, 6)
    Yes
    >>> is_triangle(1, 2, 3)
    Yes
    >>> is_triangle(6, 2, 3)
    No
    >>> is_triangle(1, 1, 12)
    No
    """
    if a > b + c:
        print("No")
    elif b > a + c:
        print("No")
    elif c > a + b:
        print("No")
    else:
        print("Yes")
```

The chained conditional matches the exercise hint. A single boolean condition (`if a > b + c or b > a + c or c > a + b`) is equally correct. The doctests are the spec — verify learner code against them (note the degenerate case: `is_triangle(1, 2, 3)` prints `Yes`).

### Exercise 5: Koch curve (`exercises/ex05_koch.py`)

No doctest — the turtle window is the check (a Koch snowflake outline; the base-case lines stay straight). Reference body for `koch`:

```python
def koch(x: float) -> None:
    """Draw a Koch curve with the given length x."""
    if x < 5:
        forward(x)
    else:
        quarter = x / 3
        koch(quarter)
        left(60)
        koch(quarter)
        right(120)
        koch(quarter)
        left(60)
        koch(quarter)
```

The four segments turn left 60°, right 120°, left 60° between them. Common bugs: forgetting the base case (infinite recursion) or using the wrong turn angles.

(Exercises 3 and 4 have no exercise files — the answers are in the reading. Exercise 6 is a paste target for the learner's VA-generated program; there is no single canonical solution, so coach the learner on understanding and debugging the generated code.)
