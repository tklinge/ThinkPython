# Chapter 12: Tuples

**In this chapter:** [Tuples are like lists](#tuples-are-like-lists)
· [But tuples are immutable](#but-tuples-are-immutable)
· [Tuple assignment](#tuple-assignment)
· [Tuples as return values](#tuples-as-return-values)
· [Argument packing](#argument-packing) · [Zip](#zip)
· [Comparing and sorting](#comparing-and-sorting)
· [Inverting a dictionary](#inverting-a-dictionary) · [Debugging](#debugging)
· [Glossary](#glossary) · [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

This chapter introduces one more built-in type, the tuple, and then shows how lists, dictionaries, and tuples work together.
It also presents tuple assignment and a useful feature for functions with variable-length argument lists: the packing and unpacking operators.

In the exercises, we'll use tuples, along with lists and dictionaries, to solve more word puzzles and implement efficient algorithms.

One note: There are two ways to pronounce "tuple".
Some people say "tuh-ple", which rhymes with "supple".
But in the context of programming, most people say "too-ple", which rhymes with "quadruple".

## Tuples are like lists

A tuple is a sequence of values. The values can be any type, and they are indexed by integers, so tuples are a lot like lists.
The important difference is that tuples are immutable.

To create a tuple, you can write a comma-separated list of values.

```text
>>> t = 'l', 'u', 'p', 'i', 'n'
>>> type(t)
<class 'tuple'>
```

Although it is not necessary, it is common to enclose tuples in parentheses.

```text
>>> t = ('l', 'u', 'p', 'i', 'n')
>>> type(t)
<class 'tuple'>
```

To create a tuple with a single element, you have to include a final comma.

```text
>>> t1 = 'p',
>>> type(t1)
<class 'tuple'>
```

A single value in parentheses is not a tuple.

```text
>>> t2 = ('p')
>>> type(t2)
<class 'str'>
```

Another way to create a tuple is the built-in function `tuple`. With no argument, it creates an empty tuple.

```text
>>> t = tuple()
>>> t
()
```

If the argument is a sequence (string, list or tuple), the result is a tuple with the elements of the sequence.

```text
>>> t = tuple('lupin')
>>> t
('l', 'u', 'p', 'i', 'n')
```

Because `tuple` is the name of a built-in function, you should avoid using it as a variable name.

Most list operators also work with tuples.
For example, the bracket operator indexes an element.

```text
>>> t[0]
'l'
```

And the slice operator selects a range of elements.

```text
>>> t[1:3]
('u', 'p')
```

The `+` operator concatenates tuples.

```text
>>> tuple('lup') + ('i', 'n')
('l', 'u', 'p', 'i', 'n')
```

And the `*` operator duplicates a tuple a given number of times.

```text
>>> tuple('spam') * 2
('s', 'p', 'a', 'm', 's', 'p', 'a', 'm')
```

The `sorted` function works with tuples — but the result is a list, not a tuple.

```text
>>> sorted(t)
['i', 'l', 'n', 'p', 'u']
```

The `reversed` function also works with tuples.

```text
>>> reversed(t)
<reversed object at 0x...>
```

The result is a `reversed` object, which we can convert to a list or tuple.

```text
>>> tuple(reversed(t))
('n', 'i', 'p', 'u', 'l')
```

Based on the examples so far, it might seem like tuples are the same as lists.

## But tuples are immutable

If you try to modify a tuple with the bracket operator, you get a `TypeError`.

```text
>>> t[0] = 'L'
TypeError: 'tuple' object does not support item assignment
```

And tuples don't have any of the methods that modify lists, like `append` and `remove`.

```text
>>> t.remove('l')
AttributeError: 'tuple' object has no attribute 'remove'
```

Recall that an "attribute" is a variable or method associated with an object — this error message means that tuples don't have a method named `remove`.

Because tuples are immutable, they are hashable, which means they can be used as keys in a dictionary.
For example, the following dictionary contains two tuples as keys that map to integers.

```text
>>> d = {}
>>> d[1, 2] = 3
>>> d[3, 4] = 7
```

We can look up a tuple in a dictionary like this:

```text
>>> d[1, 2]
3
```

Or if we have a variable that refers to a tuple, we can use it as a key.

```text
>>> t = (3, 4)
>>> d[t]
7
```

Tuples can also appear as values in a dictionary.

```text
>>> t = tuple('abc')
>>> d = {'key': t}
>>> d
{'key': ('a', 'b', 'c')}
```

## Tuple assignment

You can put a tuple of variables on the left side of an assignment, and a tuple of values on the right.

```text
>>> a, b = 1, 2
```

The values are assigned to the variables from left to right — in this example, `a` gets the value `1` and `b` gets the value `2`.
We can display the results like this:

```text
>>> a, b
(1, 2)
```

More generally, if the left side of an assignment is a tuple, the right side can be any kind of sequence — string, list or tuple.
For example, to split an email address into a user name and a domain, you could write:

```text
>>> email = 'monty@python.org'
>>> username, domain = email.split('@')
```

The return value from `split` is a list with two elements — the first element is assigned to `username`, the second to `domain`.

```text
>>> username, domain
('monty', 'python.org')
```

The number of variables on the left and the number of values on the right have to be the same — otherwise you get a `ValueError`.

```text
>>> a, b = 1, 2, 3
ValueError: too many values to unpack (expected 2, got 3)
```

Tuple assignment is useful if you want to swap the values of two variables.
With conventional assignments, you have to use a temporary variable, like this:

```text
>>> temp = a
>>> a = b
>>> b = temp
```

That works, but with tuple assignment we can do the same thing without a temporary variable.

```text
>>> a, b = b, a
```

This works because all of the expressions on the right side are evaluated before any of the assignments.

We can also use tuple assignment in a `for` statement.
For example, to loop through the items in a dictionary, we can use the `items` method.

```text
>>> d = {'one': 1, 'two': 2}
>>> for item in d.items():
...     key, value = item
...     print(key, '->', value)
one -> 1
two -> 2
```

Each time through the loop, `item` is assigned a tuple that contains a key and the corresponding value.

We can write this loop more concisely, like this:

```text
>>> for key, value in d.items():
...     print(key, '->', value)
one -> 1
two -> 2
```

Each time through the loop, a key and the corresponding value are assigned directly to `key` and `value`.

## Tuples as return values

Strictly speaking, a function can only return one value, but if the value is a tuple, the effect is the same as returning multiple values.
For example, if you want to divide two integers and compute the quotient and remainder, it is inefficient to compute `x//y` and then `x%y`. It is better to compute them both at the same time.

The built-in function `divmod` takes two arguments and returns a tuple of two values, the quotient and remainder.

```text
>>> divmod(7, 3)
(2, 1)
```

We can use tuple assignment to store the elements of the tuple in two variables.

```text
>>> quotient, remainder = divmod(7, 3)
>>> quotient
2
```

```text
>>> remainder
1
```

Here is an example of a function that returns a tuple.

```python
def min_max(t: list) -> tuple:
    return min(t), max(t)
```

`max` and `min` are built-in functions that find the largest and smallest elements of a sequence.
`min_max` computes both and returns a tuple of two values.

```text
>>> min_max([2, 4, 1, 3])
(1, 4)
```

We can assign the results to variables like this:

```text
>>> low, high = min_max([2, 4, 1, 3])
>>> low, high
(1, 4)
```

## Argument packing

Functions can take a variable number of arguments.
A parameter name that begins with the `*` operator **packs** arguments into a tuple.
For example, the following function takes any number of arguments and computes their arithmetic mean — that is, their sum divided by the number of arguments.

```python
def mean(*args: int) -> float:
    return sum(args) / len(args)
```

The parameter can have any name you like, but `args` is conventional.
We can call the function like this:

```text
>>> mean(1, 2, 3)
2.0
```

If you have a sequence of values and you want to pass them to a function as multiple arguments, you can use the `*` operator to **unpack** the tuple.
For example, `divmod` takes exactly two arguments — if you pass a tuple as a parameter, you get an error.

```text
>>> t = (7, 3)
>>> divmod(t)
TypeError: divmod expected 2 arguments, got 1
```

Even though the tuple contains two elements, it counts as a single argument.
But if you unpack the tuple, it is treated as two arguments.

```text
>>> divmod(*t)
(2, 1)
```

Packing and unpacking can be useful if you want to adapt the behavior of an existing function.
For example, this function takes any number of arguments, removes the lowest and highest, and computes the mean of the rest.

```python
def trimmed_mean(*args: int) -> float:
    low, high = min_max(args)
    trimmed = list(args)
    trimmed.remove(low)
    trimmed.remove(high)
    return mean(*trimmed)
```

First it uses `min_max` to find the lowest and highest elements.
Then it converts `args` to a list so it can use the `remove` method.
Finally it unpacks the list so the elements are passed to `mean` as separate arguments, rather than as a single list.

Here's an example that shows the effect.

```text
>>> mean(1, 2, 3, 10)
4.0
```

```text
>>> trimmed_mean(1, 2, 3, 10)
2.5
```

This kind of "trimmed" mean is used in some sports with subjective judging — like diving and gymnastics — to reduce the effect of a judge whose score deviates from the others.

## Zip

Tuples are useful for looping through the elements of two sequences and performing operations on corresponding elements.
For example, suppose two teams play a series of seven games, and we record their scores in two lists, one for each team.

```text
>>> scores1 = [1, 2, 4, 5, 1, 5, 2]
>>> scores2 = [5, 5, 2, 2, 5, 2, 3]
```

Let's see how many games each team won.
We'll use `zip`, which is a built-in function that takes two or more sequences and returns a **zip object**, so-called because it pairs up the elements of the sequences like the teeth of a zipper.

```text
>>> zip(scores1, scores2)
<zip object at 0x...>
```

We can use the zip object to loop through the values in the sequences pairwise.

```text
>>> for pair in zip(scores1, scores2):
...     print(pair)
(1, 5)
(2, 5)
(4, 2)
(5, 2)
(1, 5)
(5, 2)
(2, 3)
```

Each time through the loop, `pair` gets assigned a tuple of scores.
So we can assign the scores to variables, and count the victories for the first team, like this:

```text
>>> wins = 0
>>> for team1, team2 in zip(scores1, scores2):
...     if team1 > team2:
...         wins += 1
>>> wins
3
```

Sadly, the first team won only three games and lost the series.

If you have two lists and you want a list of pairs, you can use `zip` and `list`.

```text
>>> t = list(zip(scores1, scores2))
>>> t
[(1, 5), (2, 5), (4, 2), (5, 2), (1, 5), (5, 2), (2, 3)]
```

The result is a list of tuples, so we can get the result of the last game like this:

```text
>>> t[-1]
(2, 3)
```

If you have a list of keys and a list of values, you can use `zip` and `dict` to make a dictionary.
For example, here's how we can make a dictionary that maps from each letter to its position in the alphabet.

```text
>>> letters = 'abcdefghijklmnopqrstuvwxyz'
>>> numbers = range(len(letters))
>>> letter_map = dict(zip(letters, numbers))
```

Now we can look up a letter and get its index in the alphabet.

```text
>>> letter_map['a'], letter_map['z']
(0, 25)
```

In this mapping, the index of `'a'` is `0` and the index of `'z'` is `25`.

If you need to loop through the elements of a sequence and their indices, you can use the built-in function `enumerate`.

```text
>>> enumerate('abc')
<enumerate object at 0x...>
```

The result is an **enumerate object** that loops through a sequence of pairs, where each pair contains an index (starting from 0) and an element from the given sequence.

```text
>>> for index, element in enumerate('abc'):
...     print(index, element)
0 a
1 b
2 c
```

## Comparing and sorting

The relational operators work with tuples and other sequences.
For example, if you use the `<` operator with tuples, it starts by comparing the first element from each sequence.
If they are equal, it goes on to the next pair of elements, and so on, until it finds a pair that differ.

```text
>>> (0, 1, 2) < (0, 3, 4)
True
```

Subsequent elements are not considered — even if they are really big.

```text
>>> (0, 1, 2000000) < (0, 3, 4)
True
```

This way of comparing tuples is useful for sorting a list of tuples, or finding the minimum or maximum.
As an example, let's find the most common letter in a word.
In the previous chapter, we wrote `value_counts`, which takes a string and returns a dictionary that maps from each letter to the number of times it appears.

```python
def value_counts(string: str) -> dict[str, int]:
    counter = {}
    for letter in string:
        if letter not in counter:
            counter[letter] = 1
        else:
            counter[letter] += 1
    return counter
```

Here is the result for the string `'banana'`.

```text
>>> counter = value_counts('banana')
>>> counter
{'b': 1, 'a': 3, 'n': 2}
```

With only three items, we can easily see that the most frequent letter is `'a'`, which appears three times.
But if there were more items, it would be useful to sort them automatically.

We can get the items from `counter` like this.

```text
>>> items = counter.items()
>>> items
dict_items([('b', 1), ('a', 3), ('n', 2)])
```

The result is a `dict_items` object that behaves like a list of tuples, so we can sort it like this.

```text
>>> sorted(items)
[('a', 3), ('b', 1), ('n', 2)]
```

The default behavior is to use the first element from each tuple to sort the list, and use the second element to break ties.

However, to find the items with the highest counts, we want to use the second element to sort the list.
We can do that by writing a function that takes a tuple and returns the second element.

```python
def second_element(t: tuple) -> int:
    return t[1]
```

Then we can pass that function to `sorted` as an optional argument called `key`, which indicates that this function should be used to compute the **sort key** for each item.

```text
>>> sorted_items = sorted(items, key=second_element)
>>> sorted_items
[('b', 1), ('n', 2), ('a', 3)]
```

The sort key determines the order of the items in the list.
The letter with the lowest count appears first, and the letter with the highest count appears last.
So we can find the most common letter like this.

```text
>>> sorted_items[-1]
('a', 3)
```

If we only want the maximum, we don't have to sort the list.
We can use `max`, which also takes `key` as an optional argument.

```text
>>> max(items, key=second_element)
('a', 3)
```

To find the letter with the lowest count, we could use `min` the same way.

## Inverting a dictionary

Suppose you want to invert a dictionary so you can look up a value and get the corresponding key.
For example, if you have a word counter that maps from each word to the number of times it appears, you could make a dictionary that maps from integers to the words that appear that number of times.

But there's a problem — the keys in a dictionary have to be unique, but the values don't.
For example, in a word counter, there could be many words with the same count.

So one way to invert a dictionary is to create a new dictionary where the values are lists of keys from the original.
As an example, let's count the letters in `parrot`.

```text
>>> d = value_counts('parrot')
>>> d
{'p': 1, 'a': 1, 'r': 2, 'o': 1, 't': 1}
```

If we invert this dictionary, the result should be `{1: ['p', 'a', 'o', 't'], 2: ['r']}`, which indicates that the letters that appear once are `'p'`, `'a'`, `'o'`, and `'t'`, and the letter that appears twice is `'r'`.

The following function takes a dictionary and returns its inverse as a new dictionary.

```python
def invert_dict(d: dict) -> dict:
    new = {}
    for key, value in d.items():
        if value not in new:
            new[value] = [key]
        else:
            new[value].append(key)
    return new
```

The `for` statement loops through the keys and values in `d`.
If the value is not already in the new dictionary, it is added and associated with a list that contains a single element.
Otherwise it is appended to the existing list.

We can test it like this:

```text
>>> invert_dict(d)
{1: ['p', 'a', 'o', 't'], 2: ['r']}
```

And we get the result we expected.

This is the first example we've seen where the values in the dictionary are lists.
We will see more!

## Debugging

Lists, dictionaries and tuples are **data structures**.
In this chapter we are starting to see compound data structures, like lists of tuples, or dictionaries that contain tuples as keys and lists as values.
Compound data structures are useful, but they are prone to errors caused when a data structure has the wrong type, size, or structure.
For example, if a function expects a list of integers and you give it a plain old integer (not in a list), it probably won't work.

To help debug these kinds of errors, it is useful to inspect the structure of data as you go. In the VS Code REPL, use `type()`, `len()`, and direct inspection (just type the variable name) to examine your data structures at each step.

## Glossary

**pack:**
Collect multiple arguments into a tuple.

**unpack:**
Treat a tuple (or other sequence) as multiple arguments.

**zip object:**
The result of calling the built-in function `zip`, can be used to loop through a sequence of tuples.

**enumerate object:**
The result of calling the built-in function `enumerate`, can be used to loop through a sequence of tuples.

**sort key:**
A value, or function that computes a value, used to sort the elements of a collection.

**data structure:**
A collection of values, organized to perform certain operations efficiently.

## Code Exploration

The `examples/` folder has three runnable programs built from this chapter's tuple ideas, framed as puzzle night at a word-play club:

- [examples/judge_scores.py](examples/judge_scores.py) returns and unpacks tuples of judging scores — min and max from one return statement, a panel mean and a trimmed mean built from a variable-length argument tuple, and a caller that unpacks three values into three names.
- [examples/cipher_wall.py](examples/cipher_wall.py) builds a letter histogram from `words.txt`, then turns the `letter -> count` items into `(count, letter)` key tuples and sorts them — so the club's clue wall ranks the letters that crack the month's cipher. It also uses `second_element` as a sort key and `invert_dict` to read the wall the other way. Run it from the chapter12 folder.
- [examples/pair_up.py](examples/pair_up.py) pairs tonight's teams with their tables using `zip`, unpacks each `(home, away)` pair straight in the `for` statement, packs scores into `total` and `average` with `*values`, and unpacks a plan tuple into `divmod(*plan)`.

These are worked examples, not exercise solutions.

## Exercises

### Virtual assistant exercises

The exercises in this chapter are more challenging than previous chapters, so it's a good idea to practice getting help from your coding agent (the "VA").

1. **Are tuples always hashable?** Ask: "Are Python tuples always hashable?" Push until you can explain *when* a tuple is hashable, then test the answer by trying to use a tuple that contains a list as a dictionary key.
2. **Strategy for difficult problems.** Ask the VA to help you break a big problem into small functions; test each function, then compose them. This is the incremental development strategy from [Chapter 7](../chapter07/reading-07-return-values.md), applied to the harder problems in this chapter.

You'll find that the assistant may not get everything right on the first try, giving you practice refining prompts.

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: Hashability of tuples

In this chapter I said that tuples can be used as keys in dictionaries because they are hashable, and they are hashable because they are immutable.
But that is not always true.

If a tuple contains a mutable value, like a list or a dictionary, the tuple is no longer hashable because it contains elements that are not hashable.
As an example, here's a tuple that contains two lists of integers.

```text
>>> list0 = [1, 2, 3]
>>> list1 = [4, 5]
>>> t = (list0, list1)
>>> t
([1, 2, 3], [4, 5])
```

Write a line of code that appends the value `6` to the end of the second list in `t`. If you display `t`, the result should be `([1, 2, 3], [4, 5, 6])`.

Try to create a dictionary that maps from `t` to a string, and confirm that you get a `TypeError`.

For more on this topic, ask your coding assistant, "Are Python tuples always hashable?"

### Exercise 2: `shift_word`

In this chapter we made a dictionary that maps from each letter to its index in the alphabet.

```text
>>> letters = 'abcdefghijklmnopqrstuvwxyz'
>>> numbers = range(len(letters))
>>> letter_map = dict(zip(letters, numbers))
```

For example, the index of `'a'` is `0`.

```text
>>> letter_map['a']
0
```

To go in the other direction, we can use list indexing.
For example, the letter at index `1` is `'b'`.

```text
>>> letters[1]
'b'
```

We can use `letter_map` and `letters` to encode and decode words using a Caesar cipher.

A Caesar cipher is a weak form of encryption that involves shifting each letter by a fixed number of places in the alphabet, wrapping around to the beginning if necessary.
For example, `'a'` shifted by 2 is `'c'` and `'z'` shifted by 1 is `'a'`.

Open [`exercises/ex02_shift_word.py`](exercises/ex02_shift_word.py) and complete the function.

Hints: Use the modulus operator to wrap around from `'z'` back to `'a'`.
Loop through the letters of the word, shift each one, and append the result to a list of letters.
Then use `join` to concatenate the letters into a string.

### Exercise 3: `most_frequent_letters`

Write a function called `most_frequent_letters` that takes a string and prints the letters in decreasing order of frequency.

To get the items in decreasing order, you can use `reversed` along with `sorted` or you can pass `reverse=True` as a keyword parameter to `sorted`.

Open [`exercises/ex03_most_frequent_letters.py`](exercises/ex03_most_frequent_letters.py) and complete the function (the doctest in the file shows the expected output).

Once your function is working, you can use the following code to print the most common letters in *Dracula*, which we can download from Project Gutenberg.

```text
>>> string = open('pg345.txt').read()
>>> most_frequent_letters(string)
```

According to Zim's "Codes and Secret Writing", the sequence of letters in decreasing order of frequency in English starts with "ETAONRISH".
How does this sequence compare with the results from *Dracula*?

### Exercise 4: Finding anagram groups

In a previous exercise, we tested whether two strings are anagrams by sorting the letters in both words and checking whether the sorted letters are the same.
Now let's make the problem a little more challenging.

We'll write a program that takes a list of words and prints all the sets of words that are anagrams.
Here is an example of what the output might look like:

```text
['deltas', 'desalt', 'lasted', 'salted', 'slated', 'staled']
['retainers', 'ternaries']
['generating', 'greatening']
['resmelts', 'smelters', 'termless']
```

Hint: For each word in the word list, sort the letters and join them back into a string.
Make a dictionary that maps from this sorted string to a list of words that are anagrams of it.

Open [`exercises/ex04_anagram_groups.py`](exercises/ex04_anagram_groups.py) and complete the function.

The following code reads the word list:

```text
>>> word_list = open('words.txt').read().split()
```

Here's the `sort_word` function we've used before.

```python
def sort_word(word: str) -> str:
    return ''.join(sorted(word))
```

To find the longest list of anagrams, you can use the following function, which takes a key-value pair where the key is a string and the value is a list of words.
It returns the length of the list.

```python
def value_length(pair: tuple) -> int:
    key, value = pair
    return len(value)
```

First build the dictionary with your function, then use `value_length` as a sort key to find the longest lists of anagrams.

```python
anagram_dict = build_anagram_dict(word_list)

anagram_items = sorted(anagram_dict.items(), key=value_length)
for key, value in anagram_items[-10:]:
    print(value)
```

If you want to know the longest words that have anagrams, you can use the following loop to print some of them.

```python
longest = 7

for key, value in anagram_items:
    if len(value) > 1:
        word_len = len(value[0])
        if word_len > longest:
            longest = word_len
            print(value)
```

### Exercise 5: `word_distance`

Open [`exercises/ex05_word_distance.py`](exercises/ex05_word_distance.py) and complete the function.

Hint: Use `zip` to loop through the corresponding letters of the words.

### Exercise 6: Metathesis pairs

"Metathesis" is the transposition of letters in a word.
Two words form a "metathesis pair" if you can transform one into the other by swapping two letters, like `converse` and `conserve`.

Open [`exercises/ex06_metathesis.py`](exercises/ex06_metathesis.py) and complete the function, then write a program that finds all of the metathesis pairs in the word list.

Hint: The words in a metathesis pair must be anagrams of each other.

Credit: This exercise is inspired by an example at http://puzzlers.org.

### Exercise 7: Reducible words (bonus)

This is a bonus exercise that is not in the book.
It is more challenging than the other exercises in this chapter — consider asking your coding assistant for help, or come back to it after you've read a few more chapters.

Here's another Car Talk Puzzler (<http://www.cartalk.com/content/puzzlers>):

> What is the longest English word, that remains a valid English word,
> as you remove its letters one at a time?
>
> Now, letters can be removed from either end, or the middle, but you
> can't rearrange any of the letters. Every time you drop a letter, you
> wind up with another English word. If you do that, you're eventually
> going to wind up with one letter and that too is going to be an
> English word---one that's found in the dictionary. I want to know
> what's the longest word and how many letters does it have?
>
> I'm going to give you a little modest example: Sprite. Ok? You start
> off with sprite, you take a letter off, one from the interior of the
> word, take the r away, and we're left with the word spite, then we
> take the e off the end, we're left with spit, we take the s off, we're
> left with pit, it, and I.

Open [`exercises/ex07_reducible_words.py`](exercises/ex07_reducible_words.py) and complete the functions, then write a program to find all words that can be reduced in this way, and the longest one.

This exercise is a little more challenging than most, so here are some suggestions:

1. You might want to write a function that takes a word and computes a list of all the words that can be formed by removing one letter. These are the "children" of the word.

2. Recursively, a word is reducible if any of its children are reducible. As a base case, you can consider the empty string reducible.

3. The word list we've been using doesn't contain single letter words. So you might have to add "I" and "a".

4. To improve the performance of your program, you might want to memoize the words that are known to be reducible.

---

← [Chapter 11: Dictionaries](../chapter11/reading-11-dictionaries.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 13: Text Analysis and Generation →](../chapter13/reading-13-text-analysis-and-generation.md)

## Attribution

Adapted from Chapter 11 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
