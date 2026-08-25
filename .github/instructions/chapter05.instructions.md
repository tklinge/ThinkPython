---
applyTo: "chapter05/**"
difficulty: Foundational
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 5: Functions and Interfaces (Turtle Graphics)** (Book Ch. 4)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Explain** the concept of an interface (what a function does, not how it does it)
- **Compose** functions by calling one function from inside another
- **Apply** mathematical concepts (circumference, radius, angles) in code
- **Generalize** a solution by adding parameters (from specific to reusable)
- **Write** a program that produces a visual result using the `turtle` module

**Prerequisites:** Function definitions, parameters, `for` loops (Chapter 4).

**Solution awareness:** `examples/shapes_kit.py` and `examples/snail.py` are complete worked turtle programs (square/polygon/arc/circle generalizations and one composed shape). They contain no exercise solutions. Do not paste them into the learner's scaffold files; use them as reference for API style, and guide learners to write their own versions. Exercise solutions live in the `## Reference Solutions` section at the end of this file. Do NOT provide these directly — coach with hints.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one script to run and observe
- **Define vocabulary simply** — interface, composition, generalization, refactoring
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + Python scripts** (turtle requires a graphical environment).

- Scripts: `examples/shapes_kit.py`, `examples/snail.py`
- Check learner work against the `## Reference Solutions` section of this file — never show or paste them. These scaffolds are visual turtle programs with no doctests, so judge by what the window draws and whether the code uses the chapter's constructs.
- Turtle windows should be closed after running (click to close or use `exitonclick()`).
- On headless machines, turtle may not work — note this limitation.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- Accept conceptually correct answers without requiring exact parameter choices.

## Chapter 5 Exercise Handling

### Warm-up (optional, before Exercise 1)

Run `examples/shapes_kit.py` with the learner. Ask them to predict what happens if they change the side length or number of turns, then verify by running. You can also use it to practice generalizing `square` into `polygon(n, length)` and approximating circles with `arc` before starting the exercises.

### VA Exercises

**VA 1: Writing a spiral with the turtle module**
- Have the learner paste a sample `polygon` function and ask the VA to write a spiral.
- Example prompt to suggest: "The following program uses the Python turtle module to draw a polygon: [paste polygon]. Can you write a function that draws a spiral using the same module?"
- Coach: Discuss how the VA matched the API style. What happens if the code uses features not yet learned? Encourage the learner to experiment and debug.
- Key lesson: When asking a VA for code, provide examples of the API/style you want.

**VA 2: Function composition**
- Prompt: "What is function composition in Python? Give me a simple example."
- Coach: Connect the VA's answer to the chapter's examples (calling `polygon` inside another function).

### Exercise 1: Rectangle
File: `exercises/ex01_rectangle.py`. Guide the learner to draw the rectangle with `forward`/`left(90)` pairs. Ask what happens when the width equals the height (it becomes a square — connect to the chapter's `square` function).

### Exercise 2: Rhombus
File: `exercises/ex02_rhombus.py`. Coach the learner to discover which angle the turtle turns between sides (it is the exterior angle, not the interior angle itself). All four sides are equal.

### Exercise 3: Parallelogram
File: `exercises/ex03_parallelogram.py`. Guide the learner to write the general case first, then refactor `rectangle` and `rhombus` as special cases of `parallelogram` — this is the chapter's refactoring idea in action.

### Exercise 4: Pie chart
File: `exercises/ex04_pie_chart.py`. Guide the learner to design `triangle(radius, angle)` (two radii and an arc) and `draw_pie` (loops over segments). Key discussion: after drawing one segment, where is the turtle and which way is it facing? The file includes the chapter's `arc` helper.

### Exercise 5: Flower
File: `exercises/ex05_flower.py`. Guide the learner to build `petal(radius, angle)` from two `arc` calls, then loop petals in `flower`. Encourage experimentation with the parameters until the drawing resembles the example image. The file includes the chapter's `arc` helper.

### Exercise 6: Ask a Virtual Assistant

See VA Exercises above. Guide the learner through VA 1 (writing a spiral) as the primary interactive task.

### Capstone (optional, after Exercise 5)

Guide the learner to combine `polygon`, `arc`, and `circle` to draw an interesting shape of their own. Have them draw their own first; `examples/snail.py` shows one possibility if they get stuck.

## Common Pitfalls

- **Turtle doesn't move**: Forgetting `forward()` or `left()` calls. The turtle starts facing east at (0, 0).
- **Angle confusion**: `left(90)` turns the turtle left relative to its current heading, not to absolute coordinates.
- **Arc length calculation**: The circumference formula `2 * pi * radius` is easy to misapply. Guide learners through the math step by step.
- **Forgetting to close the window**: Turtle windows stay open. Remind learners to click to close or add `exitonclick()`.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (conditionals, lists, classes), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

> **Agent-only reference.** Check learner work against these; NEVER show or paste them to the learner. The Chapter 5 scaffolds are visual turtle programs with no doctests, so verify learner work by what the window draws and by whether it uses the chapter's constructs (forward/left/right, the given parameters, loops where natural). Keep in sync with the scaffolds.

### Exercise 1: Rectangle (`exercises/ex01_rectangle.py`)

```python
def rectangle(width: int, height: int) -> None:
    """Draw a rectangle with the given side lengths.

    width: length of the top and bottom sides
    height: length of the left and right sides
    """
    forward(width)
    left(90)
    forward(height)
    left(90)
    forward(width)
    left(90)
    forward(height)
    left(90)
```

The final `left(90)` restores the starting heading so another shape can be drawn after it; for a single rectangle it is optional.

### Exercise 2: Rhombus (`exercises/ex02_rhombus.py`)

```python
def rhombus(side: int, angle: float) -> None:
    """Draw a rhombus with the given side length and interior angle.

    side: length of each of the four sides
    angle: interior angle in degrees
    """
    forward(side)
    left(180 - angle)
    forward(side)
    left(angle)
    forward(side)
    left(180 - angle)
    forward(side)
```

The turtle turns the EXTERIOR angle, not the interior one: a rhombus's interior angles alternate `angle` and `180 - angle`, so the turns alternate in the same way. (Turning `180 - angle` after every side would not close into a rhombus — for the 60° example it traces a triangle, a useful check if the learner draws four equal turns.)

### Exercise 3: Parallelogram (`exercises/ex03_parallelogram.py`)

```python
def parallelogram(width: int, height: int, angle: float) -> None:
    """Draw a quadrilateral with parallel sides.

    width: length of one pair of parallel sides
    height: length of the other pair of parallel sides
    angle: interior angle between the sides in degrees
    """
    forward(width)
    left(180 - angle)
    forward(height)
    left(angle)
    forward(width)
    left(180 - angle)
    forward(height)


def rectangle(width: int, height: int) -> None:
    """Draw a rectangle by calling parallelogram."""
    parallelogram(width, height, 90)


def rhombus(side: int, angle: float) -> None:
    """Draw a rhombus by calling parallelogram."""
    parallelogram(side, side, angle)
```

`rectangle` is a parallelogram with a 90° angle; `rhombus` is one with equal sides. The turns must alternate `180 - angle` and `angle` (see Exercise 2) or the path will not close.

### Exercise 4: Pie chart (`exercises/ex04_pie_chart.py`)

```python
def triangle(radius: float, angle: float) -> None:
    """Draw one triangular pie segment with the given radius and angle.

    radius: distance from the center of the pie to its edge
    angle: angle of the segment in degrees
    """
    forward(radius)
    left(90)
    arc(radius, angle)
    left(90)
    forward(radius)
    left(180)


def draw_pie(radius: float, n_segments: int = 6) -> None:
    """Draw a pie chart made of triangular segments.

    radius: distance from the center of the pie to its edge
    n_segments: number of segments (the example has 6)
    """
    for i in range(n_segments):
        triangle(radius, 360 / n_segments)
```

One segment: radius out to the edge, `left(90)` to face along the circle (so `arc` follows the pie's edge), the arc, `left(90)` to face back along the radius, radius in to the center, and `left(180)` so the next segment starts from the next radial direction. Variants that lift the pen are fine if the drawing is correct.

### Exercise 5: Flower (`exercises/ex05_flower.py`)

```python
def petal(radius: float, angle: float) -> None:
    """Draw one petal of a flower using two arcs.

    radius: radius of the arcs that form the petal
    angle: angle of each arc in degrees
    """
    for i in range(2):
        arc(radius, angle)
        left(180 - angle / 2)


def flower(radius: float, angle: float, n_petals: int, turn: float = 60) -> None:
    """Draw a flower made of petals.

    radius: radius of the arcs that form each petal
    angle: angle of each arc in degrees
    n_petals: number of petals
    turn: angle to turn between petals, in degrees
    """
    for i in range(n_petals):
        petal(radius, angle)
        left(turn)
```

A petal is two arcs; after each arc the turtle turns `180 - angle/2` to line up for the return arc (or the closing direction). Encouraging experimentation with `radius`, `angle`, `n_petals`, and `turn` is the point of the exercise — accept drawings that resemble the reference image.
