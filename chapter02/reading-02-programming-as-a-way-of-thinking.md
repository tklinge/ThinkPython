# Chapter 2: Programming as a Way of Thinking

**In this chapter:** [What is a program?](#what-is-a-program)
· [Viewing this file in VS Code](#viewing-this-file-in-vs-code)
· [REPL setup in VS Code](#repl-setup-in-vs-code) · [Hello, world!](#hello-world)
· [Arithmetic operators](#arithmetic-operators) · [Expressions](#expressions)
· [Arithmetic functions](#arithmetic-functions) · [Strings](#strings)
· [Values and types](#values-and-types)
· [Formal and natural languages](#formal-and-natural-languages) · [Debugging](#debugging)
· [Glossary](#glossary) · [Exercises](#exercises) · [Attribution](#attribution)

This chapter introduces the core building blocks of Python and the mindset of programming.

Programming is not just about writing code. It is also a way of thinking that combines ideas from:

- Mathematics (formal notation and precision)
- Engineering (design trade-offs and system building)
- Science (observation, hypotheses, and testing)

In this chapter, you will learn how Python represents numbers and strings, how arithmetic expressions work, and how to reason about values and types.

## What is a program?

A program is a sequence of instructions that tells a computer how to perform a computation.

Some computations are numeric (like solving equations), and some are symbolic (like searching text or processing images).

Most programs are built from a small set of ingredients:

- Basic values (numbers, text, and other data)
- Basic operations (arithmetic, comparisons, and transformations)
- Variables (names that refer to values)
- Conditionals (choices based on conditions)
- Repetition (repeating steps)
- Functions (named subroutines you can reuse)
- Inputs and outputs (data going in and results coming out)

Programming is often the process of breaking a complex task into smaller steps until each step is simple and precise.

## Viewing this file in VS Code

If you are reading this file in VS Code, you can render it as formatted text by clicking the **Open Preview** button in the upper-right corner of the editor (it looks like a document with text). This makes headings, code blocks, and lists much easier to read.

To return to the markdown source, click the **Reopen as Source File** button (also in the upper-right corner) or close the preview tab.

## REPL setup in VS Code

**REPL** stands for **Read-Eval-Print Loop**. It is an interactive programming environment that works in a cycle:

1. **Read** — it reads one expression or statement you type.
2. **Eval** — it evaluates (runs) it immediately.
3. **Print** — it prints the result.
4. **Loop** — it waits for your next input.

This is different from running code in a file. When you run a `.py` file, Python executes every line from top to bottom all at once, and you only see output where you explicitly use `print()`. In the REPL, every expression you type is evaluated immediately and its value is shown, usually without `print()`. This makes it ideal for experimenting with one small idea at a time.

To open the Native REPL in VS Code:

1. Press `Ctrl + Shift + P` to open the Command Palette.
2. Type **Terminal REPL** and select **Python: Start Terminal REPL**.
3. Type each example expression and press Enter to evaluate it.

Most examples in this chapter do not require any imports.

## Hello, world!

Traditionally, the first program in a new language displays a short message.

In the REPL, try:

```text
>>> print('Hello, world!')
Hello, world!
```

The quotes mark where the string begins and ends in your code. They are not part of the output.

## Arithmetic operators

An arithmetic operator is a symbol that represents a computation.

```text
>>> 30 + 12
42
>>> 43 - 1
42
>>> 6 * 7
42
>>> 84 / 2
42.0
```

Division with `/` produces a floating-point result, even when the mathematical result is a whole number.

- `int`: numbers with no decimal part
- `float`: numbers that may include a decimal part

Use `//` for integer (floor) division:

```text
>>> 84 // 2
42
>>> 85 // 2
42
```

Use `**` for exponentiation:

```text
>>> 7 ** 2
49
```

In Python, `^` is bitwise XOR, not exponentiation:

```text
>>> 7 ^ 2
5
```

## Expressions

A collection of values and operators is called an expression.

```text
>>> 6 + 6 ** 2
42
>>> 12 + 5 * 6
42
>>> (12 + 5) * 6
102
```

Python follows standard order of operations:

1. Exponentiation
2. Multiplication and division
3. Addition and subtraction

Every expression has a value.

## Arithmetic functions

Python also provides useful numeric functions.

```text
>>> round(42.4)
42
>>> round(42.6)
43
>>> abs(42)
42
>>> abs(-42)
42
```

A function call requires parentheses. If you omit required parentheses in a function call, Python raises a syntax error.

A function name by itself is still a legal expression:

```text
>>> abs
<built-in function abs>
```

## Strings

Strings are sequences of characters.

```text
>>> 'Hello'
'Hello'
>>> "world"
'world'
>>> "it's a small "
"it's a small "
>>> 'Well, '
'Well, '
```

You can concatenate strings with `+`:

```text
>>> 'Well, ' + "it's a small " + 'world.'
"Well, it's a small world."
```

You can repeat strings with `*`:

```text
>>> 'Spam, ' * 4
'Spam, Spam, Spam, Spam, '
```

Use `len` to get string length:

```text
>>> len('Spam')
4
```

Use straight quotes for strings. Backticks and curly quotes are invalid syntax in Python code.

## Values and types

So far we have seen three kinds of values:

- `2` is an integer (`int`)
- `42.0` is a floating-point number (`float`)
- `'Hello'` is a string (`str`)

Use `type` to inspect a value:

```text
>>> type(2)
<class 'int'>
>>> type(42.0)
<class 'float'>
>>> type('Hello, World!')
<class 'str'>
```

You can convert values between types:

```text
>>> int(42.9)
42
>>> float(42)
42.0
>>> int('126') / 3
42.0
>>> float('12.6')
12.6
```

A quoted number is still a string:

```text
>>> '126'
'126'
>>> type('126')
<class 'str'>
```

Trying to use a string as a number without conversion can raise a type error.

Commas inside numeric literals do not produce a single integer in Python:

```text
>>> 1,000,000
(1, 0, 0)
```

Use underscores for readability in large integer literals:

```text
>>> 1_000_000
1000000
```

## Formal and natural languages

Natural languages (like English and Spanish) evolved organically. Formal languages (like math notation and programming languages) are designed for specific purposes.

Key differences:

- Ambiguity: natural language is often ambiguous; formal language aims for one precise meaning.
- Redundancy: natural language is often verbose; formal language is more compact.
- Literalness: natural language uses metaphor and idiom; formal language is literal.

When learning programming, precision in symbols and structure matters. Small punctuation mistakes can completely change meaning.

## Debugging

Programming errors are often called bugs. The process of finding and fixing them is debugging.

Errors come in a few different kinds — **syntax errors**, **runtime errors**, and **logic errors** — and learning to tell them apart is one of the most useful debugging skills you can build. You will meet all three in [Chapter 3](../chapter03/reading-03-variables-and-statements.md).

Debugging can be emotionally difficult. A helpful perspective is to treat the computer like a very fast, very literal assistant:

- Strong at speed and precision
- Weak at context and interpretation

Your role is to break problems into clear steps and test assumptions systematically.

## Glossary

**arithmetic operator**:
A symbol, like `+` and `*`, that denotes arithmetic operations.

**integer**:
A type representing numbers with no fractional or decimal part.

**floating-point**:
A type representing numbers that can include a decimal part.

**integer division**:
The `//` operator that divides and rounds down to an integer.

**expression**:
A combination of values, variables, and operators.

**value**:
A data item such as an integer, float, or string.

**function**:
A named sequence of statements that performs an operation.

**function call**:
An expression that runs a function, using parentheses for arguments.

**syntax error**:
An error in program structure that prevents parsing.

**string**:
A type representing sequences of characters.

**concatenation**:
Joining strings end-to-end.

**type**:
A category of values, such as `int`, `float`, or `str`.

**operand**:
A value an operator acts on.

**natural language**:
A human language that evolved naturally.

**formal language**:
A language designed for a specific purpose, such as programming.

**bug**:
An error in a program.

**debugging**:
The process of finding and correcting errors.

## Exercises

Complete Chapter 2 exercises with a coding agent as your learning partner.

If you prefer, you can first try each prompt on your own in the VS Code Native REPL, then use the agent to check your reasoning.

Suggested workflow:

1. Ask the agent to start "Chapter 2 exercise mode".
2. Work one exercise at a time in the VS Code Python REPL.
3. Ask for hints first, then request a full solution only if needed.
4. For every error, explain what you observed before asking for the fix.

Starter prompt you can paste into chat:

> **"Let's do the Chapter 2 end-of-chapter exercises. Please guide me one step at a time in the REPL, ask me prediction questions first, and use hints before full solutions."**

### Exercise 1: Syntax and error-reading warm-up

Try each of these in the REPL and describe what Python does:

1. In `print('Hello, world!')`, what happens if you remove one parenthesis? What if you remove both?
2. What happens if you remove one quote from a string literal? What if you remove both?
3. What does Python do with `+2` and with `2++2`?
4. What happens with leading zeros like `09` or `011`?
5. What happens if you put two values next to each other with no operator, like `4 2`?

### Exercise 2: Calculator and unit conversion

Use Python as a calculator:

1. How many seconds are there in 42 minutes 42 seconds?
2. How many miles are there in 10 kilometers? (Use 1.61 km per mile.)
3. If you run 10 km in 42:42, what is your average pace (minutes and seconds per mile)?
4. What is your average speed in miles per hour?

### Exercise 3: Explore a complete program (`mission_control.py`)

In this exercise, you will run and explore a complete Python program in [chapter02/examples/mission_control.py](examples/mission_control.py). It is a small "space launch" program built to preview each of the ingredients the chapter listed.

Run it in VS Code and explore the following prompts:

1. Run the program. Type a name for the pilot and a destination. What printed on the screen?
2. What do you think `def countdown(...)` does? What does the line `countdown(3)` do?
3. What role do these pieces play: `input(...)`, `fuel * cost_per_gallon`, `fuel >= 50`, `if enough_fuel:`, and `for count in range(...)`?
4. Change `fuel` to a small number (for example `10`), run it again, and describe what changed.
5. Change `countdown(3)` to `countdown(10)`, run it again, and describe what changed.
6. Add one more `print(...)` line (or change the destination prompt) and describe what changed.

You are not expected to fully understand every line yet. The goal is to practice reading, running, predicting, and discussing code.

The full guided exercise flow is hosted in the chapter instructions so your agent can coach interactively.

---

← [Chapter 1: Setup](../chapter01/reading-01-setup.md) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 3: Variables and Statements →](../chapter03/reading-03-variables-and-statements.md)

## Attribution

Adapted from Chapter 1 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

The worked example program `examples/mission_control.py` was written for this edition.

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
