# Chapter 4: Functions

**In this chapter:** [Defining new functions](#defining-new-functions)
· [Parameters](#parameters) · [Calling functions](#calling-functions)
· [Repetition](#repetition)
· [Variables and parameters are local](#variables-and-parameters-are-local)
· [Stack diagrams](#stack-diagrams) · [Tracebacks](#tracebacks)
· [Why functions?](#why-functions) · [Debugging](#debugging)
· [Type conversion functions](#type-conversion-functions)
· [Fruitful and void functions](#fruitful-and-void-functions)
· [The input function](#the-input-function)
· [Floor division and modulus](#floor-division-and-modulus) · [Glossary](#glossary)
· [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

In the previous chapter we used several functions provided by Python, like `int` and `float`, and a few provided by the `math` module, like `sqrt` and `pow`.
In this chapter, you will learn how to create your own functions and run them.
And we'll see how one function can call another.
As examples, we'll display lyrics from Monty Python songs.
These silly examples demonstrate an important feature — the ability to write your own functions is the foundation of programming.

This chapter also introduces a new statement, the `for` loop, which is used to repeat a computation.

## Defining new functions

A **function definition** specifies the name of a new function and the sequence of statements that run when the function is called. Here's an example:

```python
def print_lyrics() -> None:
    print("I'm a lumberjack, and I'm okay.")
    print("I sleep all night and I work all day.")
```

`def` is a keyword that indicates that this is a function definition.
The name of the function is `print_lyrics`.
Anything that's a legal variable name is also a legal function name.

The empty parentheses after the name indicate that this function doesn't take any arguments.

The first line of the function definition is called the **header** — the rest is called the **body**.
The header has to end with a colon and the body has to be indented. By convention, indentation is always four spaces.
The body of this function is two print statements; in general, the body of a function can contain any number of statements of any kind.

Defining a function creates a **function object** `print_lyrics`.

Now that we've defined a function, we can call it the same way we call built-in functions:

```python
print_lyrics()
```

When the function runs, it executes the statements in the body, which display the first two lines of "The Lumberjack Song".

## Parameters

Some of the functions we have seen require arguments; for example, when you call `abs` you pass a number as an argument.
Some functions take more than one argument; for example, `math.pow` takes two, the base and the exponent.

Here is a definition for a function that takes an argument of type `str`:

```python
def print_twice(string: str):
    print(string)
    print(string)
```

The variable name in parentheses is a **parameter**, in this case, `string`. The `str` after the colon is a **type annotation** (also called a type hint), which indicates that the type of `string` is intended to be `str`.

Type annotations are optional in Python — the language will not prevent you from passing a different type, and it will not check your annotations at all. They exist for the benefit of humans (including your future self) and tools: they document what types a function expects and returns, making code easier to read and helping IDEs catch mistakes before you run the code. Most professional Python code includes type annotations, and you'll see them throughout this book.

A function that does not return a value uses `-> None` to indicate it is a **void function**:

```python
def print_twice(string: str) -> None:
    print(string)
    print(string)
```

A function that returns a value uses `->` followed by the return type:

```python
def square(x: float) -> float:
    return x * x
```

These annotations are hints, not constraints. Python won't stop you from calling `print_twice(42)` or `square('hello')` — it's up to you to use them correctly. The annotations primarily help *you* and your tools understand the code.

When the function is called, the value of the argument is assigned to the parameter.
For example, we can call `print_twice` like this:

```python
print_twice('Dennis Moore, ')
```

Running this function has the same effect as assigning the argument to the parameter and then executing the body of the function, like this:

```python
string = 'Dennis Moore, '
print(string)
print(string)
```

You can also use a variable as an argument:

```python
line = 'Dennis Moore, '
print_twice(line)
```

In this example, the value of `line` gets assigned to the parameter `string`.

## Calling functions

Once you have defined a function, you can use it inside another function.
To demonstrate, we'll write functions that print the lyrics of "The Spam Song" (<https://www.songfacts.com/lyrics/monty-python/the-spam-song>).

> Spam, Spam, Spam, Spam,
> Spam, Spam, Spam, Spam,
> Spam, Spam,
> (Lovely Spam, Wonderful Spam!)
> Spam, Spam,

We'll start with the following function, which takes two parameters:

```python
def repeat(word: str, n: int) -> None:
    print(word * n)
```

We can use this function to print the first line of the song, like this:

```python
spam = 'Spam, '
repeat(spam, 4)
```

To display the first two lines, we can define a new function that uses `repeat`:

```python
def first_two_lines() -> None:
    repeat(spam, 4)
    repeat(spam, 4)
```

And then call it like this:

```python
first_two_lines()
```

To display the last three lines, we can define another function, which also uses `repeat`:

```python
def last_three_lines() -> None:
    repeat(spam, 2)
    print('(Lovely Spam, Wonderful Spam!)')
    repeat(spam, 2)
```

```python
last_three_lines()
```

Finally, we can bring it all together with one function that prints the whole verse.

```python
def print_verse() -> None:
    first_two_lines()
    last_three_lines()
```

```python
print_verse()
```

When we run `print_verse`, it calls `first_two_lines`, which calls `repeat`, which calls `print`.
That's a lot of functions.

Of course, we could have done the same thing with fewer functions, but the point of this example is to show how functions can work together.

## Repetition

If we want to display more than one verse, we can use a `for` statement.
Here's a simple example:

```python
for i in range(2):
    print(i)
```

The first line is a header that ends with a colon.
The second line is the body, which has to be indented.

The header starts with the keyword `for`, a new variable named `i`, and another keyword, `in`.
It uses the `range` function to create a sequence of two values, which are `0` and `1`.
In Python, when we start counting, we usually start from `0`.

When the `for` statement runs, it assigns the first value from `range` to `i` and then runs the `print` function in the body, which displays `0`.

When it gets to the end of the body, it loops back around to the header, which is why this statement is called a **loop**.
The second time through the loop, it assigns the next value from `range` to `i`, and displays it.
Then, because that's the last value from `range`, the loop ends.

Here's how we can use a `for` loop to print two verses of the song:

```python
for i in range(2):
    print("Verse", i)
    print_verse()
    print()
```

You can put a `for` loop inside a function.
For example, `print_n_verses` takes a parameter named `n`, which has to be an integer, and displays the given number of verses.

```python
def print_n_verses(n: int) -> None:
    for i in range(n):
        print_verse()
        print()
```

In this example, we don't use `i` in the body of the loop, but there has to be a variable name in the header anyway.

## Variables and parameters are local

When you create a variable inside a function, it is **local**, which
means that it only exists inside the function.
For example, the following function takes two arguments, concatenates them, and prints the result twice.

```python
def cat_twice(part1: str, part2: str) -> None:
    cat = part1 + part2
    print_twice(cat)
```

Here's an example that uses it:

```python
line1 = 'Always look on the '
line2 = 'bright side of life.'
cat_twice(line1, line2)
```

When `cat_twice` runs, it creates a local variable named `cat`, which is destroyed when the function ends.
If we try to display it, we get a `NameError`:

```python
print(cat)
```

Outside of the function, `cat` is not defined.

Parameters are also local.
For example, outside `cat_twice`, there is no such thing as `part1` or `part2`.

## Stack diagrams

To keep track of which variables can be used where, it is sometimes useful to draw a **stack diagram**.
Like state diagrams, stack diagrams show the value of each variable.
They also show which function each variable belongs to.

Each function is represented by a **frame**.
A frame is a box with the name of a function on the outside and its parameters and local variables on the inside.

Here's the stack diagram for the previous example:

```mermaid
flowchart TB
    main["__main__<br/>line1 = 'Always look on the '<br/>line2 = 'bright side of life.'"]
    ct["cat_twice<br/>part1 = 'Always look on the '<br/>part2 = 'bright side of life.'<br/>cat = 'Always look on the bright side of life.'"]
    pt["print_twice<br/>string = 'Always look on the bright side of life.'"]
    pr["print<br/>? = 'Always look on the bright side of life.'"]
    main --> ct --> pt --> pr
```

The top frame is `__main__`, where the program starts.
Each lower frame shows a function that was called by the frame above it.
Reading from the bottom, `print` was called by `print_twice`, which was called by `cat_twice`, which was called by `__main__`.
`__main__` is the name of the top-level frame.
When you create a variable outside of any function, it belongs to `__main__`.

Notice that `cat` appears only in the frame for `cat_twice`.
That's what it means for `cat` to be local: other frames don't have access to it.

In the frame for `print`, the question mark indicates that we don't know the name of the parameter.
(If you are curious about `print`'s parameters, ask your coding assistant.)

## Tracebacks

When a runtime error occurs in a function, Python displays the name of the function that was running, the name of the function that called it, and so on, up the stack.
To see an example, define a version of `print_twice` that contains an error — it tries to print `cat`, which is a local variable in another function.

```python
def print_twice(string: str) -> None:
    print(cat)            # NameError
    print(cat)
```

Now here's what happens when we run `cat_twice`.

```python
cat_twice(line1, line2)
```

```text
Traceback (most recent call last):
  File "example.py", line 1, in <module>
    cat_twice(line1, line2)
  File "example.py", line 5, in cat_twice
    print_twice(cat)
  File "example.py", line 2, in print_twice
    print(cat)
NameError: name 'cat' is not defined
```

The error message includes a **traceback**, which shows the function that was running when the error occurred, the function that called it, and so on.
In this example, it shows that `cat_twice` called `print_twice`, and the error occurred in a `print_twice`.

The order of the functions in the traceback is the same as the order of the frames in the stack diagram.
The function that was running is at the bottom.

## Why functions?

It may not be clear yet why it is worth the trouble to divide a program into
functions.
There are several reasons:

- Creating a new function gives you an opportunity to name a group of
    statements, which makes your program easier to read and debug.

- Functions can make a program smaller by eliminating repetitive code.
    Later, if you make a change, you only have to make it in one place.

- Dividing a long program into functions allows you to debug the parts
    one at a time and then assemble them into a working whole.

- Well-designed functions are often useful for many programs. Once you
    write and debug one, you can reuse it.

## Debugging

Debugging can be frustrating, but it is also challenging, interesting, and sometimes even fun.
And it is one of the most important skills you can learn.

In some ways debugging is like detective work.
You are given clues and you have to infer the events that led to the
results you see.

Debugging is also like experimental science.
Once you have an idea about what is going wrong, you modify your program and try again.
If your hypothesis was correct, you can predict the result of the modification, and you take a step closer to a working program.
If your hypothesis was wrong, you have to come up with a new one.

For some people, programming and debugging are the same thing; that is, programming is the process of gradually debugging a program until it does what you want.
The idea is that you should start with a working program and make small modifications, debugging them as you go.

If you find yourself spending a lot of time debugging, that is often a sign that you are writing too much code before you start tests.
If you take smaller steps, you might find that you can move faster.

## Type conversion functions

Python provides functions that convert values from one type to another. The `int` function takes any value and converts it to an integer, if it can, or complains otherwise:

```text
>>> int('32')
32
>>> int('Hello')
ValueError: invalid literal for int() with base 10: 'Hello'
```

`int` can convert floating-point values to integers, but it doesn't round off; it chops off the fraction part:

```text
>>> int(3.99999)
3
>>> int(-2.3)
-2
```

`float` converts integers and strings to floating-point numbers:

```text
>>> float(32)
32.0
>>> float('3.14159')
3.14159
```

Finally, `str` converts its argument to a string:

```text
>>> str(32)
'32'
>>> str(3.14159)
'3.14159'
```

## Fruitful and void functions

Some of the functions we have used, such as the math functions, return results; for lack of a better name, we call them **fruitful functions**. Other functions, like `print`, perform an action but don't return a value. They are called **void functions**.

When you call a fruitful function, you almost always want to do something with the result; for example, you might assign it to a variable or use it as part of an expression:

```python
x = math.cos(radians)
golden = (math.sqrt(5) + 1) / 2
```

When you call a function in interactive mode, Python displays the result:

```text
>>> import math
>>> math.sqrt(5)
2.23606797749979
```

But in a script, if you call a fruitful function all by itself, the return value is lost forever!

```python
math.sqrt(5)
```

This script computes the square root of 5, but since it doesn't store or display the result, it is not very useful.

Void functions might display something on the screen or have some other effect, but they don't have a return value. If you assign the result to a variable, you get a special value called `None`:

```text
>>> result = print('Bing')
Bing
>>> print(result)
None
```

The value `None` is not the same as the string `'None'`. It is a special value that has its own type:

```text
>>> type(None)
<class 'NoneType'>
```

In the previous chapter's exercises you already filled in a few functions with `return`; this section names the distinction, and from here on the exercises will mix both kinds — keep writing void functions, and start writing fruitful ones.

## The input function

You may have already seen `input(...)` in [Chapter 3](../chapter03/reading-03-variables-and-statements.md) exercises. Here is the formal introduction.

Python provides a built-in function called `input` that stops the program and waits for the user to type something. When the user presses `Return` or `Enter`, the program resumes and input returns what the user typed as a string.

```text
>>> text = input()
What are you waiting for?
>>> text
'What are you waiting for?'
```

Before getting input from the user, it is a good idea to print a prompt telling the user what to type. `input` can take a prompt as an argument:

```text
>>> name = input('What...is your name?\n')
What...is your name?
Arthur, King of the Britons!
>>> name
'Arthur, King of the Britons!'
```

The sequence `\n` at the end of the prompt represents a newline, which is a special character that causes a line break. That's why the user's input appears below the prompt.

If you expect the user to type an integer, you can try to convert the return value to `int`:

```text
>>> prompt = 'What is your favorite number?\n'
>>> num = input(prompt)
What is your favorite number?
42
>>> int(num)
42
```

But if the user types something other than a string of digits, you get an error:

```text
>>> num = input(prompt)
What is your favorite number?
I need to think about that
>>> int(num)
ValueError: invalid literal for int() with base 10: 'I need to think about that'
```

We will see how to handle this kind of error later.

## Floor division and modulus

Recall the floor division operator, `//`, from [Chapter 2](../chapter02/reading-02-programming-as-a-way-of-thinking.md): it divides two numbers and rounds down to an integer. For example, suppose the run time of a movie is 105 minutes. You might want to know how long that is in hours. Conventional division returns a floating-point number:

```text
>>> minutes = 105
>>> minutes / 60
1.75
```

But we don't normally write hours with decimal points. Floor division returns the integer number of hours, rounding down:

```text
>>> minutes = 105
>>> hours = minutes // 60
>>> hours
1
```

To get the remainder, you could subtract off one hour in minutes:

```text
>>> remainder = minutes - hours * 60
>>> remainder
45
```

An alternative is to use the modulus operator, `%`, which divides two numbers and returns the remainder.

```text
>>> remainder = minutes % 60
>>> remainder
45
```

The modulus operator is more useful than it seems. For example, you can check whether one number is divisible by another — if `x % y` is zero, then `x` is divisible by `y`.

Also, you can extract the right-most digit or digits from a number. For example, `x % 10` yields the right-most digit of `x` (in base 10). Similarly `x % 100` yields the last two digits.

## Glossary

**function definition:**
A statement that creates a function.

**header:**
The first line of a function definition.

**body:**
The sequence of statements inside a function definition.

**function object:**
A value created by a function definition.
The name of the function is a variable that refers to a function object.

**parameter:**
A name used inside a function to refer to the value passed as an argument.

**loop:**
A statement that runs one or more statements, often repeatedly.

**local variable:**
A variable defined inside a function, and which can only be accessed inside the function.

**stack diagram:**
A graphical representation of a stack of functions, their variables, and the values they refer to.

**frame:**
A box in a stack diagram that represents a function call.
It contains the local variables and parameters of the function.

**traceback:**
A list of the functions that are executing, printed when an exception occurs.

**fruitful function:**
A function that returns a value.

**void function:**
A function that performs an action but doesn't return a value.

**None:**
A special value returned by void functions.

**type conversion:**
The process of converting a value from one type to another, such as converting a string to an integer using `int()`.

**floor division:**
An operator, denoted `//`, that divides two numbers and rounds down (toward negative infinity) to an integer.

**modulus operator:**
An operator, denoted with a percent sign (`%`), that works on integers and returns the remainder when one number is divided by another.

## Code Exploration

The `examples/` folder contains three small, runnable programs from a band on tour — together they combine this chapter's concepts — function definitions, parameters, void functions, `for` loops with `range()` — with earlier material like string repetition, `input()`, and type conversion:

- [examples/tour_poster.py](examples/tour_poster.py) is a tiny poster-printing library: `print_rule` and `print_centered` are small functions that `print_poster` composes, and the show details come from `input()`.
- [examples/merch_stand.py](examples/merch_stand.py) reads the expected crowd with `input()` and `int()`, then uses a small function and named constants to print a supply order scaled to the crowd.
- [examples/showtime_countdown.py](examples/showtime_countdown.py) runs a `for` loop countdown as separate functions that call each other, and announces the band taking the stage.

You can run any of them from the VS Code terminal, for example `python3 examples/tour_poster.py`. You don't need to understand every line yet — the goal is to see how the pieces fit together. Open each file and ask your coding assistant to walk you through it, predicting what each function does before you run it.

## Exercises

Complete Chapter 4 exercises with a coding agent as your learning partner.

If you prefer, you can first try each prompt on your own in the VS Code Python REPL, then use the agent to check your reasoning.

Suggested workflow:

1. Ask the agent to start "Chapter 4 exercise mode".
2. Work one exercise at a time in the VS Code Python REPL.
3. Ask for hints first, then request a full solution only if needed.
4. For every error, explain what you observed before asking for the fix.

Starter prompt you can paste into chat:

> **"Let's do the Chapter 4 exercises."**

### Virtual assistant exercises

These short exercises are best done by talking to your coding assistant. Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about functions precisely.

1. **Spaces vs. tabs.** Ask: "Tell me about spaces and tabs in Python." Follow up until you can explain why mixing tabs and spaces is a pitfall.
2. **Write a `repeat` function.** Ask your coding assistant to write a function called `repeat` that takes a string and an integer and prints the string that many times. If it uses a `for` loop, ask: "Can you do it without a `for` loop?" Compare the two versions.
3. **Describe a function precisely.** Pick another function from this chapter and ask the assistant to write it from your description. The challenge is describing it precisely enough to get what you want.
4. **Debug `print_twice`.** Ask the assistant what's wrong with a version of `print_twice` that prints `cat` instead of `string` (see the [Tracebacks](#tracebacks) section). Connect the answer to local variables and the stack diagrams.
5. **`print`'s optional parameters.** Ask: "What optional parameters does the `print` function take, and what do they do?" Focus on `sep` and `end`, and try them in the REPL.

### Exercise 1: `print_right`

Open [`exercises/ex01_print_right.py`](exercises/ex01_print_right.py) and complete the function.

Hint: Use the `len` function, the string concatenation operator (`+`) and the string repetition operator (`*`).

### Exercise 2: `triangle`

Open [`exercises/ex02_triangle.py`](exercises/ex02_triangle.py) and complete the function.

### Exercise 3: `rectangle`

Open [`exercises/ex03_rectangle.py`](exercises/ex03_rectangle.py) and complete the function.

### Exercise 4: 99 Bottles of Beer

Open [`exercises/ex04_bottle_verse.py`](exercises/ex04_bottle_verse.py) and complete the function.

If you want to print the whole song, you can use this `for` loop, which counts down from `99` to `1`:

```python
for n in range(99, 0, -1):
    bottle_verse(n)
    print()
```

You don't have to completely understand this example — we'll learn more about `for` loops and the `range` function later.

### Exercise 5: Explore `//` and `%`

Explore the floor division and modulus operators.

a. Predict what the following expressions will evaluate to:

```text
>>> 5 // 3
>>> 5 % 3
>>> 10 // 2
>>> 10 % 2
```

b. Verify your predictions in the REPL.

c. What do you think happens if we use negative numbers?

```text
>>> -3 // 2
>>> -3 % 2
>>> 3 // -2
>>> 3 % -2
```

d. Verify your predictions in the REPL.

e. Try running `//` and `%` on a variety of other numbers to see if it outputs what you expect.

### Exercise 6: Change dispensing program

Open [`exercises/ex06_change_dispensing.py`](exercises/ex06_change_dispensing.py) and complete the function (the doctests are the spec). If you want to run it interactively, add your own `input()` prompts that ask the user for the change amount in cents.

### Exercise 7: Integer and float precision

Explore integer and float precision.

a. Try experimenting with large integers by typing expressions like the following into the REPL:

```text
>>> 2 ** 100
>>> 2 ** 1000
>>> 2 ** 10000
```

b. Now try doing the same except with floats:

```text
>>> 2.0 ** 100
>>> 2.0 ** 1000
>>> 2.0 ** 10000
```

c. We know that if you take the square root of a number, then square it, we should get the same number back. Try this:

```text
>>> import math
>>> x = math.sqrt(2)
>>> x * x
```

Note: Remember that floats are limited in the numbers they can represent and will always accumulate errors!

d. What do you think happens if you take the `sqrt` of a negative number in Python? Try it!

```text
>>> x = math.sqrt(-2)
```

### Exercise 8: Explore `round`

Explore the `round` function.

a. Play around with the `round` function by executing it on the following inputs:

```text
>>> round(5.7)
>>> round(5)
>>> round(5.0)
>>> round(-13.9)
>>> round(7.91227, 2)
>>> round(7.91227, 3)
>>> round(math.pi, 2)
```

b. Try to implement the `round` functionality yourself without using it directly. In other words, write an expression that rounds a number to the nearest whole number without using `round(...)`.

Hint: The `int(...)` function does something very similar to `round(...)`. Think about how you could use `int()` and the `+` operator to do the same thing as `round(...)`.

### Exercise 9: Elapsed time program

Open [`exercises/ex09_elapsed_time.py`](exercises/ex09_elapsed_time.py) and complete the two functions (the doctests are the spec). If you want to run it interactively, add your own `input()` prompts that ask the user for the start and end times, then print the result.

Note: The seconds have to end up between 0 and 59! Therefore simply subtracting minutes and seconds will not work. Convert each time to seconds first, subtract, and only then convert the difference back — the same take-and-keep pattern as [Exercise 6](#exercise-6-change-dispensing-program), with `//` to take the minutes and `%` to keep what is left.

The full guided exercise flow is hosted in the chapter instructions so your agent can coach interactively.

---

← [Chapter 3: Variables and Statements](../chapter03/reading-03-variables-and-statements.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 5: Functions and Interfaces →](../chapter05/reading-05-functions-and-interfaces.md)

## Attribution

Adapted from Chapter 3 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
