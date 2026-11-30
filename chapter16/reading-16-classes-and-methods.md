# Chapter 16: Classes and Methods

**In this chapter:** [Defining methods](#defining-methods)
· [Another method](#another-method) · [Static methods](#static-methods)
· [Comparing Time objects](#comparing-time-objects)
· [The `__str__` method](#the-__str__-method)
· [The `__init__` method](#the-__init__-method)
· [Operator overloading](#operator-overloading) · [Debugging](#debugging)
· [Complete Time class](#complete-time-class) · [Glossary](#glossary)
· [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

Python is an **object-oriented language** — that is, it provides features that support [object-oriented programming](../chapter15/reading-15-classes-and-functions.md), which has these defining characteristics:

- Most of the computation is expressed in terms of operations on objects.
- Objects often represent things in the real world, and methods often correspond to the ways things in the real world interact.
- Programs include class and method definitions.

For example, in the previous chapter we defined a `Time` class that corresponds to the way people record the time of day, and we defined functions that correspond to the kinds of things people do with times.
But there was no explicit connection between the definition of the `Time` class and the function definitions that follow.
We can make the connection explicit by rewriting a function as a [**method**](../chapter08/reading-08-iteration-and-search.md), which is defined inside a class definition.

## Defining methods

In the previous chapter we defined a class named `Time` and wrote a function named `print_time` that displays a time of day.

```python
class Time:
    """Represents the time of day."""

def print_time(time: Time) -> None:
    s = f'{time.hour:02d}:{time.minute:02d}:{time.second:02d}'
    print(s)
```

To make `print_time` a method, all we have to do is move the function definition inside the class definition.
At the same time, we'll change the name of the parameter from `time` to `self`.
This change is not necessary, but it is conventional for the first parameter of a method to be named `self`.

```python
class Time:
    """Represents the time of day."""

    def print_time(self) -> None:
        s = f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
        print(s)
```

**Following along.** The listings for the rest of this chapter show one method at a time inside `class Time:`, with a comment standing in for the methods you already have. Add each new method to your own copy of the class and run the file — that is how the transcripts in this chapter were produced. Two reasons to keep the class in a file rather than the REPL: typing a bare `def` into the REPL does not attach it to a class, and typing a partial `class Time:` into the REPL replaces the class you had, methods and all.

We still need a way to create `Time` objects.
Here's the `make_time` function from the previous chapter.

```python
def make_time(hour: int, minute: int, second: int) -> Time:
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time
```

And here's a `Time` instance.

```python
start = make_time(9, 40, 0)
```

Now there are two ways to call `print_time`.
The first (and less common) way is to use function syntax.

```text
>>> Time.print_time(start)
09:40:00
```

In this version, `Time` is the name of the class, `print_time` is the name of the method, and `start` is passed as a parameter.
The second (and more idiomatic) way is to use method syntax:

```text
>>> start.print_time()
09:40:00
```

In this version, `start` is the object the method is invoked on, which is called the **receiver**, based on the analogy that invoking a method is like sending a message to an object.

Regardless of the syntax, the behavior of the method is the same.
The receiver is assigned to the first parameter, so inside the method, `self` refers to the same object as `start`.

## Another method

Here's the `time_to_int` function from the previous chapter.

```python
def time_to_int(time: Time) -> int:
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds
```

And here's a version rewritten as a method:

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def time_to_int(self) -> int:
        minutes = self.hour * 60 + self.minute
        seconds = minutes * 60 + self.second
        return seconds
```

As in the previous example, the method definition is indented and the name of the parameter is `self`.
Other than that, the method is identical to the function.
Here's how we invoke it.

```text
>>> start = make_time(9, 40, 0)
>>> start.time_to_int()
34800
```

It is common to say that we "call" a function and "invoke" a method, but they mean the same thing.

## Static methods

As another example, let's consider the `int_to_time` function.
Here's the version from the previous chapter.

```python
def int_to_time(seconds: int) -> Time:
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)
```

This function takes `seconds` as a parameter and returns a new `Time` object.
If we transform it into a method of the `Time` class, we have to invoke it on a `Time` object.
But if we're trying to create a new `Time` object, what are we supposed to invoke it on?

We can solve this chicken-and-egg problem using a **static method**, which is a method that does not require an instance of the class to be invoked.
Here's how we rewrite this function as a static method.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    @staticmethod
    def int_to_time(seconds: int) -> Time:
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return make_time(hour, minute, second)
```

Because it is a static method, it does not have `self` as a parameter.
To invoke it, we use `Time`, which is the class object.

```python
start = Time.int_to_time(34800)
```

The result is a new object that represents 9:40.

```text
>>> start.print_time()
09:40:00
```

Now that we have `Time.int_to_time`, we can use it to write `add_time` as a method.
Here's the function from the previous chapter.

```python
def add_time(time: Time, hours: int, minutes: int, seconds: int) -> Time:
    duration = make_time(hours, minutes, seconds)
    seconds = time_to_int(time) + time_to_int(duration)
    return int_to_time(seconds)
```

And here's a version rewritten as a method.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def add_time(self, hours: int, minutes: int, seconds: int) -> Time:
        duration = make_time(hours, minutes, seconds)
        seconds = Time.time_to_int(self) + Time.time_to_int(duration)
        return Time.int_to_time(seconds)
```

`add_time` has `self` as a parameter because it is not a static method.
It is an ordinary method — also called an **instance method**.
To invoke it, we need a `Time` instance.

```text
>>> end = start.add_time(1, 32, 0)
>>> end.print_time()
11:12:00
```

## Comparing Time objects

As one more example, let's write `is_after` as a method.
Here's the `is_after` function, which is a solution to an exercise in the previous chapter.
If you solved [Chapter 15](../chapter15/reading-15-classes-and-functions.md)'s Exercise 2, you already have this function — skip ahead to the method version below. Otherwise, use it as a reference and try the exercise before reading on.

```python
def is_after(t1: Time, t2: Time) -> bool:
    return time_to_int(t1) > time_to_int(t2)
```

And here it is as a method.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def is_after(self, other: Time) -> bool:
        return self.time_to_int() > other.time_to_int()
```

Because we're comparing two objects, and the first parameter is `self`, we'll call the second parameter `other`.
To use this method, we have to invoke it on one object and pass the other as an argument.

```text
>>> end.is_after(start)
True
```

One nice thing about this syntax is that it almost reads like a question, "`end` is after `start`?"

## The `__str__` method

When you write a method, you can choose almost any name you want.
However, some names have special meanings.
For example, if an object has a method named `__str__`, Python uses that method to convert the object to a string.
For example, here is a `__str__` method for a time object.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def __str__(self) -> str:
        s = f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
        return s
```

This method is similar to `print_time`, from the previous chapter, except that it returns the string rather than printing it.

You can invoke this method in the usual way.

```text
>>> end.__str__()
'11:12:00'
```

But Python can also invoke it for you.
If you use the built-in function `str` to convert a `Time` object to a string, Python uses the `__str__` method in the `Time` class.

```text
>>> str(end)
'11:12:00'
```

And it does the same if you print a `Time` object.

```text
>>> print(end)
11:12:00
```

Methods like `__str__` are called **special methods**.
You can identify them because their names begin and end with two underscores.

## The `__init__` method

The most special of the special methods is `__init__`, so-called because it initializes the attributes of a new object.
An `__init__` method for the `Time` class might look like this:

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        self.hour = hour
        self.minute = minute
        self.second = second
```

Now when we instantiate a `Time` object, Python invokes `__init__`, and passes along the arguments.
So we can create an object and initialize the attributes at the same time.

```text
>>> time = Time(9, 40, 0)
>>> print(time)
09:40:00
```

In this example, the parameters are optional, so if you call `Time` with no arguments, you get the default values.

```text
>>> time = Time()
>>> print(time)
00:00:00
```

If you provide one argument, it overrides `hour`:

```text
>>> time = Time(9)
>>> print(time)
09:00:00
```

If you provide two arguments, they override `hour` and `minute`.

```text
>>> time = Time(9, 45)
>>> print(time)
09:45:00
```

And if you provide three arguments, they override all three default values.

When I write a new class, I almost always start by writing `__init__`, which makes it easier to create objects, and `__str__`, which is useful for debugging.

## Operator overloading

By defining other special methods, you can specify the behavior of operators on programmer-defined types.
For example, if you define a method named `__add__` for the `Time` class, you can use the `+` operator on Time objects.

Here is an `__add__` method.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def __add__(self, other: Time) -> Time:
        seconds = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(seconds)
```

We can use it like this.

```text
>>> start = Time(9, 40, 0)
>>> duration = Time(1, 32, 0)
>>> end = start + duration
>>> print(end)
11:12:00
```

There is a lot happening when we run these three lines of code:

- When we instantiate a `Time` object, the `__init__` method is invoked.
- When we use the `+` operator with a `Time` object, its `__add__` method is invoked.
- And when we print a `Time` object, its `__str__` method is invoked.

Changing the behavior of an operator so that it works with programmer-defined types is called **operator overloading**.
For every operator, like `+`, there is a corresponding special method, like `__add__`.

## Debugging

A `Time` object is valid if the values of `minute` and `second` are between `0` and `60` — including `0` but not `60` — and if `hour` is nonnegative.
Also, `hour` and `minute` should be integer values, but we might allow `second` to have a fractional part.
(The `:02d` format specifiers used in the `__str__` methods in this chapter accept only integers, so supporting fractional seconds would take a small format change.)
Requirements like these are called **invariants** because they should always be true.
To put it a different way, if they are not true, something has gone wrong.

Writing code to check invariants can help detect errors and find their causes.
For example, you might have a method like `is_valid` that takes a `Time` object and returns `False` if it violates an invariant.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def is_valid(self) -> bool:
        if self.hour < 0 or self.minute < 0 or self.second < 0:
            return False
        if self.minute >= 60 or self.second >= 60:
            return False
        if not isinstance(self.hour, int):
            return False
        if not isinstance(self.minute, int):
            return False
        return True
```

Then, at the beginning of each method you can check the arguments to make sure they are valid.

```python
class Time:
    """Represents the time of day."""

    # ... the other Time methods from earlier in this chapter ...

    def is_after(self, other: Time) -> bool:
        assert self.is_valid(), 'self is not a valid Time'
        assert other.is_valid(), 'other is not a valid Time'
        return self.time_to_int() > other.time_to_int()
```

The `assert` statement evaluates the expression that follows.
If the result is `True`, it does nothing; if the result is `False`, it causes an `AssertionError`.
Here's an example.

```text
>>> duration = Time(minute=132)
>>> print(duration)
00:132:00
```

```text
>>> start.is_after(duration)
AssertionError: other is not a valid Time
```

`assert` statements are useful because they distinguish code that deals with normal conditions from code that checks for errors.

> **Note:** The `is_after` method above includes `assert` checks as an example of defensive programming. The version in the "Complete Time class" reference section (below) omits them for brevity. You can add `assert` guards to any method in your own code when you want to catch invalid state early.

## Complete Time class

For reference, here is the complete `Time` class with all the methods we have defined:

```python
class Time:
    """Represents the time of day."""

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        self.hour = hour
        self.minute = minute
        self.second = second

    def __str__(self) -> str:
        return f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'

    def print_time(self) -> None:
        s = f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'
        print(s)

    def time_to_int(self) -> int:
        minutes = self.hour * 60 + self.minute
        seconds = minutes * 60 + self.second
        return seconds

    def add_time(self, hours: int, minutes: int, seconds: int) -> Time:
        duration = Time(hours, minutes, seconds)
        seconds = Time.time_to_int(self) + Time.time_to_int(duration)
        return Time.int_to_time(seconds)

    def is_after(self, other: Time) -> bool:
        return self.time_to_int() > other.time_to_int()

    def __add__(self, other: Time) -> Time:
        seconds = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(seconds)

    def is_valid(self) -> bool:
        if self.hour < 0 or self.minute < 0 or self.second < 0:
            return False
        if self.minute >= 60 or self.second >= 60:
            return False
        if not isinstance(self.hour, int):
            return False
        if not isinstance(self.minute, int):
            return False
        return True

    @staticmethod
    def int_to_time(seconds: int) -> Time:
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return Time(hour, minute, second)
```

## Glossary

**object-oriented language:**
A language that provides features to support object-oriented programming, notably user-defined types.

**method:**
A function that is defined inside a class definition and is invoked on instances of that class. (first introduced in [Chapter 8](../chapter08/reading-08-iteration-and-search.md))

**receiver:**
The object a method is invoked on.

**static method:**
A method that can be invoked without an object as receiver.

**instance method:**
A method that must be invoked with an object as receiver.

**special method:**
A method that changes the way operators and some functions work with an object.

**operator overloading:**
The process of using special methods to change the way operators work with user-defined types.

**invariant:**
A condition that should always be true during the execution of a program.

## Code Exploration

The worked examples in [examples/](examples/) combine this chapter's concepts with earlier material, framed as a bakery's front of house. [`bakery_clock.py`](examples/bakery_clock.py) is the reading's `Time` class re-homed as a self-contained library — method definitions with `self`, both calling syntaxes, the static `int_to_time` factory, `__init__`, `__str__`, the `is_after` comparison method, and invariant debugging with `is_valid` and `assert`. [`till_totals.py`](examples/till_totals.py) applies the same special-method pattern to a new `Money` class, including operator overloading with `__add__` and the till's invariant (cents never reach 100). Run each with `python3 examples/<filename>`.

## Exercises

### Virtual assistant exercises

These short exercises are best done by talking to your coding assistant. Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about the concepts in this chapter precisely.

1. **Static vs. instance methods.** Ask about the difference between an instance method and a static method, and why static methods are called "static."
2. **Code transformation.** Ask the assistant to rewrite a standalone function — such as `subtract_time` from the previous chapter — as a method of the `Time` class, and discuss how the first parameter becomes `self` (and the `@staticmethod` decorator it may suggest).
3. **Decorators (optional exploration).** Ask what a decorator is in Python, and have it explain `@staticmethod`.

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: Date class with methods

In the previous chapter, a series of exercises asked you to write a `Date` class and several functions that work with `Date` objects.
Now let's practice rewriting those functions as methods.

1. Write a definition for a `Date` class that represents a date — that is, a year, month, and day of the month.

2. Write an `__init__` method that takes `year`, `month`, and `day` as parameters and assigns the parameters to attributes. Create an object that represents June 22, 1933.

3. Write a `__str__` method that uses an f-string to format the attributes and returns the result. If you test it with the `Date` you created, the result should be `1933-06-22`.

4. Write a method called `is_after` that takes two `Date` objects and returns `True` if the first comes after the second. Create a second object that represents September 17, 1933, and check whether it comes after the first object.

Hint: You might find it useful to write a method called `to_tuple` that returns a tuple that contains the attributes of a `Date` object in year-month-day order.

Open [`exercises/ex01_date_class_with_methods.py`](exercises/ex01_date_class_with_methods.py) and complete the class (the file's docstring includes the test examples as doctests).

### Exercise 2: `add_time` as a method

In the "Static methods" and "Operator overloading" sections of the reading, `add_time` was rewritten as a method and `__add__` made the `+` operator work on `Time` objects.
Now write them yourself from scratch.

1. Write an `add_time` method that takes `hours`, `minutes`, and `seconds` as parameters and returns a new `Time` representing the sum of `self` and that duration.

2. Write an `__add__` method so the `+` operator works on `Time` objects, returning the sum of the two times.

Open [`exercises/ex02_add_time_as_method.py`](exercises/ex02_add_time_as_method.py) and complete the class (the file includes working `Time` helpers from the reading, and its docstring includes the test examples as doctests).

---

← [Chapter 15: Classes and Functions](../chapter15/reading-15-classes-and-functions.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 17: Classes and Objects →](../chapter17/reading-17-classes-and-objects.md)

## Attribution

Adapted from Chapter 15 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
