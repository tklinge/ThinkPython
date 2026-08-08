# Chapter 5: Functions and Interfaces

This chapter introduces a module called `turtle`, which allows you to create simple drawings by giving instructions to an imaginary turtle.

We will use this module to write functions that draw squares, polygons, and circles — and to demonstrate **interface design**, which is a way of designing functions that work together.

> **Tip:** Open the Python REPL in VS Code now to follow along with the short examples. For the full turtle drawing scripts, run the provided `.py` files directly.

## The turtle module

Python comes with a built-in `turtle` module for simple graphics. Unlike the `jupyturtle` module used in the original Jupyter notebooks, the standard `turtle` module draws in a separate window.

To use the `turtle` module, import the functions you need:

```python
from turtle import forward, left, right, Turtle

turtle = Turtle()
forward(100)
```

This creates a **canvas** (a window on screen) with a turtle — a small triangular arrow representing its position and direction. `forward` moves the turtle a given distance in the direction it's facing, drawing a line along the way.

We'll use `forward`, `left`, `right`, `penup`, and `pendown` throughout this chapter.

## Drawing a square

Here's one way to make a square using a sequence of `forward` and `left` calls:

```python
from turtle import forward, left, Turtle

turtle = Turtle()

forward(50)
left(90)

forward(50)
left(90)

forward(50)
left(90)

forward(50)
left(90)
```

Because this program repeats the same pair of lines four times, we can do the same thing more concisely with a `for` loop:

```python
from turtle import forward, left, Turtle

turtle = Turtle()
for i in range(4):
    forward(50)
    left(90)
```

Before you go on, try modifying the program to make a rectangle instead of a square.

## Encapsulation and generalization

Let's take the square-drawing code from the previous section and put it in a function called `square`:

```python
def square() -> None:
    for i in range(4):
        forward(50)
        left(90)
```

Now we can call the function like this:

```python
from turtle import Turtle

turtle = Turtle()
square()
```

Wrapping a piece of code up in a function is called **encapsulation**. One of the benefits of encapsulation is that it attaches a name to the code, which serves as a kind of documentation. Another advantage is that if you re-use the code, it is more concise to call a function twice than to copy and paste the body.

In the current version, the size of the square is always `50`. If we want to draw squares with different sizes, we can take the length of the sides as a parameter:

```python
def square(length: int) -> None:
    for i in range(4):
        forward(length)
        left(90)
```

Now we can draw squares with different sizes:

```python
turtle = Turtle()
square(30)
square(60)
```

Adding a parameter to a function is called **generalization** because it makes the function more general: with the previous version, the square is always the same size; with this version it can be any size.

If we add another parameter, we can make it even more general. The following function draws regular polygons with a given number of sides:

```python
def polygon(n: int, length: float) -> None:
    angle = 360 / n
    for i in range(n):
        forward(length)
        left(angle)
```

In a regular polygon with `n` sides, the angle between adjacent sides is `360 / n` degrees.

The following example draws a 7-sided polygon with side length `30`:

```python
turtle = Turtle()
polygon(n=7, length=30)
```

When a function has more than a few numeric arguments, it is easy to forget what they are, or what order they should be in. It can be a good idea to include the names of the parameters in the argument list. These are called **keyword arguments** (not to be confused with Python keywords like `for` and `def`).

This use of the assignment operator, `=`, is a reminder about how arguments and parameters work — when you call a function, the arguments are assigned to the parameters.

## Approximating a circle

Now suppose we want to draw a circle. We can do that, approximately, by drawing a polygon with a large number of sides, so each side is small enough that it's hard to see. Here is a function that uses `polygon` to draw a 30-sided polygon that approximates a circle:

```python
import math

def circle(radius: float) -> None:
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)
```

`circle` takes the radius of the circle as a parameter. It computes `circumference`, which is the circumference of a circle with the given radius. `n` is the number of sides, so `circumference / n` is the length of each side.

This function might take a long time to run, because the turtle draws each segment one at a time. We can speed it up by calling `turtle.speed()` — higher values are faster, and `0` is the fastest possible. For example, `turtle.speed(0)` makes the turtle run at full speed.

A limitation of this solution is that `n` is a constant, which means that for very big circles, the sides are too long, and for small circles, we waste time drawing very short sides. One option is to generalize the function by taking `n` as a parameter. But let's keep it simple for now.

## Refactoring

Now let's write a more general version of `circle`, called `arc`, that takes a second parameter, `angle`, and draws an arc of a circle that spans the given angle. For example, if `angle` is `360` degrees, it draws a complete circle. If `angle` is `180` degrees, it draws a half circle.

To write `circle`, we were able to reuse `polygon`, because a many-sided polygon is a good approximation of a circle. But we can't use `polygon` to write `arc`.

Instead, we'll create the more general function, `polyline`:

```python
def polyline(n: int, length: float, angle: float) -> None:
    for i in range(n):
        forward(length)
        left(angle)
```

`polyline` takes as parameters the number of line segments to draw, `n`, the length of the segments, `length`, and the angle between them, `angle`.

Now we can rewrite `polygon` to use `polyline`:

```python
def polygon(n: int, length: float) -> None:
    angle = 360.0 / n
    polyline(n, length, angle)
```

And we can use `polyline` to write `arc`:

```python
def arc(radius: float, angle: float) -> None:
    arc_length = 2 * math.pi * radius * angle / 360
    n = 30
    length = arc_length / n
    step_angle = angle / n
    polyline(n, length, step_angle)
```

`arc` is similar to `circle`, except that it computes `arc_length`, which is a fraction of the circumference of a circle.

Finally, we can rewrite `circle` to use `arc`:

```python
def circle(radius: float) -> None:
    arc(radius, 360)
```

To check that these functions work as expected, we can use them to draw a snail-like shape:

```python
turtle = Turtle()
polygon(n=20, length=9)
arc(radius=70, angle=70)
circle(radius=10)
```

In this example, we started with working code and reorganized it with different functions. Changes like this, which improve the code without changing its behavior, are called **refactoring**.

If we had planned ahead, we might have written `polyline` first and avoided refactoring, but often you don't know enough at the beginning of a project to design all the functions. Once you start coding, you understand the problem better. Sometimes refactoring is a sign that you have learned something.

## Stack diagram

When we call `circle`, it calls `arc`, which calls `polyline`. We can use a **stack diagram** to show this sequence of function calls and the parameters for each one.

When `circle(30)` is called, the call chain is:

```
circle(radius=30)
  └── arc(radius=30, angle=360)
        └── polyline(n=30, length=6.28, angle=12)
```

Each level of the diagram represents a function call (a [**frame**](../chapter04/reading-04-functions.md)). The parameters and local variables inside each frame are visible only to that function.

Notice that the value of `angle` in `polyline` is different from the value of `angle` in `arc`. Parameters are local, which means you can use the same parameter name in different functions — it's a different variable in each function, and it can refer to a different value.

![Stack diagram showing circle → arc → polyline call chain](images/stack-diagram.svg)

## A development plan

A **development plan** is a process for writing programs. The process we used in this chapter is "encapsulation and generalization". The steps of this process are:

1. Start by writing a small program with no function definitions.
2. Once you get the program working, identify a coherent piece of it, encapsulate the piece in a function and give it a name.
3. Generalize the function by adding appropriate parameters.
4. Repeat Steps 1 to 3 until you have a set of working functions.
5. Look for opportunities to improve the program by refactoring. For example, if you have similar code in several places, consider extracting it into a shared function.

The design of a function has two parts:

* The **interface** is how the function is used, including its name, the parameters it takes and what the function is supposed to do.
* The **implementation** is how the function does what it's supposed to do.

For example, here's the first version of `circle` we wrote, which uses `polygon`:

```python
def circle(radius: float) -> None:
    circumference = 2 * math.pi * radius
    n = 30
    length = circumference / n
    polygon(n, length)
```

And here's the refactored version that uses `arc`:

```python
def circle(radius: float) -> None:
    arc(radius, 360)
```

These two functions have the same interface — they take the same parameters and do the same thing — but they have different implementations.

## Docstrings

A **docstring** is a string at the beginning of a function that explains the interface ("doc" is short for "documentation"). Here is an example:

```python
def polyline(n: int, length: float, angle: float) -> None:
    """Draws line segments with the given length and angle between them.

    n: integer number of line segments
    length: length of the line segments
    angle: angle between segments (in degrees)
    """
    for i in range(n):
        forward(length)
        left(angle)
```

By convention, docstrings are triple-quoted strings, also known as **multiline strings** because the triple quotes allow the string to span more than one line.

A docstring should:

* Explain concisely what the function does, without getting into the details of how it works.
* Explain what effect each parameter has on the behavior of the function.
* Indicate what type each parameter should be, if it is not obvious.

Writing this kind of documentation is an important part of interface design.

## Debugging

An interface is like a contract between a function and a caller. The caller agrees to provide certain arguments and the function agrees to do certain work.

For example, `polyline` requires three arguments: `n` has to be an integer; `length` should be a positive number; and `angle` has to be a number, which is understood to be in degrees.

These requirements are called **preconditions** because they are supposed to be true before the function starts executing. Conversely, conditions that are guaranteed to be true at the end of a function are called **postconditions**.

Pre- and postconditions are part of the interface. They allow the caller to trust the function. For example, if you know that `angle` is a precondition of `polyline`, you don't have to check it inside the function. If the precondition is violated, you can just add an error check to catch programming errors early.

## Glossary

**interface design**:
A process for designing the interface of a function, which includes the parameters it should take.

**canvas**:
A window used to display graphical elements including lines, circles, rectangles, and other shapes.

**encapsulation**:
The process of transforming a sequence of statements into a function definition.

**generalization**:
The process of replacing something unnecessarily specific (like a number) with something appropriately general (like a variable or parameter).

**refactoring**:
The process of modifying a working program to improve function interfaces and other qualities of the code.

**keyword argument**:
An argument that includes the parameter name, like `polygon(n=7, length=30)`.

**development plan**:
A process for writing programs.

**docstring**:
A string that appears in a function definition to document the function's interface.

**multiline string**:
A string delimited by triple quotes that can span multiple lines.

**precondition**:
A requirement that must be true before a function starts executing.

**postcondition**:
A requirement that must be true after a function finishes executing.

## Turtle Helpers for Exercises

For the exercises below, you'll need a couple more turtle functions:

* `penup` lifts the turtle's pen so it doesn't leave a trail when it moves.
* `pendown` puts the pen back down.

The following function uses both to move the turtle without drawing:

```python
def jump(length: int) -> None:
    """Move forward length units without leaving a trail.

    Postcondition: Leaves the pen down.
    """
    penup()
    forward(length)
    pendown()
```

You'll also want to import these alongside your other turtle functions:

```python
from turtle import forward, left, right, penup, pendown, Turtle
```

## Exercises

Complete Chapter 5 exercises with a coding agent as your learning partner.

Suggested workflow:

1. Ask the agent to start "Chapter 5 exercise mode".
2. Work one exercise at a time, running the turtle scripts in VS Code.
3. Ask for hints first, then request a full solution only if needed.

Starter prompt you can paste into chat:

> "Let's do the Chapter 5 exercises. Please guide me one step at a time, use hints before solutions, and help me test turtle graphics scripts."

### Exercise 1: Rectangle

Write a function called `rectangle` that draws a rectangle with given side lengths. For example, a rectangle that's `80` units wide and `40` units tall.

Test code:

```python
turtle = Turtle()
rectangle(80, 40)
```

### Exercise 2: Rhombus

Write a function called `rhombus` that draws a rhombus with a given side length and a given interior angle. For example, a rhombus with side length `50` and an interior angle of `60` degrees.

Test code:

```python
turtle = Turtle()
rhombus(50, 60)
```

### Exercise 3: Parallelogram

Write a more general function called `parallelogram` that draws a quadrilateral with parallel sides. Then rewrite `rectangle` and `rhombus` to use `parallelogram`.

Test code:

```python
turtle = Turtle()
# draw a rectangle
rectangle(80, 40)
# draw a rhombus
rhombus(50, 60)
# draw a general parallelogram
parallelogram(80, 50, 60)
```

### Exercise 4: Pie chart

Write an appropriately general set of functions that can draw pie chart shapes.

![Pie chart example](images/jupyturtle_pie.png)

Hint: Write a function called `triangle` that draws one triangular segment, and then a function called `draw_pie` that uses `triangle`.

### Exercise 5: Flower

Write an appropriately general set of functions that can draw flowers.

![Flower example](images/jupyturtle_flower.png)

Hint: Use `arc` to write a function called `petal` that draws one flower petal.

### Exercise 6: Ask a virtual assistant

There are several turtle graphics modules in Python, and different ones use different APIs. If you ask a virtual assistant for help, provide it with examples of the API you're using so it can match the style. For example, try this prompt:

```
The following program uses the Python turtle module to draw a polygon:

from turtle import forward, left, Turtle
import math

def polygon(n: int, length: float) -> None:
    angle = 360 / n
    for i in range(n):
        forward(length)
        left(angle)

Can you write a function that draws a spiral using the same module?
```

Keep in mind that the result might use features we have not seen yet, and it might have errors. Copy the code and see if you can get it working.

The full guided exercise flow is hosted in the chapter instructions so your agent can coach interactively.

---

*Think Python*, 3rd edition (original work) by [Allen B. Downey](https://allendowney.com)

Original source: [Think Python: 3rd Edition](https://allendowney.github.io/ThinkPython/index.html)

Original copyright: Copyright 2024 [Allen B. Downey](https://allendowney.com)

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)
Adaptation notes: Converted from jupyturtle to standard turtle module; replaced Jupyter diagram magics with static images and text-based stack diagrams; added standalone turtle scripts; restructured exercises for Copilot-assisted practice.
Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
Updated: 2026-08-03
