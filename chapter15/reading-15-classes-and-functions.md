# Chapter 15: Classes and Functions

**In this chapter:** [Programmer-defined types](#programmer-defined-types)
· [Attributes](#attributes) · [Objects as return values](#objects-as-return-values)
· [Objects are mutable](#objects-are-mutable) · [Copying](#copying)
· [Pure functions](#pure-functions) · [Prototype and patch](#prototype-and-patch)
· [Design-first development](#design-first-development) · [Debugging](#debugging)
· [Glossary](#glossary) · [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

At this point you know how to use functions to organize code and how to use built-in types to organize data.
The next step is **object-oriented programming**, which uses programmer-defined types to organize both code and data.

Object-oriented programming is a big topic, so we will proceed gradually.
In this chapter, we'll start with code that is not idiomatic — that is, it is not the kind of code experienced programmers write — but it is a good place to start.
In the next two chapters, we will use additional features (like methods and operator overloading) to write more idiomatic code.

## Programmer-defined types

We have used many of Python's built-in types — now we will define a new type.
As a first example, we'll create a type called `Time` that represents a time of day.
A programmer-defined type is also called a **class**.
A class definition looks like this:

```python
class Time:
    """Represents a time of day."""
```

The header indicates that the new class is called `Time`.
The body is a docstring that explains what the class is for.
Defining a class creates a **class object**.

The class object is like a factory for creating objects.
To create a `Time` object, you call `Time` as if it were a function.

```text
>>> lunch = Time()
```

The result is a new object whose type is `__main__.Time`, where `__main__` is the name of the module where `Time` is defined.

```text
>>> type(lunch)
<class '__main__.Time'>
```

When you print an object, Python tells you what type it is and where it is stored in memory (the prefix `0x` means that the following number is in hexadecimal).

```text
>>> print(lunch)
<__main__.Time object at 0x...>
```

Creating a new object is called **instantiation**, and the object is an **instance** of the class.

## Attributes

An object can contain variables, which are called [**attributes**](../chapter10/reading-10-lists.md) and pronounced with the emphasis on the first syllable, like "AT-trib-ute", rather than the second syllable, like "a-TRIB-ute".
We can create attributes using dot notation.

```text
>>> lunch.hour = 11
>>> lunch.minute = 59
>>> lunch.second = 1
```

This example creates attributes called `hour`, `minute`, and `second`, which contain the hours, minutes, and seconds of the time `11:59:01`, which is lunch time as far as I am concerned.

The following diagram shows the state of `lunch` and its attributes after these assignments.

```mermaid
flowchart LR
    lunch["lunch"] --> t["Time"]
    t --> hour["hour"] --> h["11"]
    t --> minute["minute"] --> m["59"]
    t --> second["second"] --> s["1"]
```

The variable `lunch` refers to a `Time` object, which contains three attributes.
Each attribute refers to an integer.
A state diagram like this — which shows an object and its attributes — is called an **object diagram**.

You can read the value of an attribute using the dot operator.

```text
>>> lunch.hour
11
```

You can use an attribute as part of any expression.

```text
>>> total_minutes = lunch.hour * 60 + lunch.minute
>>> total_minutes
719
```

And you can use the dot operator in an expression in an f-string.

```text
>>> f'{lunch.hour}:{lunch.minute}:{lunch.second}'
'11:59:1'
```

But notice that the previous example is not in the standard format.
To fix it, we have to print the `minute` and `second` attributes with a leading zero.
We can do that by extending the expressions in curly braces with a **format specifier**.
In the following example, the format specifiers indicate that `minute` and `second` should be displayed with at least two digits and a leading zero if needed.

```text
>>> f'{lunch.hour}:{lunch.minute:02d}:{lunch.second:02d}'
'11:59:01'
```

We'll use this f-string to write a function that displays the value of a `Time` object.
You can pass an object as an argument in the usual way.
For example, the following function takes a `Time` object as an argument.

```python
def print_time(time: Time) -> None:
    s = f'{time.hour:02d}:{time.minute:02d}:{time.second:02d}'
    print(s)
```

When we call it, we can pass `lunch` as an argument.

```text
>>> print_time(lunch)
11:59:01
```

## Objects as return values

Functions can return objects. For example, `make_time` takes parameters called `hour`, `minute`, and `second`, stores them as attributes in a `Time` object, and returns the new object.

```python
def make_time(hour: int, minute: int, second: int) -> Time:
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time
```

It might be surprising that the parameters have the same names as the attributes, but that's a common way to write a function like this.
Here's how we use `make_time` to create a `Time` object.

```text
>>> time = make_time(11, 59, 1)
>>> print_time(time)
11:59:01
```

## Objects are mutable

Suppose you are going to a screening of a movie, like *Monty Python and the Holy Grail*, which starts at `9:20 PM` and runs for `92` minutes, which is one hour `32` minutes.
What time will the movie end?

First, we'll create a `Time` object that represents the start time.

```text
>>> start = make_time(9, 20, 0)
>>> print_time(start)
09:20:00
```

To find the end time, we can modify the attributes of the `Time` object, adding the duration of the movie.

```text
>>> start.hour += 1
>>> start.minute += 32
>>> print_time(start)
10:52:00
```

The movie will be over at 10:52 PM.

Let's encapsulate this computation in a function and generalize it to take the duration of the movie in three parameters: `hours`, `minutes`, and `seconds`.

```python
def increment_time(time: Time, hours: int, minutes: int, seconds: int) -> None:
    time.hour += hours
    time.minute += minutes
    time.second += seconds
```

Here is an example that demonstrates the effect.

```text
>>> start = make_time(9, 20, 0)
>>> increment_time(start, 1, 32, 0)
>>> print_time(start)
10:52:00
```

The following stack diagram shows the state of the program just before `increment_time` modifies the object. Both `start` (in `__main__`) and `time` (in the `increment_time` frame) refer to the same `Time` object.

```mermaid
flowchart LR
    subgraph main["__main__"]
        start["start"]
    end
    subgraph inc["increment_time"]
        time["time"]
        hours["hours: 1"]
        minutes["minutes: 32"]
        seconds["seconds: 0"]
    end
    start --> obj["Time<br/>hour=9<br/>minute=20<br/>second=0"]
    time --> obj
```

Inside the function, `time` is an alias for `start`, so when `time` is modified, `start` changes.

This function works, but after it runs, we're left with a variable named `start` that refers to an object that represents the *end* time, and we no longer have an object that represents the start time.
It would be better to leave `start` unchanged and make a new object to represent the end time.
We can do that by copying `start` and modifying the copy.

## Copying

The `copy` module provides a function called `copy` that can duplicate any object.
We can import it like this.

```text
>>> from copy import copy
```

To see how it works, let's start with a new `Time` object that represents the start time of the movie.

```text
>>> start = make_time(9, 20, 0)
```

And make a copy.

```text
>>> end = copy(start)
```

Now `start` and `end` contain the same data.

```text
>>> print_time(start)
09:20:00
>>> print_time(end)
09:20:00
```

But the `is` operator confirms that they are not the same object.

```text
>>> start is end
False
```

The `copy` function creates a **shallow copy** — it duplicates the object, but if the object contains other objects, the copy and the original share those nested objects. For a `Time` object, this is not an issue because its attributes (`hour`, `minute`, `second`) are simple integer values. In [Chapter 17](../chapter17/reading-17-classes-and-objects.md), we'll see a case where shallow copying causes a problem and learn about **deep copying**, which duplicates nested objects as well.

Let's see what the `==` operator does.

```text
>>> start == end
False
```

You might expect `==` to yield `True` because the objects contain the same data.
But for programmer-defined classes, the default behavior of the `==` operator is the same as the `is` operator — it checks identity, not equivalence.

## Pure functions

We can use `copy` to write pure functions that don't modify their parameters.
For example, here's a function that takes a `Time` object and a duration in hours, minutes and seconds.
It makes a copy of the original object, uses `increment_time` to modify the copy, and returns it.

```python
def add_time(time: Time, hours: int, minutes: int, seconds: int) -> Time:
    total = copy(time)
    increment_time(total, hours, minutes, seconds)
    return total
```

Here's how we use it.

```text
>>> end = add_time(start, 1, 32, 0)
>>> print_time(end)
10:52:00
```

The return value is a new object representing the end time of the movie.
And we can confirm that `start` is unchanged.

```text
>>> print_time(start)
09:20:00
```

`add_time` is a **pure function** because it does not modify any of the objects passed to it as arguments and its only effect is to return a value.

Anything that can be done with impure functions can also be done with pure functions.
In fact, some programming languages only allow pure functions.
Programs that use pure functions might be less error-prone, but impure functions are sometimes convenient and can be more efficient.

In general, I suggest you write pure functions whenever it is reasonable and resort to impure functions only if there is a compelling advantage.
This approach might be called a **functional programming style**.

## Prototype and patch

In the previous example, `increment_time` and `add_time` seem to work, but if we try another example, we'll see that they are not quite correct.

Suppose you arrive at the theater and discover that the movie starts at `9:40`, not `9:20`.
Here's what happens when we compute the updated end time.

```text
>>> start = make_time(9, 40, 0)
>>> end = add_time(start, 1, 32, 0)
>>> print_time(end)
10:72:00
```

The result is not a valid time.
The problem is that `increment_time` does not deal with cases where the number of seconds or minutes adds up to more than `60`.

Here's an improved version that checks whether `second` exceeds or equals `60` — if so, it increments `minute` — then checks whether `minute` exceeds or equals `60` — if so, it increments `hour`.

```python
def increment_time(time: Time, hours: int, minutes: int, seconds: int) -> None:
    time.hour += hours
    time.minute += minutes
    time.second += seconds

    if time.second >= 60:
        time.second -= 60
        time.minute += 1

    if time.minute >= 60:
        time.minute -= 60
        time.hour += 1
```

Fixing `increment_time` also fixes `add_time`, which uses it.
So now the previous example works correctly.

```text
>>> end = add_time(start, 1, 32, 0)
>>> print_time(end)
11:12:00
```

But this function is still not correct, because the arguments might be bigger than `60`.
For example, suppose we are given the run time as `92` minutes, rather than `1` hours and `32` minutes.
We might call `add_time` like this.

```text
>>> end = add_time(start, 0, 92, 0)
>>> print_time(end)
10:72:00
```

The result is not a valid time.
So let's try a different approach, using the `divmod` function.
We'll make a copy of `start` and modify it by incrementing the `minute` attribute.

```text
>>> end = copy(start)
>>> end.minute = start.minute + 92
>>> end.minute
132
```

Now `minute` is `132`, which is `2` hours and `12` minutes.
We can use `divmod` to divide by `60` and return the number of whole hours and the number of minutes left over.

```text
>>> carry, end.minute = divmod(end.minute, 60)
>>> carry, end.minute
(2, 12)
```

Now `minute` is correct, and we can add the hours to `hour`.

```text
>>> end.hour += carry
>>> print_time(end)
11:12:00
```

The result is a valid time.
We can do the same thing with `hour` and `second`, and encapsulate the whole process in a function.

```python
def increment_time(time: Time, hours: int, minutes: int, seconds: int) -> None:
    time.hour += hours
    time.minute += minutes
    time.second += seconds

    carry, time.second = divmod(time.second, 60)
    carry, time.minute = divmod(time.minute + carry, 60)
    carry, time.hour = divmod(time.hour + carry, 24)
```

With this version of `increment_time`, `add_time` works correctly, even if the arguments exceed `60`.

```text
>>> end = add_time(start, 0, 90, 120)
>>> print_time(end)
11:12:00
```

This section demonstrates a program development plan I call **prototype and patch**.
We started with a simple prototype that worked correctly for the first example.
Then we tested it with more difficult examples — when we found an error, we modified the program to fix it, like putting a patch on a tire with a puncture.

This approach can be effective, especially if you don't yet have a deep understanding of the problem.
But incremental corrections can generate code that is unnecessarily complicated — since it deals with many special cases — and unreliable — since it is hard to know if you have found all the errors.

## Design-first development

An alternative plan is **design-first development**, which involves more planning before prototyping. In a design-first process, sometimes a high-level insight into the problem makes the programming much easier.

In this case, the insight is that we can think of a `Time` object as a three-digit number in base 60 — also known as sexagesimal.
The `second` attribute is the "ones column", the `minute` attribute is the "sixties column",
and the `hour` attribute is the "thirty-six hundreds column".
When we wrote `increment_time`, we were effectively doing addition in base 60, which is why we had to carry from one column to the next.

This observation suggests another approach to the whole problem — we can convert `Time` objects to integers and take advantage of the fact that Python knows how to do integer arithmetic.

Here is a function that converts from a `Time` to an integer.

```python
def time_to_int(time: Time) -> int:
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds
```

The result is the number of seconds since the beginning of the day.
For example, `01:01:01` is `1` hour, `1` minute and `1` second from the beginning of the day, which is the sum of `3600` seconds, `60` seconds, and `1` second.

```text
>>> time = make_time(1, 1, 1)
>>> print_time(time)
01:01:01
>>> time_to_int(time)
3661
```

And here's a function that goes in the other direction — converting an integer to a `Time` object — using the `divmod` function.

```python
def int_to_time(seconds: int) -> Time:
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)
```

We can test it by converting the previous example back to a `Time`.

```text
>>> time = int_to_time(3661)
>>> print_time(time)
01:01:01
```

Using these functions, we can write a more concise version of `add_time`.

```python
def add_time(time: Time, hours: int, minutes: int, seconds: int) -> Time:
    duration = make_time(hours, minutes, seconds)
    seconds = time_to_int(time) + time_to_int(duration)
    return int_to_time(seconds)
```

The first line converts the arguments to a `Time` object called `duration`.
The second line converts `time` and `duration` to seconds and adds them.
The third line converts the sum to a `Time` object and returns it.

Here's how it works.

```text
>>> start = make_time(9, 40, 0)
>>> end = add_time(start, 1, 32, 0)
>>> print_time(end)
11:12:00
```

In some ways, converting from base 60 to base 10 and back is harder than
just dealing with times. Base conversion is more abstract; our intuition
for dealing with time values is better.

But if we have the insight to treat times as base 60 numbers — and invest the effort to write the conversion functions `time_to_int` and `int_to_time` — we get a program that is shorter, easier to read and debug, and more reliable.

It is also easier to add features later. For example, imagine subtracting two `Time` objects to find the duration between them.
The naive approach is to implement subtraction with borrowing.
Using the conversion functions is easier and more likely to be correct.

Ironically, sometimes making a problem harder — or more general — makes it easier, because there are fewer special cases and fewer opportunities for error.

## Debugging

Python provides several built-in functions that are useful for testing and debugging programs that work with objects.
For example, if you are not sure what type an object is, you can ask.

```text
>>> type(start)
<class '__main__.Time'>
```

You can also use `isinstance` to check whether an object is an instance of a particular class.

```text
>>> isinstance(end, Time)
True
```

If you are not sure whether an object has a particular attribute, you
can use the built-in function `hasattr`.

```text
>>> hasattr(start, 'hour')
True
```

To get all of the attributes, and their values, in a dictionary, you can use `vars`.

```text
>>> vars(start)
{'hour': 9, 'minute': 40, 'second': 0}
```

## Glossary

**object-oriented programming:**
A style of programming that uses objects to organize code and data.

**class:**
A programmer-defined type. A class definition creates a new class object.

**class object:**
An object that represents a class — it is the result of a class definition.

**instantiation:**
The process of creating an object that belongs to a class.

**instance:**
An object that belongs to a class.

**attribute:**
A variable associated with an object, also called an instance variable. (first introduced in [Chapter 10](../chapter10/reading-10-lists.md))

**object diagram:**
A graphical representation of an object, its attributes, and their values.

**format specifier:**
In an f-string, a format specifier determines how a value is converted to a string.

**pure function:**
A function that does not modify its parameters or have any effect other than returning a value. (first introduced in [Chapter 7](../chapter07/reading-07-return-values.md))

**functional programming style:**
A way of programming that uses pure functions whenever possible.

**prototype and patch:**
A way of developing programs by starting with a rough draft and gradually adding features and fixing bugs.

**design-first development:**
A way of developing programs with more careful planning than prototype and patch.

## Code Exploration

The worked examples in [examples/](examples/) combine this chapter's concepts with earlier material, framed as the night shift at a bus depot. [`depot_clocks.py`](examples/depot_clocks.py) is a small time-arithmetic library built on the chapter's `Time` class — `make_time`-style construction, `print_time` with f-string formatting, base-60 conversion to and from integers (Chapters 7 and 12 combined), a design-first pure `add_time`, a `check_time` validator that returns error strings, and the `describe_object` debugging helper. [`shared_probe.py`](examples/shared_probe.py) shows aliasing, `copy.copy` (shallow), and `deepcopy` on a class with a nested list attribute — two clerks, one bay's temperature probe — and [`fare_desk.py`](examples/fare_desk.py) pairs a pure and an impure function over one small class, with the impure one labelled as such in its docstring. Run each with `python3 examples/<filename>`.

## Exercises

### Virtual assistant exercises

These short exercises are best done by talking to your coding agent (the "VA"). Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about the concepts in this chapter precisely.

1. **OOP vocabulary.** Ask about class vs type, object vs instance, variable vs attribute, and pure vs impure functions. You'll likely see `__init__` methods — if they make sense to you, use them; otherwise, we'll cover them in upcoming chapters.
2. **f-string format specifiers.** Ask what format specifiers can be used in a Python f-string, and explore examples like `{x:.2f}`, `{x:>10}`, and `{name:^20}` in the REPL.
3. **`__init__` awareness.** If you get stuck in the exercises below, the assistant will likely suggest an `__init__` method. That's a special method we'll cover in the next chapter — for now, stick with `make_time`-style constructors.

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: subtract_time

Write a function called `subtract_time` that takes two `Time` objects and returns the interval between them in seconds — assuming that they are two times during the same day.

Open [`exercises/ex01_subtract_time.py`](exercises/ex01_subtract_time.py) and complete the function (the file includes the chapter's `Time`, `make_time`, and `time_to_int` helpers).

Hint: You can use `time_to_int` to convert each `Time` to seconds, then subtract.

### Exercise 2: is_after

Write a function called `is_after` that takes two `Time` objects and returns `True` if the first time is later in the day than the second, and `False` otherwise.

Open [`exercises/ex02_is_after.py`](exercises/ex02_is_after.py) and complete the function (the file includes the chapter's `Time`, `make_time`, and `time_to_int` helpers).

Hint: You can use `time_to_int` to convert each `Time` to a comparable integer.

### Exercise 3: Date class

Here's a definition for a `Date` class that represents a date — that is, a year, month, and day of the month.

1. Write a function called `make_date` that takes `year`, `month`, and `day` as parameters, makes a `Date` object, assigns the parameters to attributes, and returns the new object. Create an object that represents June 22, 1933.

2. Write a function called `print_date` that takes a `Date` object, uses an f-string to format the attributes, and prints the result. If you test it with the `Date` you created, the result should be `1933-06-22`.

3. Write a function called `is_after` that takes two `Date` objects as parameters and returns `True` if the first comes after the second. Create a second object that represents September 17, 1933, and check whether it comes after the first object.

Open [`exercises/ex03_date_class.py`](exercises/ex03_date_class.py) and complete the class and functions.

Hint: You might find it useful to write a function called `date_to_tuple` that takes a `Date` object and returns a tuple that contains its attributes in year, month, day order.

### Exercise 4: make_copy and add_seconds

1. Write a function called `make_copy` that takes a `Time` object and returns a copy of it — a different object with the same attribute values — using `copy.copy`.

2. Write a function called `add_seconds` that takes a `Time` object and an integer number of seconds and returns a new `Time` object that is that many seconds later. The original must not be modified. You may assume the result is fewer than 24 hours.

Open [`exercises/ex04_make_copy_add_seconds.py`](exercises/ex04_make_copy_add_seconds.py) and complete the functions (the file includes the chapter's `Time`, `make_time`, `time_to_int`, and `int_to_time` helpers, plus a `copy` import).

Hint: `add_seconds` is a one-liner if you convert to seconds with `time_to_int`, add, and convert back with `int_to_time`.

---

← [Chapter 14: Files and Databases](../chapter14/reading-14-files-and-databases.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 16: Classes and Methods →](../chapter16/reading-16-classes-and-methods.md)

## Attribution

Adapted from Chapter 14 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
