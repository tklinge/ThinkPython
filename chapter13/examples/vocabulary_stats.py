"""Vocabulary statistics for Dr. Jekyll and Mr. Hyde.

Chapter 13 worked example: the vocabulary as a set (sets hold only
distinct elements, so the unique words come for free), a histogram of
word lengths built as a counter, and a weighted random sample of
words using `random.choices` with the frequencies as weights and a
fixed seed, so the sample is reproducible.

Run from the chapter13 folder so the bare filename resolves:

    python3 examples/vocabulary_stats.py
"""

import random
import unicodedata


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


def length_histogram(words: set[str]) -> dict[int, int]:
    """Count how many words there are of each length."""
    counter: dict[int, int] = {}
    for word in words:
        length = len(word)
        counter[length] = counter.get(length, 0) + 1
    return counter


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
    try:
        punctuation = build_punctuation_set('dr_jekyll.txt')
        word_counter = count_words('dr_jekyll.txt', punctuation)
    except FileNotFoundError:
        raise SystemExit('dr_jekyll.txt not found — run this from the chapter13 folder.')

    vocabulary = set(word_counter)
    print(f'Vocabulary size: {len(vocabulary)} words\n')

    histogram = length_histogram(vocabulary)
    print(f'Longest word: {max(histogram)} letters\n')

    print('Words of each length:')
    for length in sorted(histogram):
        print(length, histogram[length], sep='\t')

    print(f'\nTotal words: {sum(histogram.values())} '
          f'(check: matches vocabulary size)')

    print('\nWeighted random sample (seed 0):')
    print(' '.join(random_sample(word_counter, 10, 0)))
