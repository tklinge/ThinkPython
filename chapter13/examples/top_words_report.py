"""Ranked report: the most common "content" words in Dr. Jekyll and Mr. Hyde.

Chapter 13 worked example: build the word-frequency counter over the
chapter-local `dr_jekyll.txt` (split, remove punctuation with the
chapter's punctuation set, lowercase), then use `subtract` to remove a
set of "stopwords" (the high-frequency function words), and rank the
rest most frequent first with `second_element` as a sort key —
Chapter 13 counters and dictionary subtraction combined with
Chapter 12's tuple sort-key pattern.

Run from the chapter13 folder so the bare filename resolves:

    python3 examples/top_words_report.py
"""

import unicodedata

# High-frequency function words to filter out of the report.
STOPWORDS: frozenset[str] = frozenset({
    'a', 'about', 'above', 'after', 'again', 'all', 'and', 'an', 'any',
    'are', 'as', 'at', 'be', 'because', 'been', 'before', 'being', 'but',
    'by', 'can', 'come', 'could', 'did', 'do', 'down', 'for', 'from',
    'get', 'go', 'had', 'has', 'have', 'he', 'her', 'here', 'him', 'his',
    'how', 'i', 'if', 'in', 'into', 'is', 'it', 'its', 'just', 'like',
    'made', 'make', 'man', 'men', 'more', 'must', 'my', 'no', 'not',
    'of', 'off', 'on', 'one', 'or', 'other', 'our', 'out', 'she', 'so',
    'some', 'such', 'than', 'that', 'the', 'their', 'them', 'then',
    'there', 'these', 'they', 'this', 'those', 'to', 'too', 'two',
    'under', 'up', 'upon', 'us', 'very', 'was', 'we', 'were', 'what',
    'when', 'which', 'while', 'who', 'will', 'with', 'you',
})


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
    >>> clean_word('pocket-handkerchief', '.!-')
    'pocket-handkerchief'
    """
    return word.strip(punctuation).lower()


def count_words(filename: str, punctuation: str) -> dict[str, int]:
    """Count how often each cleaned word appears in a text file.

    Em dashes are replaced with spaces so the words they join
    split apart.
    """
    counter: dict[str, int] = {}
    for line in open(filename, encoding='utf-8'):
        for word in line.replace('\u2014', ' ').split():
            word = clean_word(word, punctuation)
            if word != '':
                counter[word] = counter.get(word, 0) + 1
    return counter


def subtract(d1: dict, d2: dict) -> dict:
    """Return the keys in d1 that are not in d2, with values from d1.

    >>> subtract({'a': 1, 'b': 2, 'c': 3}, {'b': 1, 'd': 1})
    {'a': 1, 'c': 3}
    """
    res: dict = {}
    for key in d1:
        if key not in d2:
            res[key] = d1[key]
    return res


def index_stopwords(words: frozenset[str]) -> dict[str, int]:
    """Index a word set: a dictionary that maps each word to 1.

    (Same shape as the reading's `valid_words` dictionary from the
    dictionary-subtraction spell check.)
    """
    indexed: dict[str, int] = {}
    for word in words:
        indexed[word] = 1
    return indexed


def second_element(t: tuple) -> int:
    """Return the second element of a (word, count) item tuple.

    Used as a sort key so the most frequent words rank first.

    >>> second_element(('lawyer', 9))
    9
    """
    return t[1]


def top_words(counter: dict[str, int], n: int = 10) -> list[tuple[str, int]]:
    """Return the `n` most frequent words as (word, count) tuples."""
    items = sorted(counter.items(), key=second_element, reverse=True)
    return items[:n]


if __name__ == '__main__':
    try:
        punctuation = build_punctuation_set('dr_jekyll.txt')
        word_counter = count_words('dr_jekyll.txt', punctuation)
    except FileNotFoundError:
        raise SystemExit('dr_jekyll.txt not found — run this from the chapter13 folder.')

    print(f'Vocabulary size: {len(word_counter)} words\n')

    content = subtract(word_counter, index_stopwords(STOPWORDS))
    print(f'After removing {len(STOPWORDS)} stopwords: {len(content)} words\n')

    print('Most common content words:')
    for word, count in top_words(content, 15):
        print(count, word, sep='\t')
