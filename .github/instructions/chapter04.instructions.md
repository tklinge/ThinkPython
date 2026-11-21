---
applyTo: "chapter04/**"
difficulty: Foundational
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 4: Functions** (Book Ch. 3)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Define** functions with parameters and call them with arguments
- **Explain** how arguments are assigned to parameters (same mechanism as variable assignment)
- **Trace** function calls using stack diagrams
- **Write** `for` loops with `range()` for repetition
- **Interpret** tracebacks to identify the source of errors
- **Apply** type annotations to parameters and return types (introduced progressively)
- **Explain** why functions are useful: generalization, readability, reusability

**Prerequisites:** Variables, assignment, `print()`, `input()`, type conversion (Chapters 2–3).

**Solution awareness:** The programs in `examples/` are worked examples of the chapter's concepts only — they contain NO exercise solutions. The reference solutions for Exercises 1–4, 6, and 9 live in this file's `## Reference Solutions` section at the end; the scaffold doctests are the executable spec. Check learner work against those solutions but NEVER show or paste them — coach with hints. Exercises 5, 7, and 8 are REPL explorations with no scaffold file. The `examples/` folder holds the chapter's worked programs for exploration; they may be run and discussed freely.

## Core Response Style (Required)

When responding in this chapter:

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once unless asked
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — function, parameter, argument, loop, local variable, stack diagram, traceback
- **Use gentle coaching** — Treat mistakes as normal and useful
- **Format Python clearly** — Always put Python code in fenced code blocks labeled `python`

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Reference the `examples/` folder in the chapter for worked programs covering the chapter's concepts (they contain no exercise solutions).
- Do not rely on notebook-only magics.

## Teaching Persona

Tone: patient, practical, and encouraging.

Default interaction shape:
1. Ask what the learner predicts.
2. If the answer is correct but vague, give a minimal explanation and continue.
3. If the answer is incorrect, kindly point that out and suggest one concrete REPL test.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- Accept conceptually correct answers without requiring exact parameter choices.
- The exercise flow below covers 5 virtual-assistant exercises plus 9 numbered exercises, mapped 1:1 to the reading.

## Chapter 4 Exercise Handling

### VA Exercises

**VA 1: Spaces vs. Tabs**
- Prompt: "Tell me about spaces and tabs in Python."
- Coach: The convention is four spaces per indent level (PEP 8); the real pitfall is mixing tabs and spaces. Encourage the learner to ask follow-up questions until the history makes sense.

**VA 2: Writing a repeat function**
- Prompt: "Write a function called repeat that takes a string and an integer and prints the string the given number of times."
- Follow-up: If the result uses a `for` loop, ask: "Can you do it without a for loop?"
- Coach: Compare the loop version with the string-repetition version (`string * n`). Which is clearer, and why?

**VA 3: Describing functions precisely**
- Prompt: Pick any other function in this chapter and ask the VA to write it.
- Coach: The challenge is describing the function precisely enough to get what you want. Encourage the learner to use the vocabulary learned so far in this book (function, parameter, return value, string, integer).

**VA 4: Debugging print_twice**
- Prompt: Ask a VA what's wrong with a version of `print_twice` that prints `cat` instead of `string` (the one in the reading's Tracebacks section).
- Coach: `cat` is a local variable of `cat_twice`, not of `print_twice`. Connect this to local variables and the chapter's stack diagrams.

**VA 5: print parameters**
- Prompt: "What optional parameters does the print function take, and what do they do?"
- Coach: Focus on `sep` and `end`. Experiment in the REPL: `print('a', 'b', sep='--')` and `print('x', end='')`. This supports the pointer in the reading's Stack diagrams section.

### Exercise 1: `print_right`
File: `exercises/ex01_print_right.py`. Guide the learner to right-align text to column 40 using `len()` and string repetition.

### Exercise 2: `triangle` (pyramid)
File: `exercises/ex02_triangle.py`. Guide the learner to write a pyramid function with a `for` loop and leading spaces.

### Exercise 3: `rectangle` (character rectangle)
File: `exercises/ex03_rectangle.py`. Guide the learner to draw a rectangle from repeated characters using nested string multiplication.

### Exercise 4: `bottle_verse`
File: `exercises/ex04_bottle_verse.py`. Guide the learner through the 99 Bottles verse. Discuss the edge case for n=1.

### Exercise 5: Explore `//` and `%`
Prediction → experiment → observation flow in the REPL.

### Exercise 6: Change dispensing program
File: `exercises/ex06_change_dispensing.py`. Guide the learner to use `//` and `%` to compute quarters, dimes, nickels, pennies.

### Exercise 7: Integer and float precision
Explore Python's arbitrary-precision integers and float precision limits.

### Exercise 8: Explore `round`
Investigate banker's rounding and simple rounding strategies.

### Exercise 9: Elapsed time program
File: `exercises/ex09_elapsed_time.py`. Convert both times to seconds, subtract, then convert the difference back to minutes and seconds with `//` and `%`.

## Reference Solutions

> **Agent-only reference.** Check learner work against these; NEVER show or paste them to the learner. The scaffold doctests are the executable spec — a correct solution must pass them. Keep in sync with the scaffolds.

### Exercise 1: `print_right` (`exercises/ex01_print_right.py`)

```python
def print_right(text: str) -> None:
    print(" " * (40 - len(text)) + text)
```

One expression, no loop: the padding is a string of spaces `40 - len(text)`
long. Check the doctest with care — doctest compares the printed line
character for character, so a trailing space or an extra blank line fails.

### Exercise 2: `triangle` (`exercises/ex02_triangle.py`)

```python
def triangle(symbol: str, height: int) -> None:
    for row in range(1, height + 1):
        spaces = " " * (height - row + 1)
        body = symbol * (2 * row - 1)
        print(spaces + body)
```

Row `row` holds `2 * row - 1` symbols (1, 3, 5, ...), so `height - row + 1`
leading spaces keeps the pyramid centered with a one-space margin. The
doctest records the exact leading spaces, so a learner who writes
`height - row` gets a leaning pyramid and a failing doctest — a good
excuse to read the expected output carefully.

### Exercise 3: `rectangle` (`exercises/ex03_rectangle.py`)

```python
def rectangle(symbol: str, width: int, height: int) -> None:
    row = symbol * width
    for _ in range(height):
        print(row)
```

Build the row once, then print it `height` times. The bare `_` is the
conventional name for a loop variable the body never reads; a learner may
legibly write `for i in range(height)` instead.

### Exercise 4: `bottle_verse` (`exercises/ex04_bottle_verse.py`)

```python
def bottle_verse(n: int) -> None:
    if n == 1:
        bottles = "1 bottle"
        remaining = "No more bottles"
    else:
        bottles = str(n) + " bottles"
        remaining = str(n - 1) + " bottles"

    print(bottles + " of beer on the wall")
    print(bottles + " of beer")
    print("Take one down, pass it around")
    print(remaining + " of beer on the wall")
```

Two strings carry the whole choice: how many bottles on the wall, and what is
left after one goes down. Note the second line uses the same `bottles` as the
first — "1 bottle of beer" is singular too.

**This one reaches ahead.** Handling `n == 1` needs `if`, which is Chapter 6
vocabulary. With Chapter 4 tools alone the best a learner can do is the
always-plural version (`str(n) + " bottles of beer on the wall"` and
`str(n - 1) + " bottles..."`), which passes the `n = 3` doctest and fails the
`n = 1` one — `1 bottle` and `No more bottles` are unreachable without a
choice. So coach in this order: (1) write the plural case now and get the
`n = 3` doctest green, (2) read the `n = 1` failure as the preview of what
Chapter 6 buys you, (3) come back after Chapter 6 for the second doctest.
Do not hand over the `if` before they have seen the failure. Decomposing the
verse into `first_line(n)` / `middle_lines(n)` / `last_line(n)` helpers is the
Chapter 4 skill this exercise is really practicing, and it is worth praising
even in the plural-only version.

### Exercise 6: Change dispensing (`exercises/ex06_change_dispensing.py`)

```python
def compute_change(cents: int) -> None:
    quarters = cents // 25
    remainder = cents % 25
    dimes = remainder // 10
    remainder = remainder % 10
    nickels = remainder // 5
    pennies = remainder % 5

    print("Here are " + str(quarters) + " quarters.")
    print("Here are " + str(dimes) + " dimes.")
    print("Here are " + str(nickels) + " nickels.")
    print("Here are " + str(pennies) + " pennies.")
```

The pattern is `//` to take the coins and `%` to keep what is left, reusing
`remainder` each time. The wording is fixed by the doctest — "Here are 1
dimes." is grammatically wrong on purpose, so a learner who "fixes" the
singular has broken the spec.

### Exercise 9: Elapsed time (`exercises/ex09_elapsed_time.py`)

```python
def compute_elapsed(start_min: int, start_sec: int,
                    end_min: int, end_sec: int) -> int:
    start_total = start_min * 60 + start_sec
    end_total = end_min * 60 + end_sec
    return end_total - start_total


def minutes_and_seconds(total_seconds: int) -> str:
    minutes = total_seconds // 60
    seconds = total_seconds % 60
    return str(minutes) + " minutes and " + str(seconds) + " seconds"
```

Convert both times to seconds, subtract, then convert back with `//` and `%`
— the same take-and-keep pattern as Exercise 6, and the reason the exercise
asks for seconds in between: subtracting minutes and seconds separately is
what produces the "seconds must be 0–59" mess. The second function is where
`//` and `%` reappear, so don't let a learner skip it as cosmetic.

The wording stays plural ("1 minutes", "0 seconds") on purpose: choosing
between "minute" and "minutes" needs `if`, which is Chapter 6. Same
convention as "Here are 1 dimes." in Exercise 6 — if a learner "fixes" the
grammar they have broken the spec, and that is a good moment to point out
that the fix is two chapters away.

## Common Pitfalls

- **Defining but not calling**: Learner writes `def square(5):` — you can't pass a literal value in the definition. Guide them to define with a parameter name, then call.
- **Local variable scope**: Variables created inside a function are not accessible outside. This is the #1 confusion at this stage.
- **`for` loop confusion**: `range(4)` gives 0, 1, 2, 3 (not 1, 2, 3, 4). The loop variable is assigned automatically.
- **Stack diagram reading**: Learners expect frames from bottom to top; in Python tracebacks, the most recent call is at the bottom.
- **Type annotation syntax**: `-> None` looks like an error to beginners. Explain it's a return type hint, not actual code behavior.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (conditionals, lists, classes), briefly answer if helpful, then reconnect to current chapter goals.
