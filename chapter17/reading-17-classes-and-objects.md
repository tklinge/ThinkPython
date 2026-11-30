# Chapter 17: Classes and Objects

**In this chapter:** [Creating a Point](#creating-a-point)
· [Creating a Line](#creating-a-line)
· [Equivalence and identity](#equivalence-and-identity)
· [Creating a Rectangle](#creating-a-rectangle)
· [Changing rectangles](#changing-rectangles) · [Deep copy](#deep-copy)
· [Polymorphism](#polymorphism) · [Debugging](#debugging) · [Glossary](#glossary)
· [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

At this point we have defined classes and created objects that represent the time of day (the `Time` class in [Chapter 16](../chapter16/reading-16-classes-and-methods.md)) and dates (the `Date` class in the [Chapter 15](../chapter15/reading-15-classes-and-functions.md) exercises).
And we've defined methods that create, modify, and perform computations with these objects.

In this chapter we'll continue our tour of object-oriented programming (OOP) by defining classes that represent geometric objects, including points, lines, rectangles, and circles.
We'll write methods that create and modify these objects, and we'll use the `turtle` module to draw them.

We'll use these classes to demonstrate OOP topics including object identity and equivalence, shallow and deep copying, and polymorphism.

## Creating a Point

In computer graphics a location on the screen is often represented using a pair of coordinates in an `x`-`y` plane.
By convention, the point `(0, 0)` usually represents the upper-left corner of the screen, and `(x, y)` represents the point `x` units to the right and `y` units down from the origin.
Compared to the Cartesian coordinate system you might have seen in a math class, the `y` axis is upside-down.

There are several ways we might represent a point in Python:

- We can store the coordinates separately in two variables, `x` and `y`.
- We can store the coordinates as elements in a list or tuple.
- We can create a new type to represent points as objects.

In object-oriented programming, it would be most idiomatic to create a new type.
To do that, we'll start with a class definition for `Point`.

```python
class Point:
    """Represents a point in 2-D space."""

    def __init__(self, x: float, y: float) -> None:
        self.x = x
        self.y = y

    def __str__(self) -> str:
        return f'Point({self.x}, {self.y})'
```

The `__init__` method takes the coordinates as parameters and assigns them to attributes `x` and `y`.
The `__str__` method returns a string representation of the `Point`.

Now we can instantiate and display a `Point` object like this.

```text
>>> start = Point(0, 0)
>>> print(start)
Point(0, 0)
```

The following diagram shows the state of the new object.

```mermaid
flowchart LR
    start["start"] --> p["Point(x=0, y=0)"]
```

As usual, a programmer-defined type is represented by a box with the name of the type outside and the attributes inside.

In general, programmer-defined types are mutable, so we can write a method like `translate` that takes two numbers, `dx` and `dy`, and adds them to the attributes `x` and `y`.

```python
class Point:
    # ... __init__ and __str__ from earlier in this chapter ...

    def translate(self, dx: float, dy: float) -> None:
        self.x += dx
        self.y += dy
```

This method translates the `Point` from one location in the plane to another.
As in [Chapter 16](../chapter16/reading-16-classes-and-methods.md), the listing shows a method in the position it occupies inside the class: add it to your own `Point` class and run the file.
If we don't want to modify an existing `Point`, we can use `copy` to copy the original object and then modify the copy.

```text
>>> from copy import copy
>>> end1 = copy(start)
>>> end1.translate(300, 0)
>>> print(end1)
Point(300, 0)
```

We can encapsulate those steps in another method called `translated`.

```python
class Point:
    # ... __init__, __str__, and translate from earlier in this chapter ...

    def translated(self, dx: float = 0, dy: float = 0) -> "Point":
        point = copy(self)
        point.translate(dx, dy)
        return point
```

In the same way that the `sort` method modifies a list and the `sorted` function creates a new list, now we have a `translate` method that modifies a `Point` and a `translated` method that creates a new one.

Here's an example:

```text
>>> end2 = start.translated(0, 150)
>>> print(end2)
Point(0, 150)
```

In the next section, we'll use these points to define and draw a line.

## Creating a Line

Now let's define a class that represents the line segment between two points.
As usual, we'll start with an `__init__` method and a `__str__` method.

```python
class Line:
    def __init__(self, p1: Point, p2: Point) -> None:
        self.p1 = p1
        self.p2 = p2

    def __str__(self) -> str:
        return f'Line({self.p1}, {self.p2})'
```

With those two methods, we can instantiate and display a `Line` object we'll use to represent the `x` axis.

```text
>>> line1 = Line(start, end1)
>>> print(line1)
Line(Point(0, 0), Point(300, 0))
```

When we call `print` and pass `line1` as a parameter, `print` invokes `__str__` on `line1`.
The `__str__` method uses an f-string to create a string representation of the `line1`.

The f-string contains two expressions in curly braces, `self.p1` and `self.p2`.
When those expressions are evaluated, the results are `Point` objects.
Then, when they are converted to strings, the `__str__` method from the `Point` class gets invoked.

That's why, when we display a `Line`, the result contains the string representations of the `Point` objects.

The following object diagram shows the state of this `Line` object.

```mermaid
flowchart LR
    line1["line1"] --> line["Line"]
    line -->|p1| p1["Point(0, 0)"]
    line -->|p2| p2["Point(300, 0)"]
```

String representations and object diagrams are useful for debugging, but the point of this example is to generate graphics, not text!
So we'll use the `turtle` module to draw lines on the screen.

As we did in [Chapter 5](../chapter05/reading-05-functions-and-interfaces.md), we'll create a `Turtle` object and a small canvas where it can draw.
To draw lines, we'll use two new functions from the `turtle` module:

- `setpos`, which takes two coordinates and moves the `Turtle` to the given location without drawing a line, and
- `goto`, which moves the `Turtle` from its current location to the given location, and draws a line segment between them.

Here's a method that draws a `Line`.

```python
class Line:
    # ... __init__ and __str__ from earlier in this chapter ...

    def draw(self) -> None:
        penup()
        setpos(self.p1.x, self.p1.y)
        pendown()
        goto(self.p2.x, self.p2.y)
```

To show how it's used, we'll create a second line that represents the `y` axis.

```text
>>> line2 = Line(start, end2)
>>> print(line2)
Line(Point(0, 0), Point(0, 150))
```

And then draw the axes.

```python
turtle = Turtle()
turtle.speed(1)
line1.draw()
line2.draw()
turtle.screen.exitonclick()
```

As we define and draw more objects, we'll use these lines again.
But first let's talk about object equivalence and identity.

## Equivalence and identity

Suppose we create two points with the same coordinates.

```text
>>> p1 = Point(200, 100)
>>> p2 = Point(200, 100)
```

If we use the `==` operator to compare them, we get the default behavior for programmer-defined types — the result is `True` only if they are the same object, which they are not.

```text
>>> p1 == p2
False
```

If we want to change that behavior, we can provide a special method called `__eq__` that defines what it means for two `Point` objects to be equal.

```python
class Point:
    # ... __init__ and __str__ from earlier in this chapter ...

    def __eq__(self, other: object) -> bool:
        return (self.x == other.x) and (self.y == other.y)
```

This definition considers two `Points` to be equal if their attributes are equal.
Now when we use the `==` operator, it invokes the `__eq__` method, which indicates that `p1` and `p2` are considered equal.

```text
>>> p1 == p2
True
```

But the `is` operator still indicates that they are different objects.

```text
>>> p1 is p2
False
```

It's not possible to override the `is` operator — it always checks whether the objects are identical.
But for programmer-defined types, you can override the `==` operator so it checks whether the objects are equivalent.
And you can define what equivalent means.

## Creating a Rectangle

Now let's define a class that represents and draws rectangles.
To keep things simple, we'll assume that the rectangles are either vertical or horizontal, not at an angle.
What attributes do you think we should use to specify the location and size of a rectangle?

There are at least two possibilities:

- You could specify the width and height of the rectangle and the location of one corner.
- You could specify two opposing corners.

At this point it's hard to say whether either is better than the other, so let's implement the first one.
Here is the class definition.

```python
class Rectangle:
    """Represents a rectangle.

    attributes: width, height, corner.
    """
    def __init__(self, width: float, height: float, corner: Point) -> None:
        self.width = width
        self.height = height
        self.corner = corner

    def __str__(self) -> str:
        return f'Rectangle({self.width}, {self.height}, {self.corner})'
```

As usual, the `__init__` method assigns the parameters to attributes and the `__str__` returns a string representation of the object.
Now we can instantiate a `Rectangle` object, using a `Point` as the location of the upper-left corner.

```text
>>> corner = Point(30, 20)
>>> box1 = Rectangle(100, 50, corner)
>>> print(box1)
Rectangle(100, 50, Point(30, 20))
```

The following diagram shows the state of this object.

```mermaid
flowchart LR
    box1["box1"] --> rect["Rectangle(width=100, height=50)"]
    rect -->|corner| corner["Point(30, 20)"]
```

To draw a rectangle, we'll use the following method to make four `Point` objects to represent the corners.

```python
class Rectangle:
    # ... __init__ and __str__ from earlier in this chapter ...

    def make_points(self) -> tuple[Point, Point, Point, Point]:
        p1 = self.corner
        p2 = p1.translated(self.width, 0)
        p3 = p2.translated(0, self.height)
        p4 = p3.translated(-self.width, 0)
        return p1, p2, p3, p4
```

Then we'll make four `Line` objects to represent the sides.

```python
class Rectangle:
    # ... __init__, __str__, and make_points from earlier in this chapter ...

    def make_lines(self) -> tuple[Line, Line, Line, Line]:
        p1, p2, p3, p4 = self.make_points()
        return Line(p1, p2), Line(p2, p3), Line(p3, p4), Line(p4, p1)
```

Then we'll draw the sides.

```python
class Rectangle:
    # ... __init__, make_points, and make_lines from earlier in this chapter ...

    def draw(self) -> None:
        lines = self.make_lines()
        for line in lines:
            line.draw()
```

Here's an example.

```python
turtle = Turtle()
turtle.speed(1)
line1.draw()
line2.draw()
box1.draw()
turtle.screen.exitonclick()
```

The figure includes two lines to represent the axes.

## Changing rectangles

Now let's consider two methods that modify rectangles, `grow` and `translate`.
We'll see that `grow` works as expected, but `translate` has a subtle bug.
See if you can figure it out before I explain.

`grow` takes two numbers, `dwidth` and `dheight`, and adds them to the `width` and `height` attributes of the rectangle.

```python
class Rectangle:
    # ... __init__ and the other methods from earlier in this chapter ...

    def grow(self, dwidth: float, dheight: float) -> None:
        self.width += dwidth
        self.height += dheight
```

Here's an example that demonstrates the effect by making a copy of `box1` and invoking `grow` on the copy.

```text
>>> box2 = copy(box1)
>>> box2.grow(60, 40)
>>> print(box2)
Rectangle(160, 90, Point(30, 20))
```

If we draw `box1` and `box2`, we can confirm that `grow` works as expected.

```python
turtle = Turtle()
turtle.speed(1)
line1.draw()
line2.draw()
box1.draw()
box2.draw()
turtle.screen.exitonclick()
```

Now let's see about `translate`.
It takes two numbers, `dx` and `dy`, and moves the rectangle the given distances in the `x` and `y` directions.

```python
class Rectangle:
    # ... __init__ and the other methods from earlier in this chapter ...

    def translate(self, dx: float, dy: float) -> None:
        self.corner.translate(dx, dy)
```

To demonstrate the effect, we'll translate `box2` to the right and down.

```text
>>> box2.translate(30, 20)
>>> print(box2)
Rectangle(160, 90, Point(60, 40))
```

Now let's see what happens if we draw `box1` and `box2` again.

```python
turtle = Turtle()
turtle.speed(1)
line1.draw()
line2.draw()
box1.draw()
box2.draw()
turtle.screen.exitonclick()
```

It looks like both rectangles moved, which is not what we intended!
The next section explains what went wrong.

## Deep copy

When we use `copy` to duplicate `box1`, it copies the `Rectangle` object but not the `Point` object it contains.
So `box1` and `box2` are different objects, as intended.

```text
>>> box1 is box2
False
```

But their `corner` attributes refer to the same object.

```text
>>> box1.corner is box2.corner
True
```

The following diagram shows the state of these objects.

```mermaid
flowchart LR
    box1["box1"] --> r1["Rectangle(width=100, height=50)"]
    box2["box2"] --> r2["Rectangle(width=160, height=90)"]
    r1 -->|corner| shared["Point(60, 40)"]
    r2 -->|corner| shared
```

What `copy` does is called a **shallow copy** because it copies the object but not the objects it contains.
As a result, changing the `width` or `height` of one `Rectangle` does not affect the other, but changing the attributes of the shared `Point` affects both!
This behavior is confusing and error-prone.

Fortunately, the `copy` module provides another function, called `deepcopy`, that copies not only the object but also the objects it refers to, and the objects *they* refer to, and so on.
This operation is called a **deep copy**.

To demonstrate, let's start with a new `Rectangle` that contains a new `Point`.

```text
>>> corner = Point(20, 20)
>>> box3 = Rectangle(100, 50, corner)
>>> print(box3)
Rectangle(100, 50, Point(20, 20))
```

And we'll make a deep copy.

```text
>>> from copy import deepcopy
>>> box4 = deepcopy(box3)
```

We can confirm that the two `Rectangle` objects refer to different `Point` objects.

```text
>>> box3.corner is box4.corner
False
```

Because `box3` and `box4` are completely separate objects, we can modify one without affecting the other.
To demonstrate, we'll move `box3` and grow `box4`.

```text
>>> box3.translate(50, 30)
>>> box4.grow(100, 60)
```

And we can confirm that the effect is as expected.

```python
turtle = Turtle()
turtle.speed(1)
line1.draw()
line2.draw()
box3.draw()
box4.draw()
turtle.screen.exitonclick()
```

## Polymorphism

In the previous example, we invoked the `draw` method on two `Line` objects and two `Rectangle` objects.
We can do the same thing more concisely by making a list of objects.

```text
>>> shapes = [line1, line2, box3, box4]
```

The elements of this list are different types, but they all provide a `draw` method, so we can loop through the list and invoke `draw` on each one.

```python
turtle = Turtle()
turtle.speed(1)

for shape in shapes:
    shape.draw()

turtle.screen.exitonclick()
```

The first and second time through the loop, `shape` refers to a `Line` object, so when `draw` is invoked, the method that runs is the one defined in the `Line` class.

The third and fourth time through the loop, `shape` refers to a `Rectangle` object, so when `draw` is invoked, the method that runs is the one defined in the `Rectangle` class.

In a sense, each object knows how to draw itself.
This feature is called **polymorphism**.
The word comes from Greek roots that mean "many shaped".
In object-oriented programming, polymorphism is the ability of different types to provide the same methods, which makes it possible to perform many computations — like drawing shapes — by invoking the same method on different types of objects.

As an exercise at the end of this chapter, you'll define a new class that represents a circle and provides a `draw` method.
Then you can use polymorphism to draw lines, rectangles, and circles.

## Debugging

In this chapter, we ran into a subtle bug that happened because we created a `Point` that was shared by two `Rectangle` objects, and then we modified the `Point`.
In general, there are two ways to avoid problems like this: you can avoid sharing objects or you can avoid modifying them.

To avoid sharing objects, you can use deep copy, as we did in this chapter.

To avoid modifying objects, consider replacing impure functions like `translate` with pure functions like `translated`.
For example, here's a version of `translated` that creates a new `Point` and never modifies its attributes.

```python
class Point:
    # ... __init__, __str__, and translate from earlier in this chapter ...

    def translated(self, dx: float = 0, dy: float = 0) -> "Point":
        x = self.x + dx
        y = self.y + dy
        return Point(x, y)
```

Python provides features that make it easier to avoid modifying objects.
They are beyond the scope of this book, but if you are curious, ask your coding assistant, "How do I make a Python object immutable?"

Creating a new object takes more time than modifying an existing one, but the difference seldom matters in practice.
Programs that avoid shared objects and impure functions are often easier to develop, test, and debug — and the best kind of debugging is the kind you don't have to do.

## Glossary

**shallow copy:**
A copy operation that does not copy nested objects.

**deep copy:**
A copy operation that also copies nested objects.

**polymorphism:**
The ability of a method or operator to work with multiple types of objects.

## Code Exploration

If you want to see all the concepts from this chapter in one place, run `python3 examples/world_builder.py` from the chapter folder. It builds a tiny arcade world and demonstrates the `Point`, `Line`, and `Rectangle` classes, shallow vs. deep copy, equivalence vs. identity, and polymorphism. (The exercise solutions below are **not** in the examples — work through the exercises first, then compare your methods against the ones in `examples/world_builder.py` where the reading covers the same ground.)

If you'd like to see the world on screen, run `examples/arcade_screen.py` in the same folder — a visual `turtle` version of the reading's axes and rectangle. One wrinkle: the reading's inline turtle calls use raw coordinates for simplicity, while `arcade_screen.py` flips the y-axis to match the "y grows down" screen convention, so its pictures line up with the object diagrams.

## Exercises

### Virtual assistant exercises

These short exercises are best done by talking to your coding assistant. Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about the concepts in this chapter precisely.

1. **Making objects immutable.** Ask "How do I make a Python object immutable?" and discuss the options (such as `namedtuple` or `dataclasses(frozen=True)`) — they're beyond the book's scope, but good to know.
2. **Getting help with the Point/Line/Rectangle exercises.** When you ask the assistant for help with these exercises, include the class definitions for `Point`, `Line`, and `Rectangle` in your prompt so it generates code that matches your API.

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: `Line.__eq__`

Write an `__eq__` method for the `Line` class that returns `True` if the `Line` objects refer to `Point` objects that are equivalent, in either order.

Open [`exercises/ex01_line_eq.py`](exercises/ex01_line_eq.py) and complete the method. The file includes the chapter's `Point` (with the `__eq__` from the "Equivalence and identity" section) and `Line` classes, and its doctests are the test examples: same order → `True`, reverse order → `True`, transitive → `True`, non-equivalent points → `False`.

Equivalence should always be transitive — that is, if `line_a` and `line_b` are equivalent, and `line_a` and `line_c` are equivalent, then `line_b` and `line_c` should also be equivalent.

### Exercise 2: `Line.midpoint`

Write a `Line` method called `midpoint` that computes the midpoint of a line segment and returns the result as a `Point` object.

Open [`exercises/ex02_line_midpoint.py`](exercises/ex02_line_midpoint.py) and complete the method. Its doctests encode the reading's test examples: the midpoint of `(0, 0)` to `(300, 0)` is `Point(150.0, 0.0)`, and of `(0, 0)` to `(0, 150)` is `Point(0.0, 75.0)`.

### Exercise 3: `Rectangle.midpoint`

Write a `Rectangle` method called `midpoint` that finds the point in the center of a rectangle and returns the result as a `Point` object.

Open [`exercises/ex03_rectangle_midpoint.py`](exercises/ex03_rectangle_midpoint.py) and complete the method. Its doctest encodes the reading's example: the center of a 100×80 rectangle at corner `(30, 20)`.

### Exercise 4: `Rectangle.make_cross`

Write a `Rectangle` method called `make_cross` that:

1. Uses `make_lines` to get a tuple of `Line` objects that represent the four sides of the rectangle.
2. Computes the midpoints of the four lines.
3. Makes and returns a tuple of two `Line` objects that represent lines connecting opposite midpoints, forming a cross through the middle of the rectangle.

Open [`exercises/ex04_rectangle_make_cross.py`](exercises/ex04_rectangle_make_cross.py) and complete the method. The file includes a working `Line.midpoint` (from Exercise 2), and its doctests check that the result is two `Line` objects.

### Exercise 5: Circle class

Write a definition for a class named `Circle` with attributes `center` and `radius`, where `center` is a `Point` object and `radius` is a number.
Include special methods `__init__` and `__str__`, and a method called `draw` that uses `turtle` functions to draw the circle.

Open [`exercises/ex05_circle_class.py`](exercises/ex05_circle_class.py) and complete the class. Its docstring includes a `draw_circle` guide function (a version of the `circle` function we wrote in [Chapter 5](../chapter05/reading-05-functions-and-interfaces.md)), and its `main` block starts with a square `Rectangle` of width and height `100`, creates a `Circle` that fits inside it, and draws both — run it and check that the circle touches all four sides.

---

← [Chapter 16: Classes and Methods](../chapter16/reading-16-classes-and-methods.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 18: Inheritance →](../chapter18/reading-18-inheritance.md)

## Attribution

Adapted from Chapter 16 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
