# Chapter 10: Lists

**In this chapter:** [A list is a sequence](#a-list-is-a-sequence)
· [Lists are mutable](#lists-are-mutable) · [List slices](#list-slices)
· [List operations](#list-operations) · [List methods](#list-methods)
· [Lists and strings](#lists-and-strings)
· [Looping through a list](#looping-through-a-list) · [Sorting lists](#sorting-lists)
· [Objects and values](#objects-and-values) · [Aliasing](#aliasing)
· [List arguments](#list-arguments) · [Making a word list](#making-a-word-list)
· [Debugging](#debugging) · [Glossary](#glossary) · [Code Exploration](#code-exploration)
· [Exercises](#exercises) · [Attribution](#attribution)

This chapter presents one of Python's most useful built-in types, lists.
You will also learn more about [objects](../chapter09/reading-09-strings-and-regular-expressions.md) and what can happen when multiple variables refer to the same object.

In the exercises at the end of the chapter, we'll make a word list and use it to search for special words like palindromes and anagrams.

## A list is a [sequence](../chapter09/reading-09-strings-and-regular-expressions.md)

Like a string, a **list** is a sequence of values. In a string, the
values are characters; in a list, they can be any type.
The values in a list are called **elements**.

There are several ways to create a new list; the simplest is to enclose the elements in square brackets (`[` and `]`).
For example, here is a list of two integers.

```text
>>> numbers = [42, 123]
```

And here's a list of three strings.

```text
>>> cheeses = ['Cheddar', 'Edam', 'Gouda']
```

The elements of a list don't have to be the same type.
The following list contains a string, a float, an integer, and even another list.

```text
>>> t = ['spam', 2.0, 5, [10, 20]]
```

A list within another list is **nested**.

A list that contains no elements is called an empty list; you can create
one with empty brackets, `[]`.

```text
>>> empty = []
```

The `len` function returns the length of a list.

```text
>>> len(cheeses)
3
```

The length of an empty list is `0`.

```text
>>> len(empty)
0
```

The following figure shows the state diagram for `cheeses`, `numbers` and `empty`.

```mermaid
flowchart LR
    cheeses["cheeses"] --> c["list<br/>[0: 'Cheddar', 1: 'Edam', 2: 'Gouda']"]
    numbers["numbers"] --> n["list<br/>[0: 42, 1: 123]"]
    empty["empty"] --> e["list<br/>[]"]
```

Lists are represented by boxes with the word "list" outside and the numbered elements of the list inside.

## Lists are mutable

To read an element of a list, we can use the bracket operator.
The index of the first element is `0`.

```text
>>> cheeses[0]
'Cheddar'
```

Unlike strings, lists are mutable. When the bracket operator appears on
the left side of an assignment, it identifies the element of the list
that will be assigned.

```text
>>> numbers[1] = 17
>>> numbers
[42, 17]
```

The second element of `numbers`, which used to be `123`, is now `17`.

List indices work the same way as string indices:

- Any integer expression can be used as an index.

- If you try to read or write an element that does not exist, you get
  an `IndexError`.

- If an index has a negative value, it counts backward from the end of
  the list.

The `in` operator works on lists — it checks whether a given element appears anywhere in the list.

```text
>>> 'Edam' in cheeses
True
```

```text
>>> 'Wensleydale' in cheeses
False
```

Although a list can contain another list, the nested list still counts as a single element — so in the following list, there are only four elements.

```text
>>> t = ['spam', 2.0, 5, [10, 20]]
>>> len(t)
4
```

And `10` is not considered to be an element of `t` because it is an element of a nested list, not `t`.

```text
>>> 10 in t
False
```

## List slices

The slice operator works on lists the same way it works on strings.
The following example selects the second and third elements from a list of four letters.

```text
>>> letters = ['a', 'b', 'c', 'd']
>>> letters[1:3]
['b', 'c']
```

If you omit the first index, the slice starts at the beginning.

```text
>>> letters[:2]
['a', 'b']
```

If you omit the second, the slice goes to the end.

```text
>>> letters[2:]
['c', 'd']
```

So if you omit both, the slice is a copy of the whole list.

```text
>>> letters[:]
['a', 'b', 'c', 'd']
```

Another way to copy a list is to use the `list` function.

```text
>>> list(letters)
['a', 'b', 'c', 'd']
```

Because `list` is the name of a built-in function, you should avoid using it as a variable name.

## List operations

The `+` operator concatenates lists.

```text
>>> t1 = [1, 2]
>>> t2 = [3, 4]
>>> t1 + t2
[1, 2, 3, 4]
```

The `*` operator repeats a list a given number of times.

```text
>>> ['spam'] * 4
['spam', 'spam', 'spam', 'spam']
```

No other mathematical operators work with lists, but the built-in function `sum` adds up the elements.

```text
>>> sum(t1)
3
```

And `min` and `max` find the smallest and largest elements.

```text
>>> min(t1)
1
```

```text
>>> max(t2)
4
```

## List methods

Python provides methods that operate on lists. For example, `append`
adds a new element to the end of a list:

```text
>>> letters.append('e')
>>> letters
['a', 'b', 'c', 'd', 'e']
```

`extend` takes a list as an argument and appends all of the elements:

```text
>>> letters.extend(['f', 'g'])
>>> letters
['a', 'b', 'c', 'd', 'e', 'f', 'g']
```

There are two methods that remove elements from a list.
If you know the index of the element you want, you can use `pop`.

```text
>>> t = ['a', 'b', 'c']
>>> t.pop(1)
'b'
```

The return value is the element that was removed.
And we can confirm that the list has been modified.

```text
>>> t
['a', 'c']
```

If you know the element you want to remove (but not the index), you can use `remove`:

```text
>>> t = ['a', 'b', 'c']
>>> t.remove('b')
```

The return value from `remove` is `None`, and the REPL displays nothing for a return value of `None`.
But we can confirm that the list has been modified.

```text
>>> t
['a', 'c']
```

If the element you ask for is not in the list, that's a `ValueError`.

```text
>>> t.remove('d')
ValueError: list.remove(x): x not in list
```

Two more methods look for elements in a list.
`index` returns the position of the first occurrence of an element:

```text
>>> t = ['red', 'green', 'blue']
>>> t.index('green')
1
```

And `count` returns how many times an element appears:

```text
>>> t.count('green')
1
```

## Lists and strings

A string is a sequence of characters and a list is a sequence of values,
but a list of characters is not the same as a string.
To convert from a string to a list of characters, you can use the `list` function.

```text
>>> s = 'spam'
>>> t = list(s)
>>> t
['s', 'p', 'a', 'm']
```

The `list` function breaks a string into individual letters.
If you want to break a string into words, you can use the `split` method:

```text
>>> s = 'pining for the fjords'
>>> t = s.split()
>>> t
['pining', 'for', 'the', 'fjords']
```

An optional argument called a **delimiter** specifies which characters to use as word boundaries. The following example uses a hyphen as a delimiter.

```text
>>> s = 'ex-parrot'
>>> t = s.split('-')
>>> t
['ex', 'parrot']
```

If you have a list of strings, you can concatenate them into a single string using `join`.
`join` is a string method, so you have to invoke it on the delimiter and pass the list as an argument.

```text
>>> delimiter = ' '
>>> t = ['pining', 'for', 'the', 'fjords']
>>> s = delimiter.join(t)
>>> s
'pining for the fjords'
```

In this case the delimiter is a space character, so `join` puts a space
between words.
To join strings without spaces, you can use the empty string, `''`, as a delimiter.

## Looping through a list

You can use a `for` statement to loop through the elements of a list.

```text
>>> for cheese in cheeses:
...     print(cheese)
Cheddar
Edam
Gouda
```

For example, after using `split` to make a list of words, we can use `for` to loop through them.

```text
>>> s = 'pining for the fjords'
>>> for word in s.split():
...     print(word)
pining
for
the
fjords
```

A `for` loop over an empty list never runs the indented statements.

```text
>>> for x in []:
...     print('This never happens.')
```

## Sorting lists

Python provides a built-in function called `sorted` that sorts the elements of a list.

```text
>>> scramble = ['c', 'a', 'b']
>>> sorted(scramble)
['a', 'b', 'c']
```

The original list is unchanged.

```text
>>> scramble
['c', 'a', 'b']
```

`sorted` works with any kind of [sequence](../chapter09/reading-09-strings-and-regular-expressions.md), not just lists. So we can sort the letters in a string like this.

```text
>>> sorted('letters')
['e', 'e', 'l', 'r', 's', 't', 't']
```

The result is a list.
To convert the list to a string, we can use `join`.

```text
>>> ''.join(sorted('letters'))
'eelrstt'
```

With an empty string as the delimiter, the elements of the list are joined with nothing between them.

## Objects and values

If we run these assignment statements:

```text
>>> a = 'banana'
>>> b = 'banana'
```

We know that `a` and `b` both refer to a string, but we don't know whether they refer to the *same* string.
There are two possible states.

In one case, `a` and `b` refer to two different string objects that have the same value.
In the other case, they refer to the same object.
To check whether two variables refer to the same object, you can use the `is` operator.

```text
>>> a = 'banana'
>>> b = 'banana'
>>> a is b
True
```

In this example, Python only created one string object, and both `a`
and `b` refer to it.
But when you create two lists, you get two objects.

```text
>>> a = [1, 2, 3]
>>> b = [1, 2, 3]
>>> a is b
False
```

In this case we would say that the two lists are **equivalent**, because they have the same elements, but not **identical**, because they are not the same object.
If two objects are identical, they are also equivalent, but if they are equivalent, they are not necessarily identical.

## Aliasing

If `a` refers to an object and you assign `b = a`, then both variables refer to the same object.

```text
>>> a = [1, 2, 3]
>>> b = a
>>> b is a
True
```

The association of a variable with an object is called a **reference**.
In this example, there are two references to the same object.

An object with more than one reference has more than one name, so we say the object is **aliased**.
If the aliased object is mutable, changes made with one name affect the other.
In this example, if we change the object `b` refers to, we are also changing the object `a` refers to.

```text
>>> b[0] = 5
>>> a
[5, 2, 3]
```

So we would say that `a` "sees" this change.
Although this behavior can be useful, it is error-prone.
In general, it is safer to avoid aliasing when you are working with mutable objects.

For immutable objects like strings, aliasing is not as much of a problem.
In this example:

```text
>>> a = 'banana'
>>> b = 'banana'
```

It almost never makes a difference whether `a` and `b` refer to the same
string or not.

## List arguments

When you pass a list to a function, the function gets a reference to the
list. If the function modifies the list, the caller sees the change. For
example, `pop_first` uses the list method `pop` to remove the first element from a list.

```python
def pop_first(lst: list[str]) -> object:
    return lst.pop(0)
```

We can use it like this.

```text
>>> letters = ['a', 'b', 'c']
>>> pop_first(letters)
'a'
```

The return value is the first element, which has been removed from the list — as we can see by displaying the modified list.

```text
>>> letters
['b', 'c']
```

In this example, the parameter `lst` and the variable `letters` are aliases for the same object.

Passing a reference to an object as an argument to a function creates a form of aliasing.
If the function modifies the object, those changes persist after the function is done.

## Making a word list

In [Chapter 8](../chapter08/reading-08-iteration-and-search.md), we read the file `words.txt` and searched for words with certain properties, like using the letter `e`.
But we read the entire file many times, which is not efficient.
It is better to read the file once and put the words in a list.
The following loop shows how.

```text
>>> word_list = []
>>> for line in open('words.txt'):
...     word = line.strip()
...     word_list.append(word)
>>> len(word_list)
113783
```

Before the loop, `word_list` is initialized with an empty list.
Each time through the loop, the `append` method adds a word to the end.
When the loop is done, there are more than 113,000 words in the list.

Another way to do the same thing is to use `read` to read the entire file into a string.

```text
>>> string = open('words.txt').read()
>>> len(string)
1016511
```

The result is a single string with more than a million characters.
We can use the `split` method to split it into a list of words.

```text
>>> word_list = string.split()
>>> len(word_list)
113783
```

Now, to check whether a string appears in the list, we can use the `in` operator.
For example, `'demotic'` is in the list.

```text
>>> 'demotic' in word_list
True
```

But `'contrafibularities'` is not.

```text
>>> 'contrafibularities' in word_list
False
```

And I have to say, I'm anaspeptic about it.

## Debugging

Note that most list methods modify the argument and return `None`.
This is the opposite of the string methods, which return a new string and leave the original alone.

If you are used to writing string code like this:

```text
>>> word = 'plumage!'
>>> word = word.strip('!')
>>> word
'plumage'
```

It is tempting to write list code like this:

```text
>>> t = [1, 2, 3]
>>> t = t.remove(3)           # WRONG!
```

`remove` modifies the list and returns `None`, so next operation you perform with `t` is likely to fail.

```text
>>> t.remove(2)
AttributeError: 'NoneType' object has no attribute 'remove'
```

This error message takes some explaining.
An **attribute** of an object is a variable or method associated with it.
In this case, the value of `t` is `None`, which is a `NoneType` object, which does not have an attribute named `remove`, so the result is an `AttributeError`.

If you see an error message like this, you should look backward through the program and see if you might have called a list method incorrectly.

## Glossary

**list:**
 An object that contains a sequence of values.

**element:**
 One of the values in a list or other sequence.

**nested list:**
A list that is an element of another list.

**delimiter:**
 A character or string used to indicate where a string should be split.

**equivalent:**
 Having the same value.

**identical:**
 Being the same object (which implies equivalence).

**reference:**
 The association between a variable and its value.

**aliased:**
If there is more than one variable that refers to an object, the object is aliased.

**attribute:**
 One of the named values associated with an object.

## Code Exploration

The `examples/` folder holds three runnable "treasure hunt" programs built from this chapter's list ideas:

- [examples/word_vault.py](examples/word_vault.py) reads the chapter's `words.txt` (113,783 words) into a list once, then filters it by length and hunts the rare letters (`len`, `in`, and `append`-ing in a loop). Run it from the chapter10 folder.
- [examples/backpack.py](examples/backpack.py) is an interactive "dungeon backpack": your loot is a list, and the `take`/`toss`/`grab`/`where`/`gems`/`have` commands show off `append`, `remove`, `pop`, `index`, `count`, and membership tests with `in`, all applied to the list passed in as a function argument.
- [examples/map_sections.py](examples/map_sections.py) slices a long treasure map into sections and demonstrates the difference between a slice (a copy, `b = a[:]`) and an alias (the same object, `b = a`).

These are worked examples, not exercise solutions.

## Exercises

### Exercise 1: Ask a Virtual Assistant (accuracy reminder)

For practice, try asking your coding assistant where the words "contrafibularities" and "anaspeptic" come from. You may get different answers depending on the model. This is a reminder that assistants can be wrong — always check their results. If you get stuck on exercises, ask for help but remember to test the results. Full interactive prompts are in your Copilot instructions.

### Exercise 2: Anagrams

Two words are anagrams if you can rearrange the letters from one to spell the other.
For example, `tops` is an anagram of `stop`.

One way to check whether two words are anagrams is to sort the letters in both words.
If the lists of sorted letters are the same, the words are anagrams.

Open [`exercises/ex02_anagrams.py`](exercises/ex02_anagrams.py) and complete the function.

You can use `doctest` to test your function.
Open the file and run it — the doctests in the scaffold check your function, and the file's own runner prints the results.

Using your function and the word list, find all the anagrams of `takes`.

### Exercise 3: Palindromes

Python provides a built-in function called `reversed` that takes as an argument a sequence of elements — like a list or string — and returns a reversed object that contains the elements in reverse order.

```text
>>> reversed('parrot')
<reversed object at 0x...>
```

If you want the reversed elements in a list, you can use the `list` function.

```text
>>> list(reversed('parrot'))
['t', 'o', 'r', 'r', 'a', 'p']
```

Or if you want them in a string, you can use the `join` method.

```text
>>> ''.join(reversed('parrot'))
'torrap'
```

So we can write a function that reverses a word like this.

```python
def reverse_word(word: str) -> str:
    return ''.join(reversed(word))
```

A palindrome is a word that is spelled the same backward and forward, like "noon" and "rotator".

Open [`exercises/ex03_palindromes.py`](exercises/ex03_palindromes.py) and complete the function.

You can use the following loop to find all of the palindromes in the word list with at least 7 letters.

```python
for word in word_list:
    if len(word) >= 7 and is_palindrome(word):
        print(word)
```

### Exercise 4: Reverse a sentence

Open [`exercises/ex04_reverse_sentence.py`](exercises/ex04_reverse_sentence.py) and complete the function.

Hint: You can use the `capitalize` and `lower` methods to capitalize the first word and convert the other words to lowercase.

### Exercise 5: Total length

Open [`exercises/ex05_total_length.py`](exercises/ex05_total_length.py) and complete the function.

The total length of the words in `word_list` (built in the [Making a word list](#making-a-word-list) section) should be `902,728` — build the list and check your function against that number.

### Exercise 6: List methods exploration

As a closer, try some experiments in the REPL and predict the results before you run them:

- Compare `append` and `extend`: start with `t = [1, 2]`, then run `t.append(3)` and `t.extend([4, 5])`. How does each one change the list?
- What does `pop` return, and what does `remove` return?
- What happens if you write `t = t.append(6)`? Why?

---

← [Chapter 9: Strings and Regular Expressions](../chapter09/reading-09-strings-and-regular-expressions.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 11: Dictionaries →](../chapter11/reading-11-dictionaries.md)

## Attribution

Adapted from Chapter 9 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
