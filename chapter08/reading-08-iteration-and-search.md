# Chapter 8: Iteration and Search

**In this chapter:** [Loops and strings](#loops-and-strings)
· [Reading the word list](#reading-the-word-list)
· [Updating variables](#updating-variables) · [Looping and counting](#looping-and-counting)
· [The in operator](#the-in-operator) · [Search](#search) · [Doctest](#doctest)
· [Glossary](#glossary) · [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

In 1939 Ernest Vincent Wright published a 50,000 word novel called *Gadsby* that does not contain the letter "e". Since "e" is the most common letter in English, writing even a few words without using it is difficult.

To get a sense of how difficult, in this chapter we'll compute the fraction of English words that have at least one "e".

For that, we'll use `for` statements to loop through the letters in a string and the words in a file, and we'll update variables in a loop to count the number of words that contain an "e".

We'll use the `in` operator to check whether a letter appears in a word, and you'll learn a programming pattern called a **linear search**.

As an exercise, you'll use these tools to solve a word puzzle called "Spelling Bee".

## Loops and strings

In [Chapter 4](../chapter04/reading-04-functions.md) we saw a `for` loop that uses the `range` function to display a sequence of numbers.

```text
>>> for i in range(3):
...     print(i, end=' ')
0 1 2
```

This version uses the keyword argument `end` so the `print` function puts a space after each number rather than a newline.

We can also use a `for` loop to display the letters in a string.

```text
>>> for letter in 'Gadsby':
...     print(letter, end=' ')
G a d s b y
```

Notice that I changed the name of the variable from `i` to `letter`, which provides more information about the value it refers to.
The variable defined in a `for` loop is called the **loop variable**.

Now that we can loop through the letters in a word, we can check whether it contains the letter "e".

```text
>>> for letter in "Gadsby":
...     if letter == 'E' or letter == 'e':
...         print('This word has an "e"')
```

This produces no output because "Gadsby" has no "e".

Before we go on, let's encapsulate that loop in a function.

```python
def has_e() -> None:
    for letter in "Gadsby":
        if letter == 'E' or letter == 'e':
            print('This word has an "e"')
```

And let's make it a pure function that returns `True` if the word contains an "e" and `False` otherwise.

```python
def has_e() -> bool:
    for letter in "Gadsby":
        if letter == 'E' or letter == 'e':
            return True
    return False
```

We can generalize it to take the word as a parameter.

```python
def has_e(word: str) -> bool:
    for letter in word:
        if letter == 'E' or letter == 'e':
            return True
    return False
```

Now we can test it:

```text
>>> has_e('Gadsby')
False

>>> has_e('Emma')
True
```

## Reading the word list

To see how many words contain an "e", we'll need a word list.
The one we'll use is a list of about 114,000 official crossword words; that is, words that are considered valid in crossword puzzles and other word games.

The word list is in a file called `words.txt`.
To read it, we'll use the built-in function `open`, which takes the name of the file as a parameter and returns a **file object** we can use to read the file.

```text
>>> file_object = open('words.txt')
```

The file object provides a function called `readline`, which reads characters from the file until it gets to a newline and returns the result as a string.

```text
>>> file_object.readline()
'aa\n'
```

Notice that the syntax for calling `readline` is different from functions we've seen so far. That's because it is a **method**, which is a function associated with an object.
In this case `readline` is associated with the file object, so we call it using the name of the object, the dot operator, and the name of the method.

The first word in the list is "aa", which is a kind of lava.
The sequence `\n` represents the newline character that separates this word from the next.

The file object keeps track of where it is in the file, so if you call `readline` again, you get the next word:

```text
>>> line = file_object.readline()
>>> line
'aah\n'
```

To remove the newline from the end of the word, we can use `strip`, which is a method associated with strings.

```text
>>> word = line.strip()
>>> word
'aah'
```

`strip` removes whitespace characters — including spaces, tabs, and newlines — from the beginning and end of the string.

You can also use a file object as part of a `for` loop.
This program reads `words.txt` and prints each word, one per line:

```text
>>> for line in open('words.txt'):
...     word = line.strip()
...     print(word)
```

When you run this in the REPL, it prints all 113,783 words. In practice you'd want to limit the output. (Run from the chapter08 folder so the bare filename `words.txt` resolves.)

Now that we can read the word list, the next step is to count them.
For that, we will need the ability to update variables.

## Updating variables

As you may have discovered, it is legal to make more than one assignment to the same variable.
A new assignment makes an existing variable refer to a new value (and stop referring to the old value).

For example, here is an initial assignment that creates a variable.

```text
>>> x = 5
>>> x
5
```

And here is an assignment that changes the value of a variable.

```text
>>> x = 7
>>> x
7
```

The following figure shows what these assignments look like in a state diagram.

```mermaid
flowchart LR
    x["x"]
    five["5"]
    seven["7"]
    x -.-> five
    x --> seven
```

The dotted arrow indicates that `x` no longer refers to `5`.
The solid arrow indicates that it now refers to `7`.

A common kind of assignment is an **update**, where the new value of the variable depends on the old.

```text
>>> x = 7
>>> x = x + 1
>>> x
8
```

This statement means "get the current value of `x`, add one, and assign the result back to `x`."

If you try to update a variable that doesn't exist, you get an error, because Python evaluates the expression on the right before it assigns a value to the variable on the left.

```text
>>> z = z + 1
NameError: name 'z' is not defined
```

Before you can update a variable, you have to **initialize** it, usually with a simple assignment:

```text
>>> z = 0
>>> z = z + 1
>>> z
1
```

Increasing the value of a variable is called an **increment**; decreasing the value is called a **decrement**.
Because these operations are so common, Python provides **augmented assignment operators** that update a variable more concisely.
For example, the `+=` operator increments a variable by the given amount.

```text
>>> z += 2
>>> z
3
```

There are augmented assignment operators for the other arithmetic operators, including `-=` and `*=`.

## Looping and counting

The following program counts the number of words in the word list.

```text
>>> total = 0
>>> for line in open('words.txt'):
...     word = line.strip()
...     total += 1
```

It starts by initializing `total` to `0`.
Each time through the loop, it increments `total` by `1`.
So when the loop exits, `total` refers to the total number of words.

```text
>>> total
113783
```

A variable like this, used to count the number of times something happens, is called a **counter**.

We can add a second counter to the program to keep track of the number of words that contain an "e".

```text
>>> total = 0
>>> count = 0
>>> for line in open('words.txt'):
...     word = line.strip()
...     total = total + 1
...     if has_e(word):
...         count += 1
```

Let's see how many words contain an "e".

```text
>>> count
76162
```

As a percentage of `total`, about two-thirds of the words use the letter "e".

```text
>>> round(count / total * 100, 2)
66.94
```

The second argument to `round` is the number of decimal places to round to.

So you can understand why it's difficult to craft a book without using any such words.

## The in operator

The version of `has_e` we wrote in this chapter is more complicated than it needs to be.
Python provides an operator, `in`, that checks whether a character appears in a string.

```text
>>> word = 'Gadsby'
>>> 'e' in word
False
```

So we can rewrite `has_e` like this.

```python
def has_e(word: str) -> bool:
    if 'E' in word or 'e' in word:
        return True
    else:
        return False
```

And because the conditional of the `if` statement has a boolean value, we can eliminate the `if` statement and return the boolean directly.

```python
def has_e(word: str) -> bool:
    return 'E' in word or 'e' in word
```

We can simplify this function even more using the method `lower`, which converts the letters in a string to lowercase.
Here's an example.

```text
>>> word.lower()
'gadsby'
```

`lower` makes a new string — it does not modify the existing string — so the value of `word` is unchanged.

```text
>>> word
'Gadsby'
```

Here's how we can use `lower` in `has_e`.

```python
def has_e(word: str) -> bool:
    return 'e' in word.lower()
```

```text
>>> has_e('Gadsby')
False

>>> has_e('Emma')
True
```

## Search

Based on this simpler version of `has_e`, let's write a more general function called `uses_any` that takes a second parameter that is a string of letters.
It returns `True` if the word uses any of the letters and `False` otherwise.

```python
def uses_any(word: str, letters: str) -> bool:
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

Here's an example where the result is `True`.

```text
>>> uses_any('banana', 'aeiou')
True
```

And another where it is `False`.

```text
>>> uses_any('apple', 'xyz')
False
```

`uses_any` converts `word` and `letters` to lowercase, so it works with any combination of cases.

```text
>>> uses_any('Banana', 'AEIOU')
True
```

The structure of `uses_any` is similar to `has_e`.
It loops through the letters in `word` and checks them one at a time.
If it finds one that appears in `letters`, it returns `True` immediately.
If it gets all the way through the loop without finding any, it returns `False`.

This pattern is called a **linear search**.
In the exercises at the end of this chapter, you'll write more functions that use this pattern.

## Doctest

In [Chapter 5](../chapter05/reading-05-functions-and-interfaces.md) we used a docstring to document a function — that is, to explain what it does.
It is also possible to use a docstring to *test* a function.
Here's a version of `uses_any` with a docstring that includes tests.

```python
def uses_any(word: str, letters: str) -> bool:
    """Checks if a word uses any of a list of letters.

    >>> uses_any('banana', 'aeiou')
    True
    >>> uses_any('apple', 'xyz')
    False
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

Each test begins with `>>>`, which is used as a prompt in some Python environments to indicate where the user can type code.
In a doctest, the prompt is followed by an expression, usually a function call.
The following line indicates the value the expression should have if the function works correctly.

In the first example, `'banana'` uses `'a'`, so the result should be `True`.
In the second example, `'apple'` does not use any of `'xyz'`, so the result should be `False`.

To run these tests, we have to import the `doctest` module and run a function called `run_docstring_examples`.
To make this function easier to use, we can write a helper function that takes a function object as an argument.

```python
from doctest import run_docstring_examples


def run_doctests(func: object) -> None:
    run_docstring_examples(func, globals(), name=func.__name__)
```

We haven't learned about `globals` and `__name__` yet — you can ignore them.
Now we can test `uses_any` like this.

```text
>>> run_doctests(uses_any)
```

When all tests pass, `run_doctests` produces no output — in that case, no news is good news.

The exercise files in this book use an equivalent built-in runner, `doctest.testmod()`, which runs all the doctests in a module — same idea, less setup.

To see what happens when a test fails, here's an incorrect version of `uses_any`.

```python
def uses_any_incorrect(word: str, letters: str) -> bool:
    """Checks if a word uses any of a list of letters.

    >>> uses_any_incorrect('banana', 'aeiou')
    True
    >>> uses_any_incorrect('apple', 'xyz')
    False
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
        else:
            return False     # INCORRECT!
```

And here's what happens when we test it.

```text
>>> run_doctests(uses_any_incorrect)
**********************************************************************
File "<stdin>", line 4, in uses_any_incorrect
Failed example:
    uses_any_incorrect('banana', 'aeiou')
Expected:
    True
Got:
    False
```

The output starts with the file and line the docstring came from, then includes the example that failed, the value the function was expected to produce, and the value the function actually produced.

Here's what happened: the incorrect function checks only the first letter ('b'), finds it's not in 'aeiou', and immediately returns `False`. But 'banana' does contain 'a', so the correct answer is `True`.

If you are not sure why this test failed, you'll have a chance to debug it as an exercise.

## Glossary

**loop variable:**
A variable defined in the header of a `for` loop.

**file object:**
An object that represents an open file and keeps track of which parts of the file have been read or written.

**method:**
A function that is associated with an object and called using the dot operator.

**update:**
An assignment statement that gives a new value to a variable that already exists, rather than creating a new variable.

**initialize:**
Create a new variable and give it a value.

**increment:**
Increase the value of a variable.

**decrement:**
Decrease the value of a variable.

**counter:**
A variable used to count something, usually initialized to zero and then incremented.

**linear search:**
A computational pattern that searches through a sequence of elements and stops when it finds what it is looking for.

**pass (test):**
If a test runs and the result is as expected, the test passes.

**fail (test):**
If a test runs and the result is not as expected, the test fails.

## Code Exploration

The `examples/` folder has three runnable programs built from this chapter's counting and searching ideas, framed as a detective's case:

- [examples/word_list_report.py](examples/word_list_report.py) is a full census of the case file `words.txt` — a plain counter, running longest/shortest tracking, and the `in` operator. Run it from the chapter08 folder.
- [examples/letter_counter.py](examples/letter_counter.py) is the clue-letter hunt: count a letter's appearances with a counter, then find its first occurrence with a linear search that returns the sentinel value `-1` when the clue is absent.
- [examples/collatz_counter.py](examples/collatz_counter.py) explores the Collatz sequence — a real unsolved mathematical mystery — counting steps with an accumulator and tracking the hardest number under a limit.

The Collatz example (and the input-validation loops) use `while`, the loop Python provides for retrying until a condition is met; this edition doesn't cover it in a dedicated section, so ask your coding assistant to walk you through it. These are worked examples, not exercise solutions.

## Exercises


### Exercise 1: `uses_none`

Open [`exercises/ex01_uses_none.py`](exercises/ex01_uses_none.py) and complete the function.

Note: the outline in the file includes two doctests — add at least one more of your own.

### Exercise 2: `uses_only`

Open [`exercises/ex02_uses_only.py`](exercises/ex02_uses_only.py) and complete the function.

Note: the outline in the file includes two doctests — add at least one more of your own.

### Exercise 3: `uses_all`

Open [`exercises/ex03_uses_all.py`](exercises/ex03_uses_all.py) and complete the function.

Note: the outline in the file includes two doctests — add at least one more of your own.

### Exercise 4: Spelling Bee

*The New York Times* publishes a daily puzzle called "Spelling Bee" that challenges readers to spell as many words as possible using only seven letters, where one of the letters is required.
The words must have at least four letters.

For example, on the day I wrote this, the letters were `ACDLORT`, with `R` as the required letter.
So "color" is an acceptable word, but "told" is not, because it does not use `R`, and "rat" is not because it has only three letters.
Letters can be repeated, so "ratatat" is acceptable.

Open [`exercises/ex04_spelling_bee.py`](exercises/ex04_spelling_bee.py) and complete both functions, `check_word` and `word_score`.
You can use the functions you wrote in previous exercises.

When all of your functions pass their tests, use the following loop to search the word list for acceptable words and add up their scores.

```python
available = 'ACDLORT'
required = 'R'

total = 0

file_object = open('words.txt')
for line in file_object:
    word = line.strip()
    if check_word(word, available, required):
        score = word_score(word, available)
        total = total + score
        print(word, score)

print("Total score", total)
```

Visit the "Spelling Bee" page at <https://www.nytimes.com/puzzles/spelling-bee> and type in the available letters for the day. The letter in the middle is required.

I found a set of letters that spells words with a total score of 5820. Can you beat that? Finding the best set of letters might be too hard — you have to be a realist.

### Exercise 5: Composing functions

You might have noticed that the functions you wrote in the previous exercises had a lot in common.
In fact, they are so similar you can often use one function to write another.

For example, if a word uses none of a set of forbidden letters, that means it doesn't use any. So we can write a version of `uses_none` like this.

```python
def uses_none(word: str, forbidden: str) -> bool:
    """Checks whether a word avoids forbidden letters.

    >>> uses_none('banana', 'xyz')
    True
    >>> uses_none('apple', 'efg')
    False
    >>> uses_none('', 'abc')
    True
    """
    return not uses_any(word, forbidden)
```

Open [`exercises/ex05_composing_functions.py`](exercises/ex05_composing_functions.py) and complete the function.

Hint: There is a similarity between `uses_only` and `uses_all` you can take advantage of. The file includes a working `uses_only` to build on — see if you can write a version of `uses_all` that calls it.

### Exercise 6: `uses_all` from `uses_only`

If you got stuck on the previous question, try asking your coding assistant how to reuse `uses_only` to write `uses_all`. Swap the arguments to see the connection. There's no scaffold for this one — it is the REPL route to Exercise 5.

Use `run_doctests` to check the answer.

### Exercise 7: `uses_all` from `uses_any`

Open [`exercises/ex07_uses_all_from_uses_any.py`](exercises/ex07_uses_all_from_uses_any.py) and complete the function.

The file includes a working `uses_any` to build on. Ask your coding assistant how to reuse `uses_any` to check whether a word uses ALL letters from a required set (allowing repeats). Be sure to test the result!

---

← [Chapter 7: Return Values](../chapter07/reading-07-return-values.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 9: Strings and Regular Expressions →](../chapter09/reading-09-strings-and-regular-expressions.md)

## Attribution

Adapted from Chapter 7 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
