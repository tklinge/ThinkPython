# Chapter 7: Return Values

**In this chapter:** [Some functions have return values](#some-functions-have-return-values)
· [And some have None](#and-some-have-none)
· [Return values and conditionals](#return-values-and-conditionals)
· [Incremental development](#incremental-development)
· [Boolean functions](#boolean-functions)
· [Recursion with return values](#recursion-with-return-values)
· [Leap of faith](#leap-of-faith) · [Fibonacci](#fibonacci)
· [Checking types](#checking-types) · [Debugging](#debugging) · [Glossary](#glossary)
· [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

In previous chapters, we've used built-in functions — like `abs` and `round` — and functions in the math module — like `sqrt` and `pow`.
When you call one of these functions, it returns a value you can assign to a variable or use as part of an expression.

The functions we have written so far are different.
Some use the `print` function to display values, and some use turtle functions to draw figures.
But they don't return values we assign to variables or use in expressions.

In this chapter, we'll see how to write functions that return values.

## Some functions have return values

When you call a function like `math.sqrt`, the result is called a **return value**.

```text
>>> import math
>>> math.sqrt(42 / math.pi)
3.656366395715726
```

If you assign the return value to a variable, it doesn't get displayed immediately.

```text
>>> radius = math.sqrt(42 / math.pi)
```

But you can display it later.

```text
>>> radius
3.656366395715726
```

Or you can use the return value as part of an expression.

```text
>>> radius + math.sqrt(42 / math.pi)
7.312732791431452
```

Here's an example of a function that returns a value.

```python
def circle_area(radius: float) -> float:
    area = math.pi * radius**2
    return area
```

`circle_area` takes `radius` as a parameter and computes the area of a circle with that radius.

The last line is a `return` statement that returns the value of `area`.

If we call the function, the return value is produced:

```text
>>> circle_area(radius)
42.00000000000001
```

We can assign the return value to a variable.

```text
>>> a = circle_area(radius)
```

Or use it as part of an expression.

```text
>>> circle_area(radius) + 2 * circle_area(radius / 2)
63.000000000000014
```

Later we can display the value of the variable we assigned the result to.

```text
>>> a
42.00000000000001
```

But we can't access `area`.

```text
>>> area
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
NameError: name 'area' is not defined
```

The `File "..."` line in a traceback names where Python read the code from, so it depends on how you ran it — a saved file shows its own name, a piped run and Python before 3.13 say `<stdin>`, and a current interactive REPL says `<python-input-0>` — but the line worth reading is always the last one.

`area` is a local variable in a function, so we can't access it from outside the function.

## And some have None

If a function doesn't have a `return` statement, it returns `None`, which is a special value like `True` and `False`.
For example, here's the `repeat` function from [Chapter 4](../chapter04/reading-04-functions.md).

```python
def repeat(word: str, n: int) -> None:
    print(word * n)
```

If we call it like this, it displays the first line of the Monty Python song "Finland".

```text
>>> repeat('Finland, ', 3)
Finland, Finland, Finland,
```

This function uses the `print` function to display a string, but it does not use a `return` statement to return a value.
If we assign the result to a variable, it displays the string anyway.

```text
>>> result = repeat('Finland, ', 3)
Finland, Finland, Finland,
```

And if we display the value of the variable, we get nothing shown (in a REPL, `None` is not printed).

```text
>>> result
```

`result` actually has a value, but the REPL doesn't show `None` by default.
However, we can display it like this.

```text
>>> print(result)
None
```

The return value from `repeat` is `None`.

Now here's a function similar to `repeat` except that it has a return value.

```python
def repeat_string(word: str, n: int) -> str:
    return word * n
```

Notice that we can use an expression in a `return` statement, not just a variable.

With this version, we can assign the result to a variable.
When the function runs, it doesn't display anything.

```text
>>> line = repeat_string('Spam, ', 4)
```

But later we can display the value assigned to `line`.

```text
>>> line
'Spam, Spam, Spam, Spam, '
```

A function like this is called a **pure function** because it doesn't display anything or have any other effect — other than returning a value.

## Return values and conditionals

If Python did not provide `abs`, we could write it like this.

```python
def absolute_value(x: float) -> float:
    if x < 0:
        return -x
    else:
        return x
```

If `x` is negative, the first `return` statement returns `-x` and the function ends immediately.
Otherwise, the second `return` statement returns `x` and the function ends.
So this function is correct.

However, if you put `return` statements in a conditional, you have to make sure that every possible path through the program hits a `return` statement.
For example, here's an incorrect version of `absolute_value`.

```python
def absolute_value_wrong(x: float) -> float:
    if x < 0:
        return -x
    if x > 0:
        return x
```

Here's what happens if we call this function with `0` as an argument.

```text
>>> absolute_value_wrong(0)
```

The result is `None` (not displayed). Here's the problem: when `x` is `0`, neither condition is true, and the function ends without hitting a `return` statement, which means that the return value is `None`.

As another example, here's a version of `absolute_value` with an extra `return` statement at the end.

```python
def absolute_value_extra_return(x: float) -> float:
    if x < 0:
        return -x
    else:
        return x

    return 'This is dead code'
```

If `x` is negative, the first `return` statement runs and the function ends.
Otherwise the second `return` statement runs and the function ends.
Either way, we never get to the third `return` statement — so it can never run.

Code that can never run is called **dead code**.
In general, dead code doesn't do any harm, but it often indicates a misunderstanding, and it might be confusing to someone trying to understand the program.

## Incremental development

As you write larger functions, you might find yourself spending more
time debugging.
To deal with increasingly complex programs, you might want to try **incremental development**, which is a way of adding and testing only a small amount of code at a time.

As an example, suppose you want to find the distance between two points represented by the coordinates $(x_1, y_1)$ and $(x_2, y_2)$.
By the Pythagorean theorem, the distance is:

$$\mathrm{distance} = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

The first step is to consider what a `distance` function should look like in Python — that is, what are the inputs (parameters) and what is the output (return value)?

For this function, the inputs are the coordinates of the points.
The return value is the distance.
Immediately you can write an outline of the function:

```python
def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    return 0.0
```

This version doesn't compute distances yet — it always returns zero.
But it is a complete function with a return value, which means that you can test it before you make it more complicated.

To test the new function, we'll call it with sample arguments:

```text
>>> distance(1, 2, 4, 6)
0.0
```

I chose these values so that the horizontal distance is `3` and the
vertical distance is `4`.
That way, the result is `5`, the hypotenuse of a `3-4-5` right triangle. When testing a function, it is useful to know the right answer.

At this point we have confirmed that the function runs and returns a value, and we can start adding code to the body.
A good next step is to find the differences `x2 - x1` and `y2 - y1`.
Here's a version that stores those values in temporary variables and displays them.

```python
def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    dx = x2 - x1
    dy = y2 - y1
    print('dx is', dx)
    print('dy is', dy)
    return 0.0
```

If the function is working, it should display `dx is 3` and `dy is 4`.
The `0.0` on the last line is the return value — this version returns a placeholder, because the real result isn't computed yet.
If the prints are right, we know that the function is getting the right arguments and
performing the first computation correctly. If not, there are only a few
lines to check.

```text
>>> distance(1, 2, 4, 6)
dx is 3
dy is 4
0.0
```

Good so far. Next we compute the sum of squares of `dx` and `dy`:

```python
def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    print('dsquared is: ', dsquared)
    return 0.0
```

Again, we can run the function and check the output, which should be `25` —
and `0.0` again, because the placeholder return value is still there.

```text
>>> distance(1, 2, 4, 6)
dsquared is:  25
0.0
```

Finally, we can use `math.sqrt` to compute the distance:

```python
def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    result = math.sqrt(dsquared)
    print("result is", result)
```

And test it.

```text
>>> distance(1, 2, 4, 6)
result is 5.0
```

The result is correct, but this version of the function displays the result rather than returning it, so the return value is `None`.

We can fix that by replacing the `print` function with a `return` statement.

```python
def distance(x1: float, y1: float, x2: float, y2: float) -> float:
    dx = x2 - x1
    dy = y2 - y1
    dsquared = dx**2 + dy**2
    result = math.sqrt(dsquared)
    return result
```

This version of `distance` is a pure function.
If we call it like this, the result is returned:

```text
>>> distance(1, 2, 4, 6)
5.0
```

And if we assign the result to a variable, nothing extra is displayed.

```text
>>> d = distance(1, 2, 4, 6)
```

The `print` statements we wrote are useful for debugging, but once the function is working, we can remove them.
Code like that is called **scaffolding** because it is helpful for building the program but is not part of the final product.

This example demonstrates incremental development.
The key aspects of this process are:

1. Start with a working program, make small changes, and test after every change.

2. Use variables to hold intermediate values so you can display and check them.

3. Once the program is working, remove the scaffolding.

At any point, if there is an error, you should have a good idea where it is.
Incremental development can save you a lot of debugging time.

## Boolean functions

Functions can return the boolean values `True` and `False`, which is often convenient for encapsulating a complex test in a function.
For example, `is_divisible` checks whether `x` is divisible by `y` with no remainder.

```python
def is_divisible(x: int, y: int) -> bool:
    if x % y == 0:
        return True
    else:
        return False
```

Here's how we use it.

```text
>>> is_divisible(6, 4)
False
```

```text
>>> is_divisible(6, 3)
True
```

Inside the function, the result of the `==` operator is a boolean, so we can write the
function more concisely by returning it directly.

```python
def is_divisible(x: int, y: int) -> bool:
    return x % y == 0
```

Boolean functions are often used in conditional statements.

```text
>>> if is_divisible(6, 2):
...     print('divisible')
divisible
```

It might be tempting to write something like this:

```python
if is_divisible(6, 2) == True:
    print('divisible')
```

But the comparison is unnecessary.

## Recursion with return values

Now that we can write functions with return values, we can write [recursive](../chapter06/reading-06-conditionals-and-recursion.md) functions with return values, and with that capability, we have passed an important threshold — the subset of Python we have is now **Turing complete**, which means that we can perform any computation that can be described by an algorithm.

To demonstrate recursion with return values, we'll evaluate a few recursively defined mathematical functions.
A recursive definition is similar to a circular definition, in the sense that the definition refers to the thing being defined. A truly circular definition is not very useful:

> vorpal: An adjective used to describe something that is vorpal.

If you saw that definition in the dictionary, you might be annoyed.
On the other hand, if you looked up the definition of the factorial function, denoted with the symbol $!$, you might get something like this:

$$\begin{aligned}
0! &= 1 \\
n! &= n~(n-1)!
\end{aligned}$$

This definition says that the factorial of $0$ is $1$, and the factorial of any other value, $n$, is $n$ multiplied by the factorial of $n-1$.

If you can write a recursive definition of something, you can write a Python program to evaluate it.
Following an incremental development process, we'll start with a function that takes `n` as a parameter and always returns `0`.

```python
def factorial(n: int) -> int:
    return 0
```

Now let's add the first part of the definition — if the argument happens to be `0`, all we have to do is return `1`:

```python
def factorial(n: int) -> int:
    if n == 0:
        return 1
    else:
        return 0
```

Now let's fill in the second part — if `n` is not `0`, we have to make a recursive
call to find the factorial of `n-1` and then multiply the result by `n`:

```python
def factorial(n: int) -> int:
    if n == 0:
        return 1
    else:
        recurse = factorial(n-1)
        return n * recurse
```

The flow of execution for this program is similar to the flow of `countdown` in [Chapter 6](../chapter06/reading-06-conditionals-and-recursion.md).
If we call `factorial` with the value `3`:

Since `3` is not `0`, we take the second branch and calculate the factorial
of `n-1`\...

> Since `2` is not `0`, we take the second branch and calculate the
> factorial of `n-1`\...
>
> > Since `1` is not `0`, we take the second branch and calculate the
> > factorial of `n-1`\...
> >
> > > Since `0` equals `0`, we take the first branch and return `1` without
> > > making any more recursive calls.
> >
> > The return value, `1`, is multiplied by `n`, which is `1`, and the
> > result is returned.
>
> The return value, `1`, is multiplied by `n`, which is `2`, and the result
> is returned.

The return value `2` is multiplied by `n`, which is `3`, and the result,
`6`, becomes the return value of the function call that started the whole
process.

The following figure shows the stack diagram for this sequence of function calls:

```mermaid
flowchart TB
    main["__main__"]
    f3["factorial<br/>n = 3<br/>recurse = 2"]
    f2["factorial<br/>n = 2<br/>recurse = 1"]
    f1["factorial<br/>n = 1<br/>recurse = 1"]
    f0["factorial<br/>n = 0"]
    main --> f3 --> f2 --> f1 --> f0
```

The return values are shown being passed back up the stack.
In each frame, the return value is the product of `n` and `recurse`.

In the last frame, the local variable `recurse` does not exist because the branch that creates it does not run.

## Leap of faith

Following the flow of execution is one way to read programs, but it can quickly become overwhelming. An alternative is what I call the "leap of faith". When you come to a function call, instead of following the flow of execution, you *assume* that the function works correctly and returns the right result.

In fact, you are already practicing this leap of faith when you use built-in functions.
When you call `abs` or `math.sqrt`, you don't examine the bodies of those functions — you just assume that they work.

The same is true when you call one of your own functions. For example, earlier we wrote a function called `is_divisible` that determines whether one number is divisible by another. Once we convince ourselves that this function is correct, we can use it without looking at the body again.

The same is true of recursive programs.
When you get to the recursive call, instead of following the flow of execution, you should assume that the recursive call works and then ask yourself, "Assuming that I can compute the factorial of $n-1$, can I compute the factorial of $n$?"
The recursive definition of factorial implies that you can, by multiplying by $n$.

Of course, it's a bit strange to assume that the function works correctly when you haven't finished writing it, but that's why it's called a leap of faith!

## Fibonacci

After `factorial`, the most common example of a recursive function is `fibonacci`, which has the following definition:

$$\begin{aligned}
\mathrm{fibonacci}(0) &= 0 \\
\mathrm{fibonacci}(1) &= 1 \\
\mathrm{fibonacci}(n) &= \mathrm{fibonacci}(n-1) + \mathrm{fibonacci}(n-2)
\end{aligned}$$

Translated into Python, it looks like this:

```python
def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    elif  n == 1:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)
```

If you try to follow the flow of execution here, even for small values of $n$, your head explodes.
But according to the leap of faith, if you assume that the two recursive calls work correctly, you can be confident that the last `return` statement is correct.

As an aside, this way of computing Fibonacci numbers is very inefficient.
In a later chapter I'll explain why and suggest a way to improve it.

## Checking types

What happens if we call `factorial` and give it `1.5` as an argument?

```text
>>> factorial(1.5)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "<stdin>", line 5, in factorial
  File "<stdin>", line 5, in factorial
  ...
RecursionError: maximum recursion depth exceeded
```

It looks like an infinite recursion. How can that be? The function has base cases when `n == 1` or `n == 0`.
But if `n` is not an integer, we can *miss* the base case and recurse forever.

In this example, the initial value of `n` is `1.5`.
In the first recursive call, the value of `n` is `0.5`.
In the next, it is `-0.5`.
From there, it gets smaller (more negative), but it will never be `0`.

To avoid infinite recursion we can use the built-in function `isinstance` to check the type of the argument.
Here's how we check whether a value is an integer.

```text
>>> isinstance(3, int)
True
```

```text
>>> isinstance(1.5, int)
False
```

Now here's a version of `factorial` with error-checking.

```python
def factorial(n: int) -> int | None:
    if not isinstance(n, int):
        print('factorial is only defined for integers.')
        return None
    elif n < 0:
        print('factorial is not defined for negative numbers.')
        return None
    elif n == 0:
        return 1
    else:
        return n * factorial(n-1)
```

First it checks whether `n` is an integer.
If not, it displays an error message and returns `None`.

```text
>>> factorial('crunchy frog')
factorial is only defined for integers.
```

Then it checks whether `n` is negative.
If so, it displays an error message and returns `None`.

```text
>>> factorial(-2)
factorial is not defined for negative numbers.
```

If we get past both checks, we know that `n` is a non-negative integer, so we can be confident the recursion will terminate.
Checking the parameters of a function to make sure they have the correct types and values is called **input validation**.

## Debugging

Breaking a large program into smaller functions creates natural checkpoints for debugging.
If a function is not working, there are three possibilities to consider:

- There is something wrong with the arguments the function is getting — that is, a precondition is violated.

- There is something wrong with the function — that is, a postcondition is violated.

- The caller is doing something wrong with the return value.

To rule out the first possibility, you can add a `print` statement at the beginning of the function that displays the values of the parameters (and maybe their types).
Or you can write code that checks the preconditions explicitly.

If the parameters look good, you can add a `print` statement before each `return` statement and display the return value.
If possible, call the function with arguments that make it easy check the result.

If the function seems to be working, look at the function call to make sure the return value is being used correctly — or used at all!

Adding `print` statements at the beginning and end of a function can help make the flow of execution more visible.
For example, here is a version of `factorial` with print statements:

```python
def factorial(n: int) -> int:
    space = ' ' * (4 * n)
    print(space, 'factorial', n)
    if n == 0:
        print(space, 'returning 1')
        return 1
    else:
        recurse = factorial(n-1)
        result = n * recurse
        print(space, 'returning', result)
        return result
```

`space` is a string of space characters that controls the indentation of
the output. Here is the result of `factorial(3)`:

```text
>>> factorial(3)
             factorial 3
         factorial 2
     factorial 1
 factorial 0
 returning 1
     returning 1
         returning 2
             returning 6
6
```

If you are confused about the flow of execution, this kind of output can be helpful.
It takes some time to develop effective scaffolding, but a little bit of scaffolding can save a lot of debugging.

For practice, ask your coding assistant to debug the return-value functions from this chapter — the one that can end without returning a value, and the one with dead code at the end. Full interactive prompts are in your Copilot instructions.

## Glossary

**return value:**
The result of a function. If a function call is used as an expression, the return value is the value of the expression.

**pure function:**
A function that does not display anything or have any other effect, other than returning a return value.

**dead code:**
Part of a program that can never run, often because it appears after a `return` statement.

**incremental development:**
A program development plan intended to avoid debugging by adding and testing only a small amount of code at a time.

**scaffolding:**
Code that is used during program development but is not part of the final version.

**Turing complete:**
A language, or subset of a language, is Turing complete if it can perform any computation that can be described by an algorithm.

**input validation:**
Checking the parameters of a function to make sure they have the correct types and values.

## Code Exploration

The `examples/` folder has three runnable programs built from this chapter's return-value ideas:

- [examples/hero_map.py](examples/hero_map.py) is a little quest map built from pure functions with return values (`distance`, `circle_area`), a boolean function `is_same_spot` that reuses `distance`'s return value, and the inverse `radius_for_area`.
- [examples/recursive_math.py](examples/recursive_math.py) returns from recursive `factorial` and `fibonacci` functions, with a verbose `factorial` whose print scaffolding makes the flow of execution visible.
- [examples/leap_year.py](examples/leap_year.py) writes boolean functions in the concise `return x % y == 0` form and asks you to enter a year to check.

Run any of them from the VS Code terminal (for example `python3 examples/leap_year.py`) and ask your coding assistant to walk you through the flow before you run. They are worked examples, not exercise solutions.

## Exercises


### Exercise 1: Hypotenuse

Open [`exercises/ex01_hypotenuse.py`](exercises/ex01_hypotenuse.py) and complete the function.

Note: There's a function in the math module called `hypot` that does the same thing, but you should not use it for this exercise!

Hint: Even if you can write the function correctly on the first try, start with a function that always returns `0` and practice making small changes, testing as you go.
When you are done, the function should only return a value — it should not display anything.

### Exercise 2: Is between

Open [`exercises/ex02_is_between.py`](exercises/ex02_is_between.py) and complete the function.

Hint: Try a chained comparison to test whether $y$ is strictly between $x$ and $z$, in either order.

### Exercise 3: Ackermann function

The Ackermann function, $A(m, n)$, is defined:

$$\begin{aligned}
A(m, n) = \begin{cases}
              n+1 & \texttt{if } m = 0 \\
        A(m-1, 1) & \texttt{if } m > 0 \texttt{ and } n = 0 \\
A(m-1, A(m, n-1)) & \texttt{if } m > 0 \texttt{ and } n > 0.
\end{cases}
\end{aligned}$$

Open [`exercises/ex03_ackermann.py`](exercises/ex03_ackermann.py) and complete the function.

What happens if you call `ackermann(5, 5)`?

If you call this function with values bigger than 4, you get a `RecursionError`.

```text
>>> ackermann(5, 5)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  ...
RecursionError: maximum recursion depth exceeded
```

To see why, add a print statement to the beginning of the function to display the values of the parameters, and then run the examples again.

### Exercise 4: Is power

Open [`exercises/ex04_is_power.py`](exercises/ex04_is_power.py) and complete the function.

Hint: You will have to think about the base case — the doctests in the file include a tricky example where $a = 1$.

### Exercise 5: Greatest common divisor

Open [`exercises/ex05_gcd.py`](exercises/ex05_gcd.py) and complete the function.

Hint: Use the observation that $gcd(a, b) = gcd(b, r)$, where $r$ is the remainder when $a$ is divided by $b$, with the base case $gcd(a, 0) = a$.

---

← [Chapter 6: Conditionals and Recursion](../chapter06/reading-06-conditionals-and-recursion.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 8: Iteration and Search →](../chapter08/reading-08-iteration-and-search.md)

## Attribution

Adapted from Chapter 6 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
