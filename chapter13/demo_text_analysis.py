"""Demonstrate key concepts from Chapter 13: Text Analysis and Generation.

Run this script in VS Code to see examples of text analysis, bigram/trigram
counting, Markov analysis, and random text generation.
"""

import random
import unicodedata


# ---- File cleaning ----

def is_special_line(line):
    """Check if a line is a Project Gutenberg special marker."""
    return line.strip().startswith('*** ')


def clean_file(input_file, output_file):
    """Remove Gutenberg headers and footers from a text file.

    Usage:
        clean_file('data/pg43.txt', 'dr_jekyll.txt')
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

def split_line(line):
    """Replace em dashes with spaces and split the line into words."""
    return line.replace('—', ' ').split()


def build_punctuation_set(filename):
    """Build a string of all punctuation marks found in a file.

    Args:
        filename: Path to the text file to scan.

    Returns:
        A string containing all unique punctuation characters found.
    """
    punc_marks = {}
    for line in open(filename):
        for char in line:
            category = unicodedata.category(char)
            if category.startswith('P'):
                punc_marks[char] = 1
    return ''.join(punc_marks)


def clean_word(word, punctuation):
    """Strip punctuation from beginning/end and convert to lowercase.

    >>> clean_word('Hello!', '.!')
    'hello'
    >>> clean_word('pocket-handkerchief', '.!')
    'pocket-handkerchief'
    """
    return word.strip(punctuation).lower()


# ---- Counting utilities ----

def second_element(t):
    """Select the second element of a tuple (used as sort key).

    >>> second_element(('a', 5))
    5
    """
    return t[1]


def print_most_common(word_counter, num=5):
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

def subtract(d1, d2):
    """Return keys in d1 that are not in d2, with values from d1.

    >>> subtract({'a': 1, 'b': 2, 'c': 3}, {'b': 1, 'd': 1})
    {'a': 1, 'c': 3}
    """
    res = {}
    for key in d1:
        if key not in d2:
            res[key] = d1[key]
    return res


# ---- Bigram counting ----

def count_bigram(bigram, bigram_counter):
    """Increment the count for a bigram in the counter dictionary.

    Args:
        bigram: A list of two strings.
        bigram_counter: Dictionary mapping (word1, word2) tuples to counts.
    """
    key = tuple(bigram)
    if key not in bigram_counter:
        bigram_counter[key] = 1
    else:
        bigram_counter[key] += 1


# ---- Markov analysis ----

def add_bigram(bigram, successor_map):
    """Add a bigram to the successor map for Markov analysis.

    Args:
        bigram: A list or tuple of two strings (first, second).
        successor_map: Dict mapping each word to list of possible successors.
    """
    first, second = bigram

    if first not in successor_map:
        successor_map[first] = [second]
    else:
        successor_map[first].append(second)


def process_word_bigram(word, window, successor_map):
    """Process a word for bigram Markov analysis.

    Maintains a sliding window of 2 words, adding each pair to the map.

    Args:
        word: The word to process.
        window: List used as a sliding window (modified in place).
        successor_map: Dict mapping words to successor lists.
    """
    window.append(word)

    if len(window) == 2:
        add_bigram(window, successor_map)
        window.pop(0)


# ---- Text generation ----

def generate_markov_text(successor_map, start_word, num_words=10):
    """Generate text using bigram Markov chain.

    Args:
        successor_map: Dict mapping words to lists of possible successors.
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


# ---- Exercise solutions ----

def count_trigram(trigram, trigram_counter):
    """Increment the count for a trigram in the counter dictionary.

    Args:
        trigram: A list of three strings.
        trigram_counter: Dictionary mapping (w1, w2, w3) tuples to counts.

    >>> tc = {}
    >>> count_trigram(['the', 'cat', 'sat'], tc)
    >>> count_trigram(['the', 'cat', 'sat'], tc)
    >>> count_trigram(['the', 'dog', 'ran'], tc)
    >>> tc[('the', 'cat', 'sat')]
    2
    >>> tc[('the', 'dog', 'ran')]
    1
    """
    key = tuple(trigram)
    if key not in trigram_counter:
        trigram_counter[key] = 1
    else:
        trigram_counter[key] += 1


def process_word_trigram(word, window, counter_func, trigram_counter):
    """Process a word for trigram counting.

    Maintains a sliding window of 3 words, counting each trigram.

    Args:
        word: The word to process.
        window: List used as a sliding window (modified in place).
        counter_func: Function to call with the trigram (e.g., count_trigram or add_trigram).
        trigram_counter: The counter or successor dictionary.
    """
    window.append(word)

    if len(window) == 3:
        counter_func(window, trigram_counter)
        window.pop(0)


def add_trigram(trigram, successor_map):
    """Add a trigram to the successor map for bigram-keyed Markov analysis.

    Maps a (word1, word2) tuple to a list of possible third words.

    Args:
        trigram: A list of three strings.
        successor_map: Dict mapping bigram tuples to successor word lists.

    >>> sm = {}
    >>> add_trigram(['half', 'a', 'bee'], sm)
    >>> add_trigram(['ipso', 'facto', 'half'], sm)
    >>> sm[('half', 'a')]
    ['bee']
    >>> sm[('ipso', 'facto')]
    ['half']
    """
    first, second, third = trigram
    key = (first, second)

    if key not in successor_map:
        successor_map[key] = [third]
    else:
        successor_map[key].append(third)


def process_word_trigram_markov(word, window, successor_map):
    """Process a word for trigram Markov analysis (bigram keys).

    Maintains a sliding window of 3 words, adding each trigram to the map.

    Args:
        word: The word to process.
        window: List used as a sliding window (modified in place).
        successor_map: Dict mapping bigram tuples to successor lists.
    """
    window.append(word)

    if len(window) == 3:
        add_trigram(window, successor_map)
        window.pop(0)


def generate_markov_text_bigram(successor_map, num_words=50):
    """Generate text using bigram-keyed Markov chain.

    Starts from a random bigram key and chains through successors.

    Args:
        successor_map: Dict mapping bigram tuples to successor word lists.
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

if __name__ == '__main__':
    print('=== Chapter 13: Text Analysis and Generation Demo ===')
    print()

    # Set up
    filename = 'dr_jekyll.txt'
    punctuation = build_punctuation_set(filename)
    print(f'Punctuation marks in book: {repr(punctuation)}')
    print()

    # Clean word examples
    print('clean_word examples:')
    print(f'  clean_word("Hello!", punctuation) = {clean_word("Hello!", punctuation)!r}')
    print(f'  clean_word("pocket-handkerchief", punctuation) = {clean_word("pocket-handkerchief", punctuation)!r}')
    print()

    # Word counting
    print('--- Word Counter ---')
    word_counter = {}
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word, punctuation)
            if word:
                if word not in word_counter:
                    word_counter[word] = 1
                else:
                    word_counter[word] += 1

    print(f'Total unique words: {len(word_counter)}')
    print('Most common words:')
    print_most_common(word_counter)
    print()

    # Spell check
    print('--- Dictionary Subtraction (Spell Check) ---')
    word_list = open('data/words.txt').read().split()
    valid_words = {word: 1 for word in word_list}
    diff = subtract(word_counter, valid_words)
    print('Most common "invalid" words:')
    print_most_common(diff)
    print()

    # Random words
    print('--- Random Words ---')
    random.seed(0)
    words = list(word_counter)
    weights = word_counter.values()
    random_words = random.choices(words, weights=weights, k=6)
    print(f'Random weighted words: {" ".join(random_words)}')
    print()

    # Bigram counting
    print('--- Bigram Counter ---')
    bigram_counter = {}
    window = []
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word, punctuation)
            if word:
                window.append(word)
                if len(window) == 2:
                    count_bigram(window, bigram_counter)
                    window.pop(0)

    print('Most common bigrams:')
    print_most_common(bigram_counter)
    print()

    # Markov analysis (unigram keys)
    print('--- Markov Analysis (Unigram Keys) ---')
    successor_map = {}
    window = []
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word, punctuation)
            if word:
                process_word_bigram(word, window, successor_map)

    print(f"'going' can be followed by: {successor_map['going']}")
    print()

    # Generate text (unigram keys)
    print('--- Generated Text (Unigram Keys) ---')
    random.seed(2)
    text = generate_markov_text(successor_map, 'although', 15)
    print(f'Starting with "although": {text}')
    print()

    # Trigram counting (exercise)
    print('--- Trigram Counter (Exercise) ---')
    trigram_counter = {}
    window = []
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word, punctuation)
            if word:
                process_word_trigram(word, window, count_trigram, trigram_counter)

    print('Most common trigrams:')
    print_most_common(trigram_counter)
    print()

    # Markov with bigram keys (exercise)
    print('--- Markov Analysis (Bigram Keys - Exercise) ---')
    song = """
    Half a bee, philosophically,
    Must, ipso facto, half not be.
    But half the bee has got to be
    Vis a vis, its entity. D'you see?
    """

    successor_map_song = {}
    window = []
    for string in song.split():
        word = clean_word(string, punctuation)
        if word:
            process_word_trigram_markov(word, window, successor_map_song)

    print(f"Song ('half', 'a') -> {successor_map_song.get(('half', 'a'))}")
    print()

    # Generate text with bigram keys
    print('--- Generated Text (Bigram Keys - Exercise) ---')
    successor_map_book = {}
    window = []
    for line in open(filename):
        for word in split_line(line):
            word = clean_word(word, punctuation)
            if word:
                process_word_trigram_markov(word, window, successor_map_book)

    random.seed(3)
    text = generate_markov_text_bigram(successor_map_book, 30)
    print(f'Bigram-keyed text: {text}')
    print()

    print('=== Demo complete ===')
