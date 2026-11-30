# Chapter 9: Strings and Regular Expressions

**In this chapter:** [A string is a sequence](#a-string-is-a-sequence)
· [String slices](#string-slices) · [Strings are immutable](#strings-are-immutable)
· [String comparison](#string-comparison) · [String methods](#string-methods)
· [Writing files](#writing-files) · [Find and replace](#find-and-replace)
· [Regular expressions](#regular-expressions) · [String substitution](#string-substitution)
· [Debugging](#debugging) · [Glossary](#glossary) · [Code Exploration](#code-exploration)
· [Exercises](#exercises) · [Attribution](#attribution)

Strings are not like integers, floats, and booleans. A string is a **sequence**, which means it contains multiple values in a particular order.
In this chapter we'll see how to access the values that make up a string, and we'll use functions that process strings.

We'll also use regular expressions, which are a powerful tool for finding patterns in a string and performing operations like search and replace.

As an exercise, you'll have a chance to apply these tools to a word game called Wordle.

## A string is a sequence

A string is a sequence of characters. A **character** can be a letter (in almost any alphabet), a digit, a punctuation mark, or white space.

You can select a character from a string with the bracket operator.
This example statement selects character number 1 from `fruit` and
assigns it to `letter`:

```text
>>> fruit = 'banana'
>>> letter = fruit[1]
```

The expression in brackets is an **index**, so called because it *indicates* which character in the sequence to select.
But the result might not be what you expect.

```text
>>> letter
'a'
```

The letter with index `1` is actually the second letter of the string.
An index is an offset from the beginning of the string, so the offset of the first letter is `0`.

```text
>>> fruit[0]
'b'
```

You can think of `'b'` as the 0th letter of `'banana'` — pronounced "zero-eth".

The index in brackets can be a variable.

```text
>>> i = 1
>>> fruit[i]
'a'
```

Or an expression that contains variables and operators.

```text
>>> fruit[i+1]
'n'
```

But the value of the index has to be an integer — otherwise you get a `TypeError`.

```text
>>> fruit[1.5]
TypeError: string indices must be integers, not 'float'
```

As we saw in [Chapter 2](../chapter02/reading-02-programming-as-a-way-of-thinking.md), we can use the built-in function `len` to get the length of a string.

```text
>>> n = len(fruit)
>>> n
6
```

To get the last letter of a string, you might be tempted to write this:

```text
>>> fruit[n]
IndexError: string index out of range
```

But that causes an `IndexError` because there is no letter in `'banana'` with the index 6. Because we started counting at `0`, the six letters are numbered `0` to `5`. To get the last character, you have to subtract `1` from `n`:

```text
>>> fruit[n-1]
'a'
```

But there's an easier way.
To get the last letter in a string, you can use a negative index, which counts backward from the end.

```text
>>> fruit[-1]
'a'
```

The index `-1` selects the last letter, `-2` selects the second to last, and so on.

## String slices

A segment of a string is called a **slice**.
Selecting a slice is similar to selecting a character.

```text
>>> fruit = 'banana'
>>> fruit[0:3]
'ban'
```

The operator `[n:m]` returns the part of the string from the `n`th
character to the `m`th character, including the first but excluding the second.
This behavior is counterintuitive, but it might help to imagine the indices pointing *between* the characters, as in this table:

|   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|:-:|:--|:--|:--|:--|:--|:--|:--|
|   | b | a | n | **a** | **n** | **a** |   |

Each index marks the gap just before the character to its right — so `6` marks the position just after the last character. The bolded letters are the ones `fruit[3:6]` selects: they are the characters between indices `3` and `6`.

For example, the slice `[3:6]` selects the letters `ana`, which means that `6` is legal as part of a slice, but not legal as an index.

If you omit the first index, the slice starts at the beginning of the string.

```text
>>> fruit[:3]
'ban'
```

If you omit the second index, the slice goes to the end of the string:

```text
>>> fruit[3:]
'ana'
```

If the first index is greater than or equal to the second, the result is an **empty string**, represented by two quotation marks:

```text
>>> fruit[3:3]
''
```

An empty string contains no characters and has length 0.

Continuing this example, what do you think `fruit[:]` means? Try it in the REPL and see.

```text
>>> fruit[:]
'banana'
```

## Strings are immutable

It is tempting to use the `[]` operator on the left side of an
assignment, with the intention of changing a character in a string, like this:

```text
>>> greeting = 'Hello, world!'
>>> greeting[0] = 'J'
TypeError: 'str' object does not support item assignment
```

The result is a `TypeError`.
In the error message, the "object" is the string and the "item" is the character
we tried to assign.
For now, an **object** is the same thing as a value, but we will refine that definition later.

The reason for this error is that strings are **immutable**, which means you can't change an existing string.
The best you can do is create a new string that is a variation of the original.

```text
>>> new_greeting = 'J' + greeting[1:]
>>> new_greeting
'Jello, world!'
```

This example concatenates a new first letter onto a slice of `greeting`.
It has no effect on the original string.

```text
>>> greeting
'Hello, world!'
```

## String comparison

The relational operators work on strings. To see if two strings are
equal, we can use the `==` operator.

```text
>>> word = 'banana'
>>> if word == 'banana':
...     print('All right, banana.')
All right, banana.
```

Other relational operations are useful for putting words in alphabetical
order:

```python
def compare_word(word: str) -> None:
    if word < 'banana':
        print(word, 'comes before banana.')
    elif word > 'banana':
        print(word, 'comes after banana.')
    else:
        print('All right, banana.')
```

```text
>>> compare_word('apple')
apple comes before banana.
```

Python does not handle uppercase and lowercase letters the same way
people do. All the uppercase letters come before all the lowercase
letters, so:

```text
>>> compare_word('Pineapple')
Pineapple comes before banana.
```

To solve this problem, we can convert strings to a standard format, such as all lowercase, before performing the comparison.
Keep that in mind if you have to defend yourself against a man armed with a Pineapple.

## String methods

Strings provide methods that perform a variety of useful operations.
A method is similar to a function — it takes arguments and returns a value — but the syntax is different.
For example, the method `upper` takes a string and returns a new string with all uppercase letters.

Instead of the function syntax `upper(word)`, it uses the method syntax `word.upper()`.

```text
>>> word = 'banana'
>>> new_word = word.upper()
>>> new_word
'BANANA'
```

This use of the dot operator specifies the name of the method, `upper`, and the name of the string to apply the method to, `word`.
The empty parentheses indicate that this method takes no arguments.

A method call is called an **invocation**; in this case, we would say that we are invoking `upper` on `word`.

## Writing files

String operators and methods are useful for reading and writing text files.
As an example, we'll work with the text of *Dracula*, a novel by Bram Stoker that is available from Project Gutenberg ([https://www.gutenberg.org/ebooks/345](https://www.gutenberg.org/ebooks/345)).

We'll use the bundled plain text file `pg345.txt`, which we can open for reading like this:

```text
>>> reader = open('pg345.txt')
```

In addition to the text of the book, this file contains a section at the beginning with information about the book and a section at the end with information about the license.
Before we process the text, we can remove this extra material by finding the special lines at the beginning and end that begin with `'***'`.

The following function takes a line and checks whether it is one of the special lines.
It uses the `startswith` method, which checks whether a string starts with a given sequence of characters.

```python
def is_special_line(line: str) -> bool:
    return line.startswith('*** ')
```

We can use this function to loop through the lines in the file and print only the special lines.

```text
>>> for line in reader:
...     if is_special_line(line):
...         print(line.strip())
*** START OF THE PROJECT GUTENBERG EBOOK DRACULA ***
*** END OF THE PROJECT GUTENBERG EBOOK DRACULA ***
```

Now let's create a new file, called `pg345_cleaned.txt`, that contains only the text of the book.
In order to loop through the book again, we have to open it again for reading.
And, to write a new file, we can open it for writing.

```text
>>> reader = open('pg345.txt')
>>> writer = open('pg345_cleaned.txt', 'w')
```

`open` takes an optional parameter that specifies the "mode" — in this example, `'w'` indicates that we're opening the file for writing.
If the file doesn't exist, it will be created; if it already exists, the contents will be replaced.

As a first step, we'll loop through the file until we find the first special line.

```text
>>> for line in reader:
...     if is_special_line(line):
...         break
```

The `break` statement "breaks" out of the loop — that is, it causes the loop to end immediately, before we get to the end of the file.

When the loop exits, `line` contains the special line that made the conditional true.

```text
>>> line
'*** START OF THE PROJECT GUTENBERG EBOOK DRACULA ***\n'
```

Because `reader` keeps track of where it is in the file, we can use a second loop to pick up where we left off.

The following loop reads the rest of the file, one line at a time.
When it finds the special line that indicates the end of the text, it breaks out of the loop.
Otherwise, it writes the line to the output file.

```text
>>> for line in reader:
...     if is_special_line(line):
...         break
...     writer.write(line)
```

When this loop exits, `line` contains the second special line.

```text
>>> line
'*** END OF THE PROJECT GUTENBERG EBOOK DRACULA ***\n'
```

At this point `reader` and `writer` are still open, which means we could keep reading lines from `reader` or writing lines to `writer`.
To indicate that we're done, we can close both files by invoking the `close` method.

```text
>>> reader.close()
>>> writer.close()
```

To check whether this process was successful, we can read the first few lines from the new file we just created.

```text
>>> for line in open('pg345_cleaned.txt'):
...     line = line.strip()
...     if len(line) > 0:
...         print(line)
...     if line.endswith('Stoker'):
...         break
DRACULA
_by_
Bram Stoker
```

The underscores around *by* are Project Gutenberg's way of marking italics.

The `endswith` method checks whether a string ends with a given sequence of characters.

## Find and replace

In the Icelandic translation of *Dracula* from 1901, the name of one of the characters was changed from "Jonathan" to "Thomas".
To make this change in the English version, we can loop through the book, use the `replace` method to replace one name with another, and write the result to a new file.

We'll start by counting the lines in the cleaned version of the file.

```text
>>> total = 0
>>> for line in open('pg345_cleaned.txt'):
...     total += 1
>>> total
15475
```

To see whether a line contains "Jonathan", we can use the `in` operator, which checks whether this sequence of characters appears anywhere in the line.

```text
>>> total = 0
>>> for line in open('pg345_cleaned.txt'):
...     if 'Jonathan' in line:
...         total += 1
>>> total
199
```

There are 199 lines that contain the name, but that's not quite the total number of times it appears, because it can appear more than once in a line.
To get the total, we can use the `count` method, which returns the number of times a sequence appears in a string.

```text
>>> total = 0
>>> for line in open('pg345_cleaned.txt'):
...     total += line.count('Jonathan')
>>> total
200
```

Now we can replace `'Jonathan'` with `'Thomas'` like this:

```text
>>> writer = open('pg345_replaced.txt', 'w')
>>> for line in open('pg345_cleaned.txt'):
...     line = line.replace('Jonathan', 'Thomas')
...     writer.write(line)
>>> writer.close()
```

The result is a new file called `pg345_replaced.txt` that contains a version of *Dracula* where Jonathan Harker is called Thomas.
We close `writer` before reading the new file: Python holds written data in a buffer for a while, so a file you haven't closed yet might not be complete on disk.

```text
>>> total = 0
>>> for line in open('pg345_replaced.txt'):
...     total += line.count('Thomas')
>>> total
207
```

The count is a little higher than the 200 occurrences of `Jonathan` because "Thomas" is also the name of another character in the book.

## Regular expressions

If we know exactly what sequence of characters we're looking for, we can use the `in` operator to find it and the `replace` method to replace it.
But there is another tool, called a **regular expression** that can also perform these operations — and a lot more.

To demonstrate, I'll start with a simple example and we'll work our way up.
Suppose, again, that we want to find all lines that contain a particular word.
For a change, let's look for references to the titular character of the book, Count Dracula.
Here's a line that mentions him.

```text
>>> text = "I am Dracula; and I bid you welcome, Mr. Harker, to my house."
```

And here's the **pattern** we'll use to search.

```text
>>> pattern = 'Dracula'
```

A module called `re` provides functions related to regular expressions.
We can import it like this and use the `search` function to check whether the pattern appears in the text.

```text
>>> import re
>>> result = re.search(pattern, text)
>>> result
<re.Match object; span=(5, 12), match='Dracula'>
```

If the pattern appears in the text, `search` returns a `Match` object that contains the results of the search.
Among other information, it has a variable named `string` that contains the text that was searched.

```text
>>> result.string
'I am Dracula; and I bid you welcome, Mr. Harker, to my house.'
```

It also provides a method called `group` that returns the part of the text that matched the pattern.

```text
>>> result.group()
'Dracula'
```

And it provides a method called `span` that returns the index in the text where the pattern starts and ends.

```text
>>> result.span()
(5, 12)
```

If the pattern doesn't appear in the text, the return value from `search` is `None`.

```text
>>> result = re.search('Count', text)
>>> print(result)
None
```

So we can check whether the search was successful by checking whether the result is `None`.

```text
>>> result is None
True
```

Putting all that together, here's a function that loops through the lines in the book until it finds one that matches the given pattern, and returns the `Match` object.

```python
def find_first(pattern: str) -> re.Match | None:
    for line in open('pg345_cleaned.txt'):
        result = re.search(pattern, line)
        if result is not None:
            return result
```

We can use it to find the first mention of a character.

```text
>>> result = find_first('Harker')
>>> result.string
'CHAPTER I. Jonathan Harker’s Journal\n'
```

For this example, we didn't have to use regular expressions — we could have done the same thing more easily with the `in` operator.
But regular expressions can do things the `in` operator cannot.

For example, if the pattern includes the vertical bar character, `'|'`, it can match either the sequence on the left or the sequence on the right.
Suppose we want to find the first mention of Mina Murray in the book, but we are not sure whether she is referred to by first name or last.
We can use the following pattern, which matches either name.

```text
>>> pattern = 'Mina|Murray'
>>> result = find_first(pattern)
>>> result.string
'CHAPTER V. Letters—Lucy and Mina\n'
```

We can use a pattern like this to see how many times a character is mentioned by either name.
Here's a function that loops through the book and counts the number of lines that match the given pattern.

```python
def count_matches(pattern: str) -> int:
    count = 0
    for line in open('pg345_cleaned.txt'):
        result = re.search(pattern, line)
        if result is not None:
            count += 1
    return count
```

Now let's see how many times Mina is mentioned.

```text
>>> count_matches('Mina|Murray')
229
```

The special character `'^'` matches the beginning of a string, so we can find a line that starts with a given pattern.

```text
>>> result = find_first('^Dracula')
>>> result.string
'Dracula, jumping to his feet, said:--\n'
```

And the special character `'$'` matches the end of a string, so we can find a line that ends with a given pattern (ignoring the newline at the end).

```text
>>> result = find_first('Harker$')
>>> result.string
'by five o’clock, we must start off; for it won’t do to leave Mrs. Harker\n'
```

## String substitution

Bram Stoker was born in Ireland, and when *Dracula* was published in 1897, he was living in England.
So we would expect him to use the British spelling of words like "centre" and "colour".
To check, we can use the following pattern, which matches either "centre" or the American spelling "center".

```text
>>> pattern = 'cent(er|re)'
```

In this pattern, the parentheses enclose the part of the pattern the vertical bar applies to.
So this pattern matches a sequence that starts with `'cent'` and ends with either `'er'` or `'re'`.

```text
>>> result = find_first(pattern)
>>> result.string
'horseshoe of the Carpathians, as if it were the centre of some sort of\n'
```

As expected, he used the British spelling.

We can also check whether he used the British spelling of "colour".
The following pattern uses the special character `'?'`, which means that the previous character is optional.

```text
>>> pattern = 'colou?r'
```

This pattern matches either "colour" with the `'u'` or "color" without it.

```text
>>> result = find_first(pattern)
>>> line = result.string
>>> line
'undergarment with long double apron, front, and back, of coloured stuff\n'
```

Again, as expected, he used the British spelling.

Now suppose we want to produce an edition of the book with American spellings.
We can use the `sub` function in the `re` module, which does **string substitution**.

```text
>>> re.sub(pattern, 'color', line)
'undergarment with long double apron, front, and back, of colored stuff\n'
```

The first argument is the pattern we want to find and replace, the second is what we want to replace it with, and the third is the string we want to search.
In the result, you can see that "colour" has been replaced with "color".

## Debugging

When you are reading and writing files, debugging can be tricky.

When you are working with large files, debugging can be difficult because there might be too much output to check by hand.
A good debugging strategy is to start with just part of the file, get the program working, and then run it with the whole file.

If you are working in VS Code, you can use the terminal to view parts of a file. For example, the `head` command shows the first few lines of a file, and `tail` shows the last few lines. You can run these commands from the VS Code integrated terminal:

```bash
head pg345_cleaned.txt
tail pg345_cleaned.txt
```

You can also use `head` with the redirect operator (`>`) to create a smaller test file:

```bash
head -100 pg345_cleaned.txt > pg345_cleaned_100_lines.txt
```

This command reads the first 100 lines from `pg345_cleaned.txt` and writes them to a file called `pg345_cleaned_100_lines.txt`.

Note: The shell commands `head` and `tail` are not available on all operating systems.
If they don't work for you, you can write similar functions in Python.
See Exercise 2 at the end of this chapter.

## Glossary

**sequence:**
 An ordered collection of values where each value is identified by an integer index.

**character:**
An element of a string, including letters, numbers, and symbols.

**index:**
 An integer value used to select an item in a sequence, such as a character in a string. In Python indices start from `0`.

**slice:**
 A part of a string specified by a range of indices.

**empty string:**
A string that contains no characters and has length `0`.

**object:**
 Something a variable can refer to. An object has a type and a value.

**immutable:**
If the elements of an object cannot be changed, the object is immutable.

**invocation:**
 An expression — or part of an expression — that calls a method.

**regular expression:**
A sequence of characters that defines a search pattern.

**pattern:**
A rule that specifies the requirements a string has to meet to constitute a match.

**string substitution:**
Replacement of a string, or part of a string, with another string.

**shell command:**
A statement in a shell language, which is a language used to interact with an operating system.

## Code Exploration

The `examples/` folder has two runnable programs built from this chapter's string ideas, framed as a night's work on the copy desk of a newspaper:

- [examples/night_desk_report.py](examples/night_desk_report.py) is the desk triaging the manuscript that landed on it: it rebuilds `pg345_cleaned.txt` with the reading's own cleaning step, then reports the total number of lines, the longest line, and where `Jonathan` appears — file reading combined with [Chapter 8](../chapter08/reading-08-iteration-and-search.md) counters and the search pattern. Run it from the chapter09 folder.
- [examples/house_style.py](examples/house_style.py) is the style desk working over a page of classified ads with `re.search` and `re.sub`: the `|` alternation, the `^` and `$` anchors, and the find-and-replace patterns from the Dracula walkthrough (`cent(er|re)` and `colou?r`).

These are worked examples, not exercise solutions.

## Exercises

### Exercise 1: regex exploration (coding assistant)

For practice, ask your coding assistant to generate regular expressions for phone numbers, street addresses, or full names. Also ask it about Python's raw strings (`r"..."`). Full interactive prompts are in your Copilot instructions.

### Exercise 2: `head` function

Open [`exercises/ex02_head.py`](exercises/ex02_head.py) and complete the function.

Consider asking your coding assistant for help (but tell it not to use a `with` statement or a `try` statement).

The test examples in the file's docstring require `pg345_cleaned.txt`, which you created in the [Writing files](#writing-files) section.

### Exercise 3: Wordle `check_word`

"Wordle" is an online word game where the objective is to guess a five-letter word in six or fewer attempts.
Each attempt has to be recognized as a word, not including proper nouns.
After each attempt, you get information about which of the letters you guessed appear in the target word, and which ones are in the correct position.

For example, suppose the target word is `MOWER` and you guess `TRIED`.
You would learn that `E` is in the word and in the correct position, `R` is in the word but not in the correct position, and `T`, `I`, and `D` are not in the word.

As a different example, suppose you have guessed the words `SPADE` and `CLERK`, and you've learned that `E` is in the word, but not in either of those positions, and none of the other letters appear in the word.
Of the words in the word list, how many could be the target word?

Open [`exercises/ex03_wordle_check_word.py`](exercises/ex03_wordle_check_word.py) and complete the function.

You can use any of the functions from the previous chapter, like `uses_any`.

```python
def uses_any(word: str, letters: str) -> bool:
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False
```

You can use the following loop to test your function.

```python
for line in open('words.txt'):
    word = line.strip()
    if len(word) == 5 and check_word(word):
        print(word)
```

### Exercise 4: Wordle `check_word2`

Continuing the previous exercise, suppose you guess the word `TOTEM` and learn that the `E` is *still* not in the right place, but the `M` is.

Open [`exercises/ex04_wordle_check_word2.py`](exercises/ex04_wordle_check_word2.py) and complete the function.

Use the same test loop as the previous exercise (calling `check_word2` instead of `check_word`). How many words are left?

### Exercise 5: _The Count of Monte Cristo_ — counting repetition

*The Count of Monte Cristo* is a novel by Alexandre Dumas that is considered a classic.
Nevertheless, in the introduction of an English translation of the book, the writer Umberto Eco confesses that he found the book to be "one of the most badly written novels of all time".

In particular, he says it is "shameless in its repetition of the same adjective," and mentions in particular the number of times "its characters either shudder or turn pale."

To see whether his objection is valid, count the number of lines that contain the word `pale` in any form, including `pale`, `pales`, `paled`, and `paleness`, as well as the related word `pallor`.
Use a single regular expression that matches any of these words.
As an additional challenge, make sure that it doesn't match any other words, like `impale` — you might want to ask your coding assistant for help.

Open [`exercises/ex05_monte_cristo.py`](exercises/ex05_monte_cristo.py) and complete the function.

The following function reads a Project Gutenberg file and writes a cleaned version that contains only the text of the book (without the header and footer metadata).

```python
def clean_file(input_file: str, output_file: str) -> None:
    reader = open(input_file)
    writer = open(output_file, 'w')

    for line in reader:
        if is_special_line(line):
            break

    for line in reader:
        if is_special_line(line):
            break
        writer.write(line)

    reader.close()
    writer.close()

clean_file('pg1184.txt', 'pg1184_cleaned.txt')
```

After cleaning the file, run the doctest in the exercise file to count the number of lines that match your regular expression. By this count, these words appear on `223` lines of the book, so Mr. Eco might have a point.

---

← [Chapter 8: Iteration and Search](../chapter08/reading-08-iteration-and-search.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 10: Lists →](../chapter10/reading-10-lists.md)

## Attribution

Adapted from Chapter 8 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
