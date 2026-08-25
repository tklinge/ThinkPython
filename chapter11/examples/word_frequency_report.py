"""Frequency report over the words.txt word list.

Chapter 11 worked example: building a histogram (a dictionary that maps
each key to a count) with the collection pattern
`counter[key] = counter.get(key, 0) + 1`, iterating over keys, and
looping to find the key with the largest count — combining Chapter 11
dictionaries with Chapter 8 file reading.

Run from the chapter11 folder so the bare filename resolves:

    python3 examples/word_frequency_report.py
"""


def load_words(filename: str) -> list[str]:
    """Read a word list file and return its words as a list.

    Blank lines are skipped.
    """
    words: list[str] = []
    for line in open(filename):
        word = line.strip()
        if word != '':
            words.append(word)
    return words


def count_first_letters(words: list[str]) -> dict[str, int]:
    """Count how many words start with each letter (a histogram)."""
    counter: dict[str, int] = {}
    for word in words:
        first = word[0]
        counter[first] = counter.get(first, 0) + 1
    return counter


def count_lengths(words: list[str]) -> dict[int, int]:
    """Count how many words have each length (a histogram of lengths)."""
    counter: dict[int, int] = {}
    for word in words:
        counter[len(word)] = counter.get(len(word), 0) + 1
    return counter


def key_with_max_count(counter: dict) -> str:
    """Return the key whose count is the largest in the dictionary."""
    best_key = sorted(counter)[0]
    for key in counter:
        if counter[key] > counter[best_key]:
            best_key = key
    return best_key


def report(counter: dict[str, int], label: str) -> None:
    """Print a table of counts for every key, in sorted key order."""
    print('--- ' + label + ' ---')
    for key in sorted(counter):
        print(str(key) + ': ' + str(counter[key]))


if __name__ == '__main__':
    words = load_words('words.txt')
    if len(words) == 0:
        print('No words found in words.txt — run this from the chapter11 folder.')
    else:
        print('Word list: ' + str(len(words)) + ' words')
        first_letters = count_first_letters(words)
        report(first_letters, 'First-letter counts')
        top_letter = key_with_max_count(first_letters)
        print('Most common first letter: "' + top_letter + '" '
              '(' + str(first_letters[top_letter]) + ' words)')
        lengths = count_lengths(words)
        report(lengths, 'Word-length counts')
        top_length = key_with_max_count(lengths)
        print('Most common word length: ' + str(top_length) + ' '
              '(' + str(lengths[top_length]) + ' words)')
