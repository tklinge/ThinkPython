"""The impersonator: a Markov model that knows only what follows what.

Chapter 13 worked example, bench 3 of 3. The first two benches measure a
text's vocabulary. This one tries to **fake it**, using nothing but the
adjacency of words: build a `successor_map` that maps each word to the
list of words the book puts after it, then walk that map choosing a
successor at random. The result reads like the book at the scale of a
phrase and makes no sense at the scale of a sentence -- which is the
lesson: fluent-looking is not the same as understood.

Note: this is the reading's *unigram-keyed* Markov example (one word of
memory). The chapter's exercises build the *bigram-keyed* version -- that
code belongs in the exercise scaffolds, not here.

The chapter's tools, in the order they appear:

- ``add_bigram`` / ``process_word`` -- maintaining a two-slot window and
  the ``first -> [second, second, ...]`` map, with unpacking in the loop.
- ``build_successor_map`` -- the whole book in one pass.
- ``generate_markov_text`` -- ``random.choice`` over the successors.

Run from the chapter13 folder so the bare filename resolves:

    python3 examples/the_impersonator.py

``dr_jekyll.txt`` is generated from ``pg43.txt`` by the ``clean_file`` below
(the reading's cleaning step) and is not committed, so the program works
from a fresh copy of the repository.
"""

import random
import unicodedata


def is_special_line(line: str) -> bool:
    """Return True for the Project Gutenberg marker lines that bracket the book."""
    return line.strip().startswith('*** ')


def clean_file(input_file: str, output_file: str) -> None:
    """Write output_file containing only the book text of input_file.

    This is the reading's cleaning step as a function: read until the
    first `*** ` marker, copy the lines after it, and stop at the next
    marker. The `encoding` argument tells Python the file is UTF-8 text,
    so the book's accented characters read the same way on every computer.
    """
    reader = open(input_file, encoding='utf-8')
    writer = open(output_file, 'w', encoding='utf-8')

    for line in reader:
        if is_special_line(line):
            break

    for line in reader:
        if is_special_line(line):
            break
        writer.write(line)

    reader.close()
    writer.close()


def build_punctuation_set(filename: str) -> str:
    """Build a string of the punctuation marks that appear in a file."""
    punc_marks: dict[str, int] = {}
    for line in open(filename, encoding='utf-8'):
        for char in line:
            category = unicodedata.category(char)
            if category.startswith('P'):
                punc_marks[char] = 1
    return ''.join(punc_marks)


def clean_word(word: str, punctuation: str) -> str:
    """Strip punctuation from the ends of a word and lowercase it.

    >>> clean_word('Hello!', '.!')
    'hello'
    """
    return word.strip(punctuation).lower()


def add_bigram(bigram: list[str], successor_map: dict[str, list[str]]) -> None:
    """Add a bigram to `successor_map`: the first word maps to a list
    that includes the second word.

    >>> successor_map: dict[str, list[str]] = {}
    >>> add_bigram(['half', 'a'], successor_map)
    >>> add_bigram(['half', 'not'], successor_map)
    >>> successor_map['half']
    ['a', 'not']
    """
    first, second = bigram

    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)


def process_word(word: str, window: list[str],
                 successor_map: dict[str, list[str]]) -> None:
    """Add a word to the 2-word window; when the window is full, add
    the pair to `successor_map` and drop the oldest word.

    The impure-ness is the point: `window` and `successor_map` are both
    changed by the call.

    >>> window: list[str] = []
    >>> successor_map: dict[str, list[str]] = {}
    >>> process_word('a', window, successor_map)
    >>> window
    ['a']
    >>> process_word('man', window, successor_map)
    >>> window
    ['man']
    >>> successor_map
    {'a': ['man']}
    """
    window.append(word)

    if len(window) == 2:
        add_bigram(window, successor_map)
        window.pop(0)


def build_successor_map(filename: str, punctuation: str) -> dict[str, list[str]]:
    """Build the word -> successor-words map for a text file."""
    successor_map: dict[str, list[str]] = {}
    window: list[str] = []
    for line in open(filename, encoding='utf-8'):
        for word in line.replace('\u2014', ' ').split():
            word = clean_word(word, punctuation)
            if word != '':
                process_word(word, window, successor_map)
    return successor_map


def generate_markov_text(successor_map: dict[str, list[str]], start_word: str,
                         num_words: int = 10) -> str:
    """Walk the successor map from `start_word`, choosing each
    successor at random, and return `num_words` new words as a string.

    The result has `num_words` + 1 words in it: the start word plus the
    `num_words` that were drawn after it.

    The caller seeds `random` first for reproducible output -- and so
    does this doctest, which is why it can predict the words.

    >>> random.seed(7)
    >>> generate_markov_text({'a': ['b'], 'b': ['c', 'a'], 'c': ['b']},
    ...                      'a', 6)
    'a b c b c b c'
    """
    word = start_word
    words = [word]
    for _ in range(num_words):
        successors = successor_map[word]
        word = random.choice(successors)
        words.append(word)
    return ' '.join(words)


if __name__ == '__main__':
    print('Bench 3 of 3: the impersonator')
    print('Preparing dr_jekyll.txt from pg43.txt ...')
    clean_file('pg43.txt', 'dr_jekyll.txt')

    punctuation = build_punctuation_set('dr_jekyll.txt')
    successor_map = build_successor_map('dr_jekyll.txt', punctuation)

    print('Successor map: ' + str(len(successor_map)) + ' distinct words\n')
    print("'going' can be followed by: " + str(successor_map['going']) + '\n')

    random.seed(2)
    print('Generated text starting from "although":')
    print(generate_markov_text(successor_map, 'although', 15))
    print('\nPlausible phrasing, no meaning -- frequency is not understanding.')
