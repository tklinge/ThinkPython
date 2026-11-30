# Chapter 3: Variables and Statements

**In this chapter:** [Variables](#variables) · [State diagrams](#state-diagrams)
· [Variable names](#variable-names) · [The import statement](#the-import-statement)
· [Expressions and statements](#expressions-and-statements)
· [The print function](#the-print-function) · [Arguments](#arguments)
· [Comments](#comments) · [Debugging](#debugging) · [Glossary](#glossary)
· [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

In the previous chapter, we used operators to write expressions that perform arithmetic computations.

In this chapter, you'll learn about variables and statements, the `import` statement, and the `print` function. You'll also encounter more vocabulary used to talk about programs, including "argument" and "module".

> **Tip:** Open a Python REPL in VS Code now and follow along — this chapter has many small expressions that are best understood by running them yourself.

## Variables

A **variable** is a name that refers to a value. To create a variable, we write an **assignment statement** like this:

```text
>>> n = 17
```

An assignment statement has three parts: the name of the variable on the left, the equals operator `=`, and an expression on the right. In this example, the expression is an integer. In the following example, the expression is a floating-point number:

```text
>>> pi = 3.141592653589793
```

And in this example, the expression is a string:

```text
>>> message = 'And now for something completely different'
```

When you run an assignment statement, there is no output. Python creates the variable and gives it a value, but the statement itself has no visible effect. However, after creating a variable, you can use it as an expression:

```text
>>> message
'And now for something completely different'
```

You can also use a variable as part of an expression with arithmetic operators:

```text
>>> n + 25
42
>>> 2 * pi
6.283185307179586
```

And you can use a variable when you call a function:

```text
>>> round(pi)
3
>>> len(message)
42
```

## State diagrams

A common way to represent variables on paper is to write the name with an arrow pointing to its value. For example, after the three assignments above, we could draw:

```mermaid
graph LR
    n["n"] --> v1["17"]
    pi["pi"] --> v2["3.141592653589793"]
    message["message"] --> v3["'And now for something completely different'"]
```

This kind of figure is called a **state diagram** because it shows what state each of the variables is in (think of it as the variable's state of mind). We'll use state diagrams throughout the book to represent a model of how Python stores variables and their values.

> **Note:** If you see "mermaid" code above instead of the visualized diagram, be sure you are viewing the chapter in "Open as Preview" mode instead of looking at the source directly.

## Variable names

Variable names can be as long as you like. They can contain both letters and numbers, but they can't begin with a number. It is legal to use uppercase letters, but it is conventional to use only lower case for variable names.

The only punctuation that can appear in a variable name is the underscore character, `_`. It is often used in names with multiple words, such as `your_name` or `airspeed_of_unladen_swallow`.

If you give a variable an illegal name, you get a syntax error. The wording after `SyntaxError:` depends on your version of Python — recent versions try to say what is wrong — so don't worry if your message doesn't match these word for word. The name `million!` is illegal because it contains punctuation:

```text
>>> million! = 1000000
SyntaxError: invalid syntax
```

`76trombones` is illegal because it starts with a number:

```text
>>> 76trombones = 'big parade'
SyntaxError: invalid decimal literal
```

`class` is also illegal, but it might not be obvious why:

```text
>>> class = 'Self-Defence Against Fresh Fruit'
SyntaxError: invalid syntax
```

It turns out that `class` is a **keyword** — a special word used to specify the structure of a program. Keywords can't be used as variable names.

Here is a complete list of Python's keywords:

```text
False      await      else       import     pass
None       break      except     in         raise
True       class      finally    is         return
and        continue   for        lambda     try
as         def        from       nonlocal   while
assert     del        global     not        with
async      elif       if         or         yield
```

You don't have to memorize this list. In most development environments, keywords are displayed in a different color; if you try to use one as a variable name, you'll know.

## The import statement

In order to use some Python features, you have to **import** them. For example, the following statement imports the `math` module:

```text
>>> import math
```

A **module** is a collection of variables and functions. The math module provides a variable called `pi` that contains the value of the mathematical constant π. We can display its value like this:

```text
>>> math.pi
3.141592653589793
```

To use a variable in a module, you have to use the **dot operator** (`.`) between the name of the module and the name of the variable.

The math module also contains functions. For example, `sqrt` computes square roots:

```text
>>> math.sqrt(25)
5.0
```

And `pow` raises one number to the power of a second number:

```text
>>> math.pow(5, 2)
25.0
```

At this point we've seen two ways to raise a number to a power: we can use the `math.pow` function or the exponentiation operator `**`. Either one is fine, but the operator is used more often than the function.

## Expressions and statements

So far, we've seen a few kinds of expressions. An expression can be a single value, like an integer, floating-point number, or string. It can also be a collection of values and operators. And it can include variable names and function calls. Here's an expression that includes several of these elements:

```text
>>> 19 + n + round(math.pi) * 2
42
```

We have also seen a few kinds of statements. A **statement** is a unit of code that has an effect, but no value. For example, an assignment statement creates a variable and gives it a value, but the statement itself has no value:

```python
n = 17
```

Similarly, an import statement has an effect — it imports a module so we can use the variables and functions it contains — but it has no visible output:

```python
import math
```

Computing the value of an expression is called **evaluation**. Running a statement is called **execution**.

## The print function

When you evaluate an expression, the result is displayed:

```text
>>> n + 1
18
```

That only happens in the REPL, though. In a script, bare expressions are evaluated but not displayed — no matter how many you write, none of them produce output:

```python
n = 17
n + 2
n + 3
```

Running that script prints nothing at all. In script mode, only `print(...)` calls display values — you'll explore this in Exercise 3.

To display more than one value, you can use the `print` function:

```text
>>> print(n + 2)
19
>>> print(n + 3)
20
```

It also works with floating-point numbers and strings:

```text
>>> print('The value of pi is approximately')
The value of pi is approximately
>>> print(math.pi)
3.141592653589793
```

You can also use a sequence of expressions separated by commas:

```text
>>> print('The value of pi is approximately', math.pi)
The value of pi is approximately 3.141592653589793
```

Notice that the `print` function puts a space between the values.

## Arguments

When you call a function, the expression in parentheses is called an **argument**. Some of the functions we've seen so far take only one argument, like `int`:

```text
>>> int('101')
101
```

Some take two, like `math.pow`:

```text
>>> math.pow(5, 2)
25.0
```

Some can take additional arguments that are optional. For example, `int` can take a second argument that specifies the base of the number:

```text
>>> int('101', 2)
5
```

The sequence of digits `101` in base 2 represents the number 5 in base 10.

`round` also takes an optional second argument, which is the number of decimal places to round off to:

```text
>>> round(math.pi, 3)
3.142
```

Some functions can take any number of arguments, like `print`:

```text
>>> print('Any', 'number', 'of', 'arguments')
Any number of arguments
```

If you call a function and provide too many arguments, that's a `TypeError`:

```python
float('123.0', 2)   # TypeError
```

If you provide too few arguments, that's also a `TypeError`:

```python
math.pow(2)   # TypeError
```

And if you provide an argument with a type the function can't handle, that's a `TypeError`, too:

```python
math.sqrt('123')   # TypeError
```

This kind of checking can be annoying when you are getting started, but it helps you detect and correct errors.

## Comments

As programs get bigger and more complicated, they get more difficult to read. Formal languages are dense, and it is often difficult to look at a piece of code and figure out what it is doing and why.

For this reason, it is a good idea to add notes to your programs to explain in natural language what the program is doing. These notes are called **comments**, and they start with the `#` symbol:

```python
# number of seconds in 42:42
seconds = 42 * 60 + 42
```

In this case, the comment appears on a line by itself. You can also put comments at the end of a line:

```python
miles = 10 / 1.61     # 10 kilometers in miles
```

Everything from the `#` to the end of the line is ignored — it has no effect on the execution of the program.

Comments are most useful when they document non-obvious features of the code. It is reasonable to assume that the reader can figure out *what* the code does; it is more useful to explain *why*.

This comment is redundant with the code and useless:

```python
v = 8     # assign 8 to v
```

This comment contains useful information that is not in the code:

```python
v = 8     # velocity in miles per hour
```

Good variable names can reduce the need for comments, but long names can make complex expressions hard to read, so there is a tradeoff.

## Debugging

Three kinds of errors can occur in a program: syntax errors, runtime errors, and semantic errors. It is useful to distinguish between them in order to track them down more quickly.

- **Syntax error**: "Syntax" refers to the structure of a program and the rules about that structure. If there is a syntax error anywhere in your program, Python does not run the program. It displays an error message immediately.

- **Runtime error**: If there are no syntax errors in your program, it can start running. But if something goes wrong, Python displays an error message and stops. This type of error is called a runtime error. It is also called an **exception** because it indicates that something exceptional has happened.

- **Semantic error**: The third type of error is "semantic", which means related to meaning. If there is a semantic error in your program, it runs without generating error messages, but it does not do what you intended. Identifying semantic errors can be tricky because it requires you to work backward by looking at the output of the program and trying to figure out what it is doing.

As we've seen, an illegal variable name is a syntax error:

```python
million! = 1000000   # SyntaxError
```

If you use an operator with a type it doesn't support, that's a runtime error:

```python
'126' / 3   # TypeError
```

Finally, here's an example of a semantic error. Suppose we want to compute the average of `1` and `3`, but we forget about the order of operations and write this:

```text
>>> 1 + 3 / 2
2.5
```

When this expression is evaluated, it does not produce an error message, so there is no syntax error or runtime error. But the result is `2.5`, not the average of `1` and `3` (which is `2`). This is a semantic error because the program runs but it doesn't do what's intended.

## Glossary

**variable:** A name that refers to a value.

**assignment statement:** A statement that assigns a value to a variable.

**state diagram:** A graphical representation of a set of variables and the values they refer to.

**keyword:** A special word used to specify the structure of a program.

**import statement:** A statement that reads a module file so we can use the variables and functions it contains.

**module:** A file that contains Python code, including function definitions and sometimes other statements.

**dot operator:** The operator, `.`, used to access a variable or function in another module by specifying the module name, a dot, and the name.

**evaluate:** Perform the operations in an expression in order to compute a value.

**statement:** One or more lines of code that represent a command or action.

**execute:** Run a statement and do what it says.

**argument:** A value provided to a function when the function is called.

**comment:** Text included in a program that provides information about the program but has no effect on its execution.

**runtime error:** An error that causes a program to display an error message and exit.

**exception:** An error that is detected while the program is running.

**semantic error:** An error that causes a program to do the wrong thing, but not to display an error message.

## Code Exploration

If you want to see this chapter's concepts as a runnable program, try [pizza_party_planner.py](examples/pizza_party_planner.py): it reads a party name and a headcount with `input()`, names every reusable number as a constant, evaluates shopping-list expressions (including a round-up trick with `//`), and prints a report using string concatenation and multi-argument `print`. It's a worked example, not an exercise solution — work through the exercises below in their scaffold files.

## Exercises

Complete Chapter 3 exercises with a coding agent as your learning partner.

If you prefer, you can first try each prompt on your own in the VS Code Python REPL, then use the agent to check your reasoning.

Suggested workflow:

1. Ask the agent to start "Chapter 3 exercise mode".
2. Work one exercise at a time in the VS Code Python REPL.
3. Ask for hints first, then request a full solution only if needed.
4. For every error, explain what you observed before asking for the fix.

Starter prompt you can paste into chat:

> **"Let's do the Chapter 3 exercises."**

### Exercise 1: Assignment and variable experiments

Try each of these in the REPL and describe what Python does:

1. We know `n = 42` is legal. What happens with `42 = n`?
2. What does `x = y = 1` do?
3. What happens if a statement ends with `;`?
4. What happens if a statement ends with `.`?
5. What happens if you use a variable name that does not exist yet?
6. What happens if you assign to a built-in name like `print` and then try calling `print(...)`?

### Exercise 2: Expression, type, and conversion checks

For each prompt, predict first, then test in the REPL:

1. Evaluate `5 * 4 + 3`, `5 * (4 + 3)`, `2 ** 4 - 1`, and `((15 // 2) + 2) * 3`.
2. Evaluate `"Fall" + "Winter" + "Spring"`.
3. Try `num = 4` and then `"The number is " + num`. What error do you get, and why?
4. Fix the previous expression using `str(...)`.
5. Compare results and types for:
    - `5 + 4`
    - `3.14 + 2.7`
    - `4 + 2.7`
    - `15 // 3`
    - `15.0 // 3`
    - `0.1 + 0.2`

### Exercise 3: Script mode and `print` behavior

Open and run [ex03_script_print.py](exercises/ex03_script_print.py).

Then complete these prompts:

1. Why does script mode show output only for `print(...)` calls?
2. Modify the script so the arithmetic expression is displayed.
3. Compare output from `print("This", "print", "has", "multiple", "values")` and string concatenation with `+`.
4. Add one comment that explains *why* a line exists, not just *what* it does.

### Exercise 4: `input`, types, and fixing a bug

The built-in `input(...)` function pauses the program, shows a prompt, and returns whatever the user types **as a string**. You'll learn more about `input` in [Chapter 4](../chapter04/reading-04-functions.md) — for now, just know that it always returns a string.

Open and run [ex04_input_types.py](exercises/ex04_input_types.py).

Then complete these prompts:

1. Enter two numbers. Why does the current program concatenate instead of adding numerically?
2. Explain what type `input(...)` returns.
3. Fix the program by converting inputs to numbers before addition.
4. Test with a non-numeric input and describe the error.
5. Add a small improvement: either clearer prompt text or a comment explaining your conversion step.

### Exercise 5: `total_bill`

Open [ex05_bill_total.py](exercises/ex05_bill_total.py). Write a function called `total_bill` that takes a subtotal, a tax rate, and a tip rate (all floats between 0 and 1) and returns the total amount owed as a float. For example, `total_bill(20.0, 0.10, 0.15)` is `25.0` (20 + 2 tax + 3 tip). The doctests in the file are the spec — fill in the function body and run the file to check your work.

### Exercise 6: `make_greeting`

Open [ex06_greeting.py](exercises/ex06_greeting.py). Write a function called `make_greeting` that takes a name (a string) and returns the string `"Hello, <name>!"` (note the comma and the exclamation mark). For example, `make_greeting("Ada")` is `"Hello, Ada!"`. The doctests in the file are the spec — fill in the function body and run the file to check your work.

### Exercise 7: `celsius_to_fahrenheit`

Open [ex07_celsius_to_fahrenheit.py](exercises/ex07_celsius_to_fahrenheit.py). Write a function called `celsius_to_fahrenheit` that takes a temperature in degrees Celsius (a float) and returns the equivalent temperature in degrees Fahrenheit (a float). The conversion is `Fahrenheit = Celsius * 9 / 5 + 32`. For example, `celsius_to_fahrenheit(0)` is `32.0`. The doctests in the file are the spec — fill in the function body and run the file to check your work.

The full guided exercise flow is hosted in the chapter instructions so your agent can coach interactively.

---

← [Chapter 2: Programming as a Way of Thinking](../chapter02/reading-02-programming-as-a-way-of-thinking.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 4: Functions →](../chapter04/reading-04-functions.md)

## Attribution

Adapted from Chapter 2 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
