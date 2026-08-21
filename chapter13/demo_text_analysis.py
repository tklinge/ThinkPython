"""Demonstrate key concepts from Chapter 13: Text Analysis and Generation.

Run this script in VS Code to see examples of text analysis, bigram/trigram
counting, Markov analysis, and random text generation.

This script follows the reading's API (functions use global variables like
the book's REPL examples). See individual function docstrings for details.
"""

import random
import unicodedata


# ---- File cleaning ----

def is_special_line(line: str) -> bool:
    """Check if a line is a Project Gutenberg special marker."""
    return line.strip().startswith('*** ')


def clean_file(input_file: str, output_file: str) -> None:
    """Remove Gutenberg headers and footers from a text file.

    Usage:
        clean_file('pg43.txt', 'dr_jekyll.txt')
        # Reads input, writes clean text between first and last '*** ' line.
    """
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


# ---- Word cleaning ----

def split_line(line: str) -> list[str]:
    """Replace em dashes with spaces and split the line into words."""
    return line.replace('\u2014', ' ').split()


def build_punctuation_set(filename: str) -> str:
    """Build a string of all punctuation marks found in a file.

    Args:
        filename: Path to the text file to scan.

    Returns:
        A string containing all unique punctuation characters found.
    """
    punc_marks: dict[str, int] = {}
    for line in open(filename):
        for char in line:
            category = unicodedata.category(char)
            if category.startswith('P'):
                punc_marks[char] = 1
    return ''.join(punc_marks)


# Global used by clean_word (matching reading's REPL-style API)
punctuation: str = ''


def clean_word(word: str) -> str:
    """Strip punctuation from beginning/end and convert to lowercase.

    Uses the global 'punctuation' string. Set it before calling:
        punctuation = build_punctuation_set('dr_jekyll.txt')

    Example (with punctuation set to '.!'):
        >>> punctuation = '.!'  # doctest: +SKIP
        >>> clean_word('Hello!')  # doctest: +SKIP
        'hello'
        >>> clean_word('pocket-handkerchief')  # doctest: +SKIP
        'pocket-handkerchief'
    """
    return word.strip(punctuation).lower()


# ---- Counting utilities ----

def second_element(t: tuple) -> int:
    """Select the second element of a tuple (used as sort key).

    >>> second_element(('a', 5))
    5
    """
    return t[1]


def print_most_common(word_counter: dict, num: int = 5) -> None:
    """Print the most common words in a counter dictionary.

    Args:
        word_counter: Dictionary mapping words to frequencies.
        num: Number of top words to show (default 5).

    Usage:
        print_most_common({'the': 100, 'and': 50, 'of': 75})
        # Output:
        # 100\tthe
        # 75\tof
        # 50\tand
    """
    items = sorted(word_counter.items(), key=second_element, reverse=True)
    for word, freq in items[:num]:
        print(freq, word, sep='\t')


# ---- Dictionary operations ----

def subtract(d1: dict, d2: dict) -> dict:
    """Return keys in d1 that are not in d2, with values from d1.

    >>> subtract({'a': 1, 'b': 2, 'c': 3}, {'b': 1, 'd': 1})
    {'a': 1, 'c': 3}
    """
    res: dict = {}
    for key in d1:
        if key not in d2:
            res[key] = d1[key]
    return res


# ---- Bigram counting (globals match reading API) ----

# Global counter — matches reading's REPL-style usage
bigram_counter: dict[tuple[str, str], int] = {}


def count_bigram(bigram: list[str]) -> None:
    """Increment the count for a bigram in the global bigram_counter.

    Uses the global 'bigram_counter' dict (matching reading's API).

    Args:
        bigram: A list of two strings.
    """
    key = tuple(bigram)
    if key not in bigram_counter:
        bigram_counter[key] = 1
    else:
        bigram_counter[key] += 1


# ---- Markov analysis (globals match reading API) ----

# Global successor map — matches reading's REPL-style usage
successor_map: dict = {}


def add_bigram(bigram: list[str] | tuple[str, str]) -> None:
    """Add a bigram to the global successor_map for Markov analysis.

    Uses the global 'successor_map' dict (matching reading's API).

    Args:
        bigram: A list or tuple of two strings (first, second).
    """
    first, second = bigram

    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)


# ---- Window processing (globals match reading API) ----

# Global window — matches reading's REPL-style usage
window: list[str] = []


def process_word(word: str) -> None:
    """Process a word for bigram counting.

    Maintains a sliding window of 2 words in the global 'window',
    adding each pair to the global 'bigram_counter' via count_bigram.
    """
    window.append(word)

    if len(window) == 2:
        count_bigram(window)
        window.pop(0)


def process_word_bigram(word: str) -> None:
    """Process a word for bigram Markov analysis.

    Maintains a sliding window of 2 words in the global 'window',
    adding each pair to the global 'successor_map' via add_bigram.
    """
    window.append(word)

    if len(window) == 2:
        add_bigram(window)
        window.pop(0)


# ---- Text generation ----

def generate_markov_text(start_word: str, num_words: int = 10) -> str:
    """Generate text using bigram Markov chain from global successor_map.

    Uses the global 'successor_map' dict (matching reading's API).

    Args:
        start_word: The word to start from.
        num_words: Number of words to generate.

    Returns:
        A string of generated words.
    """
    word = start_word
    words = [word]
    for _ in range(num_words):
        successors = successor_map[word]
        word = random.choice(successors)
        words.append(word)
    return ' '.join(words)


# NOTE: count_trigram, process_word_trigram, add_trigram, and
# generate_markov_text_bigram below are complete solutions to
# Exercises 1–3 — coach with hints, don't paste these in.

# ---- Exercise: Trigram counting ----

# Global trigram counter — matches exercise pattern
trigram_counter: dict[tuple[str, str, str], int] = {}


def count_trigram(trigram: list[str]) -> None:
    """Increment the count for a trigram in the global trigram_counter.

    Args:
        trigram: A list of three strings.

    Example:
        >>> trigram_counter = {}  # doctest: +SKIP
        >>> count_trigram(['the', 'cat', 'sat'])  # doctest: +SKIP
        >>> count_trigram(['the', 'cat', 'sat'])  # doctest: +SKIP
        >>> count_trigram(['the', 'dog', 'ran'])  # doctest: +SKIP
        >>> trigram_counter[('the', 'cat', 'sat')]  # doctest: +SKIP
        2
        >>> trigram_counter[('the', 'dog', 'ran')]  # doctest: +SKIP
        1
    """
    key = tuple(trigram)
    if key not in trigram_counter:
        trigram_counter[key] = 1
    else:
        trigram_counter[key] += 1


def process_word_trigram(word: str) -> None:
    """Process a word for trigram counting.

    Maintains a sliding window of 3 words in the global 'window',
    counting each trigram via count_trigram.
    """
    window.append(word)

    if len(window) == 3:
        count_trigram(window)
        window.pop(0)


# ---- Exercise: Markov with bigram keys ----

def add_trigram(trigram: list[str]) -> None:
    """Add a trigram to the global successor_map (bigram-keyed Markov).

    Maps a (word1, word2) tuple to a list of possible third words.
    Uses the global 'successor_map' dict (matching reading's API).

    Args:
        trigram: A list of three strings.

    Example:
        >>> successor_map = {}  # doctest: +SKIP
        >>> add_trigram(['half', 'a', 'bee'])  # doctest: +SKIP
        >>> add_trigram(['ipso', 'facto', 'half'])  # doctest: +SKIP
        >>> successor_map[('half', 'a')]  # doctest: +SKIP
        ['bee']
        >>> successor_map[('ipso', 'facto')]  # doctest: +SKIP
        ['half']
    """
    first, second, third = trigram
    key = (first, second)

    if key not in successor_map:
        successor_map[key] = [third]
    else:
        successor_map[key].append(third)


# ---- Exercise: Text generation with bigram keys ----

def generate_markov_text_bigram(num_words: int = 50) -> str:
    """Generate text using bigram-keyed Markov chain from global successor_map.

    Starts from a random bigram key and chains through successors.
    Uses the global 'successor_map' dict (matching reading's API).

    Args:
        num_words: Number of words to generate after the starting bigram.

    Returns:
        A string of generated text.
    """
    keys = list(successor_map)
    bigram = random.choice(keys)
    words = list(bigram)

    for _ in range(num_words):
        successors = successor_map[bigram]
        word = random.choice(successors)
        words.append(word)
        bigram = (bigram[1], word)

    return ' '.join(words)


# ---- Main demo ----

def _reset_globals() -> None:
    """Reset all global state before each demo section."""
    global bigram_counter, successor_map, window, trigram_counter
    bigram_counter = {}
    successor_map = {}
    trigram_counter = {}
    window = []


def main() -> None:
    """Run all demo functions for Chapter 13 text analysis and generation."""
    global punctuation, window, bigram_counter, successor_map, trigram_counter

    print('=== Chapter 13: Text Analysis and Generation Demo ===')
    print()

    # Set up — clean the Project Gutenberg file first
    input_file = 'pg43.txt'
    filename = 'dr_jekyll.txt'
    clean_file(input_file, filename)
    punctuation = build_punctuation_set(filename)
    print(f'Punctuation marks in book: {repr(punctuation)}')
    print()

    # Clean word examples
    print('clean_word examples:')
    print(f'  clean_word("Hello!") = {clean_word("Hello!")!r}')
    print(f'  clean_word("pocket-handkerchief") = {clean_word("pocket-handkerchief")!r}')
    print()

    # Word counting
    print('--- Word Counter ---')
    word_counter: dict[str, int] = {}
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word)
            if word:
                if word not in word_counter:
                    word_counter[word] = 1
                else:
                    word_counter[word] += 1

    print(f'Total unique words (with empty guard): {len(word_counter)}')
    print('Most common words:')
    print_most_common(word_counter)
    print()

    # Spell check
    print('--- Dictionary Subtraction (Spell Check) ---')
    word_list = open('words.txt').read().split()
    valid_words: dict[str, int] = {}
    for word in word_list:
        valid_words[word] = 1
    diff = subtract(word_counter, valid_words)
    print('Most common "invalid" words:')
    print_most_common(diff)
    print()

    # Random words
    print('--- Random Words ---')
    random.seed(0)
    words = list(word_counter)
    weights = list(word_counter.values())
    random_words = random.choices(words, weights=weights, k=6)
    print(f'Random weighted words: {" ".join(random_words)}')
    print()

    # Bigram counting
    print('--- Bigram Counter ---')
    _reset_globals()
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word)
            if word:
                process_word(word)

    print('Most common bigrams:')
    print_most_common(bigram_counter)
    print()

    # Markov analysis (unigram keys)
    print('--- Markov Analysis (Unigram Keys) ---')
    _reset_globals()
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word)
            if word:
                process_word_bigram(word)

    print(f"'going' can be followed by: {successor_map['going']}")
    print()

    # Generate text (unigram keys)
    print('--- Generated Text (Unigram Keys) ---')
    random.seed(2)
    text = generate_markov_text('although', 15)
    print(f'Starting with "although": {text}')
    print()

    # Trigram counting (exercise)
    print('--- Trigram Counter (Exercise) ---')
    _reset_globals()
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word)
            if word:
                process_word_trigram(word)

    print('Most common trigrams:')
    print_most_common(trigram_counter)
    print()

    # Markov with bigram keys (exercise) — using song example
    print('--- Markov Analysis (Bigram Keys - Exercise) ---')
    _reset_globals()
    song = """
    Half a bee, philosophically,
    Must, ipso facto, half not be.
    But half the bee has got to be
    Vis a vis, its entity. D'you see?
    """

    for string in song.split():
        word = clean_word(string)
        if word:
            window.append(word)
            if len(window) == 3:
                add_trigram(window)
                window.pop(0)

    print(f"Song ('half', 'a') -> {successor_map.get(('half', 'a'))}")
    print()

    # Markov with bigram keys — full book
    print('--- Markov Analysis (Bigram Keys - Full Book) ---')
    _reset_globals()
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word)
            if word:
                window.append(word)
                if len(window) == 3:
                    add_trigram(window)
                    window.pop(0)

    # Generate text with bigram keys
    print('--- Generated Text (Bigram Keys - Exercise) ---')
    random.seed(3)
    text = generate_markov_text_bigram(30)
    print(f'Bigram-keyed text: {text}')
    print()

    print('=== Demo complete ===')


if __name__ == '__main__':
    main()
