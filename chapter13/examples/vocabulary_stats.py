"""Vocabulary statistics for Dr. Jekyll and Mr. Hyde.

Chapter 13 worked example: the distinct vocabulary words (a counter
is a dictionary, and its keys are the words, each exactly once), a
histogram of word lengths built as a counter, and a weighted random
sample of words using `random.choices` with the frequencies as
weights and a fixed seed, so the sample is reproducible.

Run from the chapter13 folder so the bare filename resolves:

    python3 examples/vocabulary_stats.py

`dr_jekyll.txt` is generated from `pg43.txt` by the `clean_file` below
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


def count_words(filename: str, punctuation: str) -> dict[str, int]:
    """Count how often each cleaned word appears in a text file."""
    counter: dict[str, int] = {}
    for line in open(filename, encoding='utf-8'):
        for word in line.replace('\u2014', ' ').split():
            word = clean_word(word, punctuation)
            if word != '':
                counter[word] = counter.get(word, 0) + 1
    return counter


def length_histogram(counter: dict[str, int]) -> dict[int, int]:
    """Count how many words there are of each length.

    The dictionary's keys are the distinct words, so iterating the
    word counter visits each word exactly once.
    """
    lengths: dict[int, int] = {}
    for word in counter:
        length = len(word)
        lengths[length] = lengths.get(length, 0) + 1
    return lengths


def random_sample(counter: dict[str, int], k: int, seed: int) -> list[str]:
    """Choose `k` words at random, weighted by their frequencies.

    Common words are more likely to be chosen. Seeding `random`
    first makes the sample reproducible.
    """
    random.seed(seed)
    words = list(counter)
    weights = list(counter.values())
    return random.choices(words, weights=weights, k=k)


if __name__ == '__main__':
    print('Preparing dr_jekyll.txt from pg43.txt ...')
    clean_file('pg43.txt', 'dr_jekyll.txt')

    punctuation = build_punctuation_set('dr_jekyll.txt')
    word_counter = count_words('dr_jekyll.txt', punctuation)

    print('Vocabulary size: ' + str(len(word_counter)) + ' words\n')

    histogram = length_histogram(word_counter)
    print('Longest word: ' + str(max(histogram)) + ' letters\n')

    print('Words of each length:')
    for length in sorted(histogram):
        print(length, histogram[length], sep='\t')

    print('\nTotal words: ' + str(sum(histogram.values())) + ' '
          '(check: matches vocabulary size)')

    print('\nWeighted random sample (seed 0):')
    print(' '.join(random_sample(word_counter, 10, 0)))
