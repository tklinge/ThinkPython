# Chapter 2: Programming as a Way of Thinking

This chapter introduces the core building blocks of Python and the mindset of programming.

Programming is not just about writing code. It is also a way of thinking that combines ideas from:

- Mathematics (formal notation and precision)
- Engineering (design trade-offs and system building)
- Science (observation, hypotheses, and testing)

In this chapter, you will learn how Python represents numbers and strings, how arithmetic expressions work, and how to reason about values and types.

## Viewing this file in VS Code

If you are reading this file in VS Code, you can render it as formatted text by clicking the **Open Preview** button in the upper-right corner of the editor (it looks like a document with text). This makes headings, code blocks, and lists much easier to read.

To return to the markdown source, click the **Reopen as Source File** button (also in the upper-right corner) or close the preview tab.

## REPL setup in VS Code

**REPL** stands for **Read-Eval-Print Loop**. It is an interactive programming environment that works in a cycle:

1. **Read** — it reads one expression or statement you type.
2. **Eval** — it evaluates (runs) it immediately.
3. **Print** — it prints the result.
4. **Loop** — it waits for your next input.

This is different from running code in a file. When you run a `.py` file, Python executes every line from top to bottom all at once, and you only see output where you explicitly use `print()`. In the REPL, every expression you type is evaluated immediately and its value is shown — no `print()` needed. This makes it ideal for experimenting with one small idea at a time.

To open the Native REPL in VS Code:

1. Press `Ctrl + Shift + P` to open the Command Palette.
2. Type **Native REPL** and select **Python: Start Native REPL**.
3. Type each example expression and press Enter to evaluate it.

Most examples in this chapter do not require any imports.

## Arithmetic operators

An arithmetic operator is a symbol that represents a computation.

```python
30 + 12
43 - 1
6 * 7
84 / 2
```

Division with `/` produces a floating-point result, even when the mathematical result is a whole number.

- `int`: numbers with no decimal part
- `float`: numbers that may include a decimal part

Use `//` for integer (floor) division:

```python
84 // 2
85 // 2
```

Use `**` for exponentiation:

```python
7 ** 2
```

In Python, `^` is bitwise XOR, not exponentiation:

```python
7 ^ 2
```

## Expressions

A collection of values and operators is called an expression.

```python
6 + 6 ** 2
12 + 5 * 6
(12 + 5) * 6
```

Python follows standard order of operations:

1. Exponentiation
2. Multiplication and division
3. Addition and subtraction

Every expression has a value.

## Arithmetic functions

Python also provides useful numeric functions.

```python
round(42.4)
round(42.6)
abs(42)
abs(-42)
```

A function call requires parentheses:

```python
abs(42)
```

If you omit required parentheses in a function call, Python raises a syntax error.

A function name by itself is still a legal expression:

```python
abs
```

## Strings

Strings are sequences of characters.

```python
'Hello'
"world"
"it's a small "
'Well, '
```

You can concatenate strings with `+`:

```python
'Well, ' + "it's a small " + 'world.'
```

You can repeat strings with `*`:

```python
'Spam, ' * 4
```

Use `len` to get string length:

```python
len('Spam')
```

Use straight quotes for strings. Backticks and curly quotes are invalid syntax in Python code.

## Values and types

So far we have seen three kinds of values:

- `2` is an integer (`int`)
- `42.0` is a floating-point number (`float`)
- `'Hello'` is a string (`str`)

Use `type` to inspect a value:

```python
type(2)
type(42.0)
type('Hello, World!')
```

You can convert values between types:

```python
int(42.9)
float(42)
int('126') / 3
float('12.6')
```

A quoted number is still a string:

```python
'126'
type('126')
```

Trying to use a string as a number without conversion can raise a type error.

Commas inside numeric literals do not produce a single integer in Python:

```python
1,000,000
```

Use underscores for readability in large integer literals:

```python
1_000_000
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

Suggested workflow:

1. Ask the agent to start "Chapter 2 exercise mode".
2. Work one exercise at a time in the VS Code Python REPL.
3. Ask for hints first, then request a full solution only if needed.
4. For every error, explain what you observed before asking for the fix.

Starter prompt you can paste into chat:

"Let's do the Chapter 2 end-of-chapter exercises. Please guide me one step at a time in the REPL, ask me prediction questions first, and use hints before full solutions."

The complete exercise set is intentionally hosted in the chapter instructions so your agent can run it as an interactive coaching flow.

## Attribution

Think Python, 3rd edition (original work) by [Allen B. Downey](https://allendowney.com)

Original source: [Think Python: 3rd Edition](https://allendowney.github.io/ThinkPython/index.html)

Original copyright: Copyright 2024 [Allen B. Downey](https://allendowney.com)

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)
Adaptation notes: chapter-specific modifications pending.
Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
Updated: 2026-06-26
