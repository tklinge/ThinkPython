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

**Solution awareness:** `countdown.py` and `draw_tree.py` contain complete examples. Do NOT provide these directly; guide learners to write their own versions.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — condition, boolean, recursion, base case, recursive case
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Scripts: `countdown.py`, `draw_tree.py` (turtle requires graphical environment).
- Do not rely on notebook-only magics.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the recursion exercises, guide learners to identify the base case first.

## Chapter 6 Exercise Handling

### VA Exercises

**VA 1: Uses of modulus**
**VA 2: Logical xor**
**VA 3: Converting conditionals**
**VA 4: Debugging recursion**

### Exercise 1: Modulus operator
File: `exercises/ex01_modulus_time.py`. Guide the learner to use `time()` with `//` and `%` to compute days since the Unix epoch and the current time of day. Remind them: 60 seconds/minute, 60 minutes/hour, 24 hours/day. Note that `time()` returns a float — use `int()`. The output depends on when the program runs, so verify by reasoning about the values rather than exact output.

### Exercise 2: Triangle test (is_triangle)
File: `exercises/ex02_is_triangle.py`. Guide the learner to write `is_triangle(a, b, c)` using the triangle inequality: if any side > sum of other two, print "No", else "Yes". Suggest using a chained conditional or a single boolean expression. Note the degenerate case (sum equals third side) — the doctests in the file cover it.

### Exercise 3: Stack diagram for recurse (recurse trace)
No exercise file — the trace and stack-diagram answer are in the reading. Guide the learner to trace `recurse(n, s)` on paper: each recursive call decrements `n` and adds `n` to `s`. For `recurse(3, 0)`, the calls are: (3,0) → (2,3) → (1,5) → (0,6) → prints 6. Ask them to draw a stack diagram showing frames.

### Exercise 4: Fractal tree (draw_tree)
No exercise file — this exploration uses the `draw_tree.py` demo. Guide the learner to read it and predict what it draws before running. Discuss how changing `angle` and `factor` affect the tree shape. The key insight: each recursive call draws a smaller branch at an angle, then turns back.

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
