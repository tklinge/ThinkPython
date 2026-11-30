---
applyTo: "chapter16/**"
difficulty: Advanced
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 16: Classes and Methods** (Book Ch. 15)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Define** methods inside classes using `self` as the first parameter
- **Explain** the `self` parameter and why it's required for instance methods
- **Apply** the `__init__` constructor to initialize object state
- **Implement** `__str__` for readable string representation
- **Differentiate** between methods (bound to objects) and functions (standalone)
- **Apply** operator overloading with `__add__`
- **Differentiate** between static methods (no `self`) and instance methods (`self` as first parameter)

**Prerequisites:** Classes and functions, object diagrams (Chapter 15).

**Solution awareness:** The `## Reference Solutions` section at the end of this file contains solutions to both exercises (the `Date` class suite and `Time.add_time`/`Time.__add__`). Do NOT provide these directly.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — method, self, constructor, operator overloading, interface, implementation
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Reference the `examples/` programs (`bakery_clock.py`, `till_totals.py`) for the reading's `Time` class with its methods and for the special-method pattern on a new class; the exercise solutions are in the `## Reference Solutions` section at the end of this file.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For the Date class exercise, build incrementally: class definition → `__init__` → `__str__` → `is_after`. Remind them that the first argument to a method call is implicit: `birthday1.is_after(birthday2)` passes `birthday1` as `self` and only `birthday2` explicitly. The `to_tuple` hint makes `is_after` a one-liner.

## Chapter 16 Exercise Handling

### VA Exercises

**VA 1: Static vs instance methods**
- Prompt: "What's the difference between an instance method and a static method?"
- Prompt: "Why are static methods called static?"
- Coach: Instance methods receive `self` (the object); static methods don't. Static methods are utility functions that belong to the class namespace.

**VA 2: Code transformation — function to method**
- Paste into the VA: `def subtract_time(t1: Time, t2: Time) -> int: return time_to_int(t1) - time_to_int(t2)`
- Ask: "Rewrite this function as a method of the `Time` class."
- Coach: Discuss how the first parameter becomes `self`. Note the `@staticmethod` decorator the VA may suggest.

**VA 3: Decorators (optional exploration)**
- Prompt: "What is a decorator in Python? Explain `@staticmethod`."
- Coach: Brief intro — decorators modify functions/methods. `@staticmethod` marks a method as not requiring `self`.

### Exercise 1: Date class with methods
File: `exercises/ex01_date_class_with_methods.py`. Four subtasks in order: `Date` class definition, `__init__(year, month, day)`, `__str__` (must print `1933-06-22`), and the `is_after` method. The `to_tuple` hint makes `is_after` a one-liner. Capstone: the doctests in the file's docstring (the reading's birthday1/birthday2 examples).

### Exercise 2: `add_time` as a method
File: `exercises/ex02_add_time_as_method.py`. Two subtasks on the provided `Time` helpers: `add_time(self, hours, minutes, seconds)` (new Time = self plus the duration — suggest the `time_to_int`/`int_to_time` round trip) and `__add__(self, other)` (the `+` overload; note that `__add__` can delegate to the same total-seconds logic). Capstone: the doctests in the file's docstring (the reading's `11:12:00` examples).

## Common Pitfalls

- **Forgetting `self`**: `def __init__(hour, minute)` instead of `def __init__(self, hour, minute)`. Python raises a confusing error about argument count.
- **Calling methods wrong**: `Time.__init__(t, 1, 2, 3)` instead of `t = Time(1, 2, 3)`. Guide toward the constructor pattern.
- **`__str__` return type**: Must return a string. Returning `None` (via `print()` inside `__str__`) causes issues.
- **Operator overloading syntax**: `__add__` maps to `+`, `__mul__` to `*`. The double underscore naming convention is non-obvious.
- **Static vs instance methods**: The chapter's "Static methods" section covers `@staticmethod` — static methods don't take `self`; use them for utility operations like `int_to_time` that don't need the object's state.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (inheritance, `super()`, properties, dataclasses), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

Agent-only reference. Check learner work against these; NEVER show or paste them to the learner. Scaffold doctests are the executable spec. Keep in sync with the scaffolds.

### Exercise 1: Date class with methods (`exercises/ex01_date_class_with_methods.py`)

The scaffold provides an empty `Date` class. Build in order: `__init__` → `__str__` → `to_tuple` (the hint) → `is_after` (depends on `to_tuple` — it becomes a one-liner tuple comparison, reusing Chapter 12's tuple ordering):

```python
class Date:
    """Represents a year, month, and day."""

    def __init__(self, year: int, month: int, day: int) -> None:
        self.year = year
        self.month = month
        self.day = day

    def __str__(self) -> str:
        return f'{self.year:04d}-{self.month:02d}-{self.day:02d}'

    def to_tuple(self) -> tuple[int, int, int]:
        return (self.year, self.month, self.day)

    def is_after(self, other: Date) -> bool:
        return self.to_tuple() > other.to_tuple()
```

Capstone: `print(birthday1)` shows `1933-06-22`; `birthday2.is_after(birthday1)` is `True` (strictly after — equal dates give `False`).

### Exercise 2: `add_time` as a method — `Time.add_time` and `Time.__add__` (`exercises/ex02_add_time_as_method.py`)

Builds on the scaffold's working `Time` helpers from the reading (`__init__`, `__str__`, `time_to_int`, static `int_to_time`); design-first total-seconds round trip. These must be added as indented methods inside the scaffold's `Time` class:

```python
    def add_time(self, hours: int, minutes: int, seconds: int) -> Time:
        """Return a new Time that is the sum of self and the given duration."""
        duration = Time(hours, minutes, seconds)
        total = self.time_to_int() + duration.time_to_int()
        return Time.int_to_time(total)

    def __add__(self, other: Time) -> Time:
        """Add two Time objects and return the sum as a new Time."""
        total = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(total)
```

`__add__` delegates to the same total-seconds logic. Capstone: `start.add_time(1, 32, 0)` and `start + Time(1, 32, 0)` both print `11:12:00`, with `start` unchanged (`09:40:00`).
