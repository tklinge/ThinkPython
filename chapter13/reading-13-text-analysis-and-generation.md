# Chapter 13: Text Analysis and Generation

**In this chapter:** [Unique words](#unique-words) · [Punctuation](#punctuation)
· [Word frequencies](#word-frequencies) · [Optional parameters](#optional-parameters)
· [Dictionary subtraction](#dictionary-subtraction) · [Random numbers](#random-numbers)
· [Bigrams](#bigrams) · [Markov analysis](#markov-analysis)
· [Generating text](#generating-text) · [Debugging](#debugging) · [Glossary](#glossary)
· [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

At this point we have covered Python's core data structures — lists, dictionaries, and tuples — and some algorithms that use them.
In this chapter, we'll use them to explore text analysis and Markov generation:

* **Text analysis** is a way to describe the statistical relationships between the words in a document, like the probability that one word is followed by another, and

* **Markov generation** is a way to generate new text with words and phrases similar to the original.

As an example, we'll analyze a classic book — *The Strange Case of Dr. Jekyll and Mr. Hyde* by Robert Louis Stevenson — and use the results to generate new text in the same style.

You might recognize this kind of approach: large language models (LLMs) use techniques inspired by Markov analysis, though at a much larger scale and with more sophisticated machinery.

## Unique words

As a first step toward text analysis, let's read the book and count the number of unique words.
The file `pg43.txt` is a local copy of the book from Project Gutenberg.

The version available from Project Gutenberg includes information about the book at the beginning and license information at the end.
We'll use `clean_file` (from [Chapter 9](../chapter09/reading-09-strings-and-regular-expressions.md)) to remove this material and write a "clean" file that contains only the text of the book.

```python
def is_special_line(line: str) -> bool:
    return line.strip().startswith('*** ')


def clean_file(input_file: str, output_file: str) -> None:
    reader = open(input_file, encoding='utf-8')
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
```

Here's how we use it.

```text
>>> filename = 'dr_jekyll.txt'
>>> clean_file('pg43.txt', filename)
```

We'll use a `for` loop to read lines from the file and `split` to divide the lines into words.
Then, to keep track of unique words, we'll store each word as a key in a dictionary.

```text
>>> unique_words = {}
>>> for line in open(filename):
...     seq = line.split()
...     for word in seq:
...         unique_words[word] = 1
...
>>> len(unique_words)
6039
```

The length of the dictionary is the number of unique words — about 6000 by this way of counting.
But if we inspect them, we'll see that some are not valid words.

For example, let's look at the longest words in `unique_words`.
We can use `sorted` to sort the words, passing the `len` function as a keyword argument so the words are sorted by length.

```text
>>> sorted(unique_words, key=len)[-5:]
['chocolate-coloured', 'superiors—behold!”', 'coolness—frightened',
 'gentleman—something', 'pocket-handkerchief.']
```

The slice index, `[-5:]`, selects the last 5 elements of the sorted list, which are the longest words.

The list includes some legitimately long words, like "circumscription", and some hyphenated words, like "chocolate-coloured".
But some of the longest "words" are actually two words separated by a dash.
And other words include punctuation like periods, exclamation points, and quotation marks.

So, before we move on, let's deal with dashes and other punctuation.

## Punctuation

To identify the words in the text, we need to deal with two issues:

* When a dash appears in a line, we should replace it with a space — then when we use `split`, the words will be separated.

* After splitting the words, we can use `strip` to remove punctuation.

To handle the first issue, we can use the following function, which takes a string, replaces em dashes with spaces, splits the string, and returns the resulting list.

```python
def split_line(line: str) -> list[str]:
    return line.replace('—', ' ').split()
```

Notice that `split_line` only replaces em dashes, not hyphens.
Here's an example.

```text
>>> split_line('coolness—frightened')
['coolness', 'frightened']
```

Now, to remove punctuation from the beginning and end of each word, we can use `strip`, but we need a list of characters that are considered punctuation.

Characters in Python strings are in Unicode, which is an international standard used to represent letters in nearly every alphabet, numbers, symbols, punctuation marks, and more.
The `unicodedata` module provides a `category` function we can use to tell which characters are punctuation.
Given a letter, it returns a string with information about the character.

```text
>>> import unicodedata
>>> unicodedata.category('A')
'Lu'
```

The category string of `'A'` is `'Lu'` — the `'L'` means it is a letter and the `'u'` means it is uppercase.

The category string of `'.'` is `'Po'` — the `'P'` means it is punctuation and the `'o'` means its subcategory is "other".

```text
>>> unicodedata.category('.')
'Po'
```

We can find the punctuation marks in the book by checking for characters with categories that begin with `'P'`.
The following loop stores the unique punctuation marks in a dictionary.

```text
>>> punc_marks = {}
>>> for line in open(filename):
...     for char in line:
...         category = unicodedata.category(char)
...         if category.startswith('P'):
...             punc_marks[char] = 1
```

To make a list of punctuation marks, we can join the keys of the dictionary into a string.

```text
>>> punctuation = ''.join(punc_marks)
>>> print(punctuation)
.’;,-“”:?—‘!()_
```

Now that we know which characters in the book are punctuation, we can write a function that takes a word, strips punctuation from the beginning and end, and converts it to lower case.

```python
def clean_word(word: str) -> str:
    return word.strip(punctuation).lower()
```

Here's an example.

```text
>>> clean_word('“Behold!”')
'behold'
```

Because `strip` removes characters from the beginning and end, it leaves hyphenated words alone.

```text
>>> clean_word('pocket-handkerchief')
'pocket-handkerchief'
```

Now here's a loop that uses `split_line` and `clean_word` to identify the unique words in the book.

```text
>>> unique_words2 = {}
>>> for line in open(filename):
...     for word in split_line(line):
...         word = clean_word(word)
...         unique_words2[word] = 1
...
>>> len(unique_words2)
4003
```

With this stricter definition of what a word is, there are about 4000 unique words.
And we can confirm that the list of longest words has been cleaned up.

```text
>>> sorted(unique_words2, key=len)[-5:]
['circumscription', 'unimpressionable', 'fellow-creatures',
 'chocolate-coloured', 'pocket-handkerchief']
```

Now let's see how many times each word is used.

## Word frequencies

The following loop computes the frequency of each unique word.

```text
>>> word_counter = {}
>>> for line in open(filename):
...     for word in split_line(line):
...         word = clean_word(word)
...         if word not in word_counter:
...             word_counter[word] = 1
...         else:
...             word_counter[word] += 1
```

The first time we see a word, we initialize its frequency to `1`. If we see the same word again later, we increment its frequency.

To see which words appear most often, we can use `items` to get the key-value pairs from `word_counter`, and sort them by the second element of the pair, which is the frequency.
First we'll define a function that selects the second element.

```python
def second_element(t: tuple) -> int:
    return t[1]
```

Now we can use `sorted` with two keyword arguments:

* `key=second_element` means the items will be sorted according to the frequencies of the words.

* `reverse=True` means the items will be sorted in reverse order, with the most frequent words first.

```text
>>> items = sorted(word_counter.items(), key=second_element, reverse=True)
```

Here are the five most frequent words.

```text
>>> for word, freq in items[:5]:
...     print(freq, word, sep='\t')
1614	the
972	and
941	of
640	to
640	i
```

In the next section, we'll encapsulate this loop in a function.
And we'll use it to demonstrate a new feature — optional parameters.

## Optional parameters

We've used built-in functions that take optional parameters.
For example, `round` takes an optional parameter called `ndigits` that indicates how many decimal places to keep.

```text
>>> round(3.141592653589793, ndigits=3)
3.142
```

But it's not just built-in functions — we can write functions with optional parameters, too.
For example, the following function takes two parameters, `word_counter` and `num`.

```python
def print_most_common(word_counter: dict, num: int = 5) -> None:
    items = sorted(word_counter.items(), key=second_element, reverse=True)

    for word, freq in items[:num]:
        print(freq, word, sep='\t')
```

The second parameter looks like an assignment statement, but it's not — it's an optional parameter.

If you call this function with one argument, `num` gets the **default value**, which is `5`.

```text
>>> print_most_common(word_counter)
1614	the
972	and
941	of
640	to
640	i
```

If you call this function with two arguments, the second argument gets assigned to `num` instead of the default value.

```text
>>> print_most_common(word_counter, 3)
1614	the
972	and
941	of
```

In that case, we would say the optional argument **overrides** the default value.

If a function has both required and optional parameters, all of the required parameters have to come first, followed by the optional ones.

```python
def bad_function(n: int = 5, word_counter: dict) -> None:
    return None
```

```text
SyntaxError: parameter without a default follows parameter with a default
```

## Dictionary subtraction

Suppose we want to spell-check a book — that is, find a list of words that might be misspelled.
One way to do that is to find words in the book that don't appear in a list of valid words.
In previous chapters, we've used a list of words that are considered valid in word games like Scrabble.
Now we'll use this list to spell-check Robert Louis Stevenson.

We can think of this problem as set subtraction — that is, we want to find all the words from one set (the words in the book) that are not in another set (the valid words).

The word list is at `words.txt`.
As we've done before, we can read the contents of `words.txt` and split it into a list of strings.

```text
>>> word_list = open('words.txt').read().split()
```

Then we'll store the words as keys in a dictionary so we can use the `in` operator to check quickly whether a word is valid.

```text
>>> valid_words = {}
>>> for word in word_list:
...     valid_words[word] = 1
```

Now, to identify words that appear in the book but not in the word list, we'll use `subtract`, which takes two dictionaries as parameters and returns a new dictionary that contains all the keys from one that are not in the other.

```python
def subtract(d1: dict, d2: dict) -> dict:
    res = {}
    for key in d1:
        if key not in d2:
            res[key] = d1[key]
    return res
```

Here's how we use it.

```text
>>> diff = subtract(word_counter, valid_words)
```

To get a sample of words that might be misspelled, we can print the most common words in `diff`.

```text
>>> print_most_common(diff)
640	i
628	a
128	utterson
124	mr
98	hyde
```

The most common "misspelled" words are mostly names and a few single-letter words (Mr. Utterson is Dr. Jekyll's friend and lawyer).

If we select words that only appear once, they are more likely to be actual misspellings.
We can do that by looping through the items and making a list of words with frequency `1`.

```text
>>> singletons = []
>>> for word, freq in diff.items():
...     if freq == 1:
...         singletons.append(word)
```

Here are the last few elements of the list.

```text
>>> singletons[-5:]
['gesticulated', 'abjection', 'circumscription', 'reindue', 'fearstruck']
```

Most of them are valid words that are not in the word list.
But `'reindue'` appears to be a misspelling of `'reinduce'`, so at least we found one legitimate error.

## Random numbers

As a step toward Markov text generation, next we'll choose a random sequence of words from `word_counter`.
But first let's talk about randomness.

Given the same inputs, most computer programs are **deterministic**, which means they generate the same outputs every time.
Determinism is usually a good thing, since we expect the same calculation to yield the same result.
For some applications, though, we want the computer to be unpredictable.
Games are one example, but there are others, like generating random text.

Generating truly random numbers is hard, so instead we use algorithms to generate **pseudorandom** numbers, which are not random in the strict sense, but satisfy most of the statistical properties of randomness.
For most purposes, they're close enough to random.

The `random` module provides functions for generating pseudorandom numbers.

```text
>>> import random
```

For reproducibility, we'll seed the random number generator so it generates the same sequence each time.

```text
>>> random.seed(4)
```

The `random` module provides a function called `choice` that chooses an element from a list at random, with every element having the same probability of being chosen.

```text
>>> t = [1, 2, 3]
>>> random.choice(t)
1
```

If you call the function again, you might get the same element again, or a different one.

```text
>>> random.choice(t)
2
```

In the long run, we expect to get every element about the same number of times.

If you use `choice` with a dictionary, you get a `KeyError`.

```text
>>> random.choice(word_counter)
KeyError: 3341
```

(The integer in the error message varies from run to run because it is chosen at random, and it isn't a key of the dictionary — but the important part is that a `KeyError` is raised at all.)

To choose a random key, you have to put the keys in a list and then call `choice`.

```text
>>> words = list(word_counter)
>>> random.choice(words)
```

If we generate a random sequence of words, it doesn't make much sense.

```text
>>> for i in range(6):
...     word = random.choice(words)
...     print(word, end=' ')
```

Part of the problem is that we are not taking into account that some words are more common than others.
The results will be better if we choose words with different "weights", so that some are chosen more often than others.

If we use the values from `word_counter` as weights, each word is chosen with a probability that depends on its frequency.

```text
>>> weights = word_counter.values()
```

The `random` module provides another function called `choices` that takes weights as an optional argument.

```text
>>> random.choices(words, weights=weights)
```

And it takes another optional argument, `k`, that specifies the number of words to select.

```text
>>> random.seed(0)
>>> random_words = random.choices(words, weights=weights, k=6)
>>> random_words
['mended', 'room', 'i', 'in', 'like', 'i']
```

(If you're running a different version of Python, you might get different words — the `random` module's algorithms change between versions. The pattern is what matters: common words are more likely to be chosen.)

The result is a list of strings that we can join into something that looks more like a sentence.

```text
>>> ' '.join(random_words)
'mended room i in like i'
```

If you choose words from the book at random, you get a sense of the vocabulary, but a series of random words seldom makes sense because there is no relationship between successive words.
For example, in a real sentence you expect an article like "the" to be followed by an adjective or a noun, and probably not a verb or adverb.
So the next step is to look at these relationships between words.

## Bigrams

Instead of looking at one word at a time, now we'll look at sequences of two words, which are called **bigrams**.
A sequence of three words is called a **trigram**, and a sequence with some unspecified number of words is called an **n-gram**.

Let's write a program that finds all of the bigrams in the book and the number of times each one appears.
To store the results, we'll use a dictionary where:

* The keys are tuples of strings that represent bigrams, and

* The values are integers that represent frequencies.

```text
>>> bigram_counter = {}
```

The following function takes a list of two strings as a parameter.
First it makes a tuple of the two strings, which can be used as a key in a dictionary.
Then it adds the key to `bigram_counter`, if it doesn't exist, or increments the frequency if it does.

```python
def count_bigram(bigram: list[str]) -> None:
    key = tuple(bigram)
    if key not in bigram_counter:
        bigram_counter[key] = 1
    else:
        bigram_counter[key] += 1
```

As we go through the book, we have to keep track of each pair of consecutive words.
So if we see the sequence "man is not truly one", we would add the bigrams "man is", "is not", "not truly", and so on.

To keep track of these bigrams, we'll use a list called `window`, because it is like a window that slides over the pages of the book, showing only two words at a time.
Initially, `window` is empty.

```text
>>> window = []
```

We'll use the following function to process the words one at a time.

```python
def process_word(word: str) -> None:
    window.append(word)

    if len(window) == 2:
        count_bigram(window)
        window.pop(0)
```

The first time this function is called, it appends the given word to `window`.
Since there is only one word in the window, we don't have a bigram yet, so the function ends.

The second time it's called — and every time thereafter — it appends a second word to `window`.
Since there are two words in the window, it calls `count_bigram` to keep track of how many times each bigram appears.
Then it uses `pop` to remove the first word from the window.

The following program loops through the words in the book.

```text
>>> for line in open(filename):
...     for word in split_line(line):
...         word = clean_word(word)
...         process_word(word)
```

The result is a dictionary that maps from each bigram to the number of times it appears.
We can use `print_most_common` to see the most common bigrams.

```text
>>> print_most_common(bigram_counter)
178	('of', 'the')
139	('in', 'the')
94	('it', 'was')
80	('and', 'the')
73	('to', 'the')
```

Looking at these results, we can get a sense of which pairs of words are most likely to appear together.
We can also use the results to generate random text, like this.

```text
>>> random.seed(0)
>>> bigrams = list(bigram_counter)
>>> weights = bigram_counter.values()
>>> random_bigrams = random.choices(bigrams, weights=weights, k=6)
```

`bigrams` is a list of the bigrams that appear in the book.
`weights` is a list of their frequencies, so `random_bigrams` is a sample where the probability a bigram is selected is proportional to its frequency.

Here are the results.

```text
>>> for pair in random_bigrams:
...     print(' '.join(pair), end=' ')
begun to after this well hosts is if or above the laboratory
```

This way of generating text is better than choosing random words, but still doesn't make a lot of sense.

## Markov analysis

We can do better with Markov chain text analysis, which computes, for each word in a text, the list of words that come next.
As an example, we'll analyze these lyrics from the Monty Python song *Eric, the Half a Bee*:

```text
>>> song = """
... Half a bee, philosophically,
... Must, ipso facto, half not be.
... But half the bee has got to be
... Vis a vis, its entity. D'you see?
... """
```

To store the results, we'll use a dictionary that maps from each word to the list of words that follow it.

```text
>>> successor_map = {}
```

As an example, let's start with the first two words of the song.

```text
>>> first = 'half'
>>> second = 'a'
```

If the first word is not in `successor_map`, we have to add a new item that maps from the first word to a list containing the second word.

```text
>>> successor_map[first] = [second]
>>> successor_map
{'half': ['a']}
```

If the first word is already in the dictionary, we can look it up to get the list of successors we've seen so far, and append the new one.

```text
>>> first = 'half'
>>> second = 'not'
>>> successor_map[first].append(second)
>>> successor_map
{'half': ['a', 'not']}
```

The following function encapsulates these steps.

```python
def add_bigram(bigram: tuple[str, str]) -> None:
    first, second = bigram

    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)
```

If the same bigram appears more than once, the second word is added to the list more than once.
In this way, `successor_map` keeps track of how many times each successor appears.

As we did in the previous section, we'll use a list called `window` to store pairs of consecutive words.
And we'll use the following function to process the words one at a time.

```python
def process_word_bigram(word: str) -> None:
    window.append(word)

    if len(window) == 2:
        add_bigram(window)
        window.pop(0)
```

Here's how we use it to process the words in the song.

```text
>>> successor_map = {}
>>> window = []
>>> for word in song.split():
...     word = clean_word(word)
...     process_word_bigram(word)
```

And here are the results.

```text
>>> successor_map
{'half': ['a', 'not', 'the'],
 'a': ['bee', 'vis'],
 'bee': ['philosophically', 'has'],
 'philosophically': ['must'],
 'must': ['ipso'],
 'ipso': ['facto'],
 'facto': ['half'],
 'not': ['be'],
 'be': ['but', 'vis'],
 'but': ['half'],
 'the': ['bee'],
 'has': ['got'],
 'got': ['to'],
 'to': ['be'],
 'vis': ['a', 'its'],
 'its': ['entity'],
 'entity': ["d'you"],
 "d'you": ['see']}
```

The word `'half'` can be followed by `'a'`, `'not'`, or `'the'`.
The word `'a'` can be followed by `'bee'` or `'vis'`.
Most of the other words appear only once, so they are followed by only a single word.

Now let's analyze the book.

```text
>>> successor_map = {}
>>> window = []
>>> for line in open(filename):
...     for word in split_line(line):
...         word = clean_word(word)
...         process_word_bigram(word)
```

We can look up any word and find the words that can follow it.

```text
>>> successor_map['going']
['east', 'in', 'to', 'to', 'up', 'to', 'of']
```

In this list of successors, notice that the word `'to'` appears three times — the other successors only appear once.

## Generating text

We can use the results from the previous section to generate new text with the same relationships between consecutive words as in the original.
Here's how it works:

* Starting with any word that appears in the text, we look up its possible successors and choose one at random.

* Then, using the chosen word, we look up its possible successors, and choose one at random.

We can repeat this process to generate as many words as we want.
As an example, let's start with the word `'although'`.

```text
>>> word = 'although'
>>> successors = successor_map[word]
>>> successors
['i', 'a', 'it', 'the', 'we', 'they', 'i']
```

```text
>>> random.seed(2)
```

We can use `choice` to choose from the list with equal probability.

```text
>>> word = random.choice(successors)
>>> word
'i'
```

If the same word appears more than once in the list, it is more likely to be selected.

Repeating these steps, we can use the following loop to generate a longer series.

```text
>>> for i in range(10):
...     successors = successor_map[word]
...     word = random.choice(successors)
...     print(word, end=' ')
continue to hesitate and swallowed the smile withered from that
```

The result sounds more like a real sentence, but it still doesn't make much sense.

We can do better using more than one word as a key in `successor_map`.
For example, we can make a dictionary that maps from each bigram — or trigram — to the list of words that come next.
As an exercise, you'll have a chance to implement this analysis and see what the results look like.
## Debugging

At this point we are writing more substantial programs, and you might find that you are spending more time debugging.
If you are stuck on a difficult bug, here are the three R's of debugging — three things to try:

* **Reading:** Examine your code, read it back to yourself, and check that it says what you meant to say.

* **Running:** Experiment by making changes and running different versions. Often if you display the right thing at the right place in the program, the problem becomes obvious, but sometimes you have to experiment to figure out what to display.

* **Ruminating:** Take some time to think! What kind of errors are possible? What did you try last, and what did you see before you made that change? What did you learn from that?

Beginning programmers sometimes get stuck on one of these activities and forget the others. Each activity comes with its own failure mode.

For example, reading your code works if the problem is a typographical error, but not if the problem is a conceptual misunderstanding.
If you don't understand what your program does, you can read it 100 times and never see the error, because the error is in your head.

Running experiments can work, especially if you run small, simple tests.
But if you run experiments at random — without thinking or planning — you might spend a lot of time and learn little.
Sometimes you can run the same test over and over and think, "The test works sometimes, but not always. Why?"

A common cause of this kind of error is forgetting that the program is in an unexpected state.
You might set a variable to fix one error and forget to reset it for the next run.

Ruminating can work, but it can be hard to "see" the program with just your eyes.
It is often difficult to review code in your head and spot the error.
Reading and running are good complements to ruminating.

But even the best debugging techniques will fail if there are too many errors, or if the code you are trying to fix is too big and complicated.
Sometimes the best option is to retreat, simplifying the program until you get back to something that works.

Beginning programmers are often reluctant to retreat because they can't stand to delete a line of code (even if it's wrong). If it makes you feel better, copy your program into another file before you start stripping it down. Then you can copy the pieces back in slowly.

## Glossary

**default value:**
The value assigned to a parameter if no argument is provided.

**override:**
To replace a default value with an argument.

**deterministic:**
A deterministic program does the same thing each time it runs, given the same inputs.

**pseudorandom:**
A pseudorandom sequence of numbers appears to be random, but is generated by a deterministic program.

**bigram:**
A sequence of two elements, often words.

**trigram:**
A sequence of three elements.

**n-gram:**
A sequence with some unspecified number of elements.

## Code Exploration

If you want to see the chapter's concepts as runnable programs, try the three programs in the [`examples/`](examples/) folder, which form one small bench of stylometry — measuring what a text's vocabulary looks like — over the chapter's own `dr_jekyll.txt`: [`verbal_fingerprint.py`](examples/verbal_fingerprint.py) (the word-frequency counter, `subtract` to remove a stopword list, and top-N ranking with `second_element` as a sort key, which is the fingerprint), [`vocabulary_range.py`](examples/vocabulary_range.py) (how wide that vocabulary is: the distinct words, a word-length histogram, and a seeded weighted `random.choices` sample that sounds like the book because it is weighted by the book), and [`the_impersonator.py`](examples/the_impersonator.py) (building the `successor_map` and generating random text from it — fluent at the scale of a phrase, meaningless at the scale of a sentence). All three read `dr_jekyll.txt` — generate it first from the reading's opening section before running them. These are worked examples, not exercise solutions — work through the exercises below in their scaffold files.

## Exercises

### Virtual assistant exercises

These short exercises are best done by talking to your coding agent (the "VA"). Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about the algorithms in this chapter precisely.

1. **Rewrite `add_bigram` with `setdefault`.** Copy the `add_bigram` function and ask: "Can you rewrite this using the `setdefault` method?" Discuss how `d.setdefault(key, []).append(value)` replaces the `if key not in d: d[key] = []` pattern.
2. **How does Markov generation work?** Ask: "How does Markov chain text generation work?" Connect the answer to this chapter's implementation, and discuss how the algorithms coding assistants use are similar in many ways — at a much larger scale.

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: Trigram counting

Open [`exercises/ex01_trigram_counting.py`](exercises/ex01_trigram_counting.py) and complete the functions.

Hint: Write a function called `count_trigram` that is similar to `count_bigram`. Then write a function called `process_word_trigram` that is similar to `process_word_bigram` (but its window holds three words).

If you test your function with the text of *Dr. Jekyll and Mr. Hyde*, you should find that the most common trigram is "said the lawyer".

You can use the following loop to read the book and process the words.

```text
>>> trigram_counter = {}
>>> window = []
>>> for line in open(filename):
...     for word in split_line(line):
...         word = clean_word(word)
...         process_word_trigram(word)
```

Then use `print_most_common` to find the most common trigrams in the book.

```text
>>> print_most_common(trigram_counter)
```

### Exercise 2: Markov with bigram keys

Now let's implement Markov chain text analysis with a mapping from each bigram to a list of possible successors.

Open [`exercises/ex02_markov_bigram_keys.py`](exercises/ex02_markov_bigram_keys.py) and complete the function.

You can use the following loop to test your function with the lyrics of "Eric, the Half a Bee".

```text
>>> successor_map = {}
>>> window = []
>>> for string in song.split():
...     word = string.strip(punctuation).lower()
...     window.append(word)
...     if len(window) == 3:
...         add_trigram(window)
...         window.pop(0)
```

If your function works as intended, the predecessor `('half', 'a')` should map to a list with the single element `'bee'`.
In fact, as it happens, each bigram in this song appears only once, so all of the values in `successor_map` have a single element.

You can use the following loop to test your function with the words from the book.

```text
>>> successor_map = {}
>>> window = []
>>> for line in open(filename):
...     for word in split_line(line):
...         word = clean_word(word)
...         window.append(word)
...         if len(window) == 3:
...             add_trigram(window)
...             window.pop(0)
```

In the next exercise, you'll use the results to generate new random text.

### Exercise 3: Text generation with bigram keys

For this exercise, we'll assume that `successor_map` is a dictionary that maps from each bigram to the list of words that follow it.

Open [`exercises/ex03_text_generation.py`](exercises/ex03_text_generation.py) and write the generation loop (the steps are in the file's docstring).

If everything is working, you should find that the generated text is recognizably similar in style to the original, and some phrases make sense, but the text might wander from one topic to another.

As a bonus exercise, modify your solution to the last two exercises to use trigrams as keys in `successor_map`, and see what effect it has on the results.

---

← [Chapter 12: Tuples](../chapter12/reading-12-tuples.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 14: Files and Databases →](../chapter14/reading-14-files-and-databases.md)

## Attribution

Adapted from Chapter 12 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
