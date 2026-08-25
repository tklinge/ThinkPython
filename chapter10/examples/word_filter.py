"""Filter and report on the words.txt word list.

Chapter 10 worked example: building a list by appending in a loop,
filtering with conditionals, looping with `for` over a list, and
membership tests with `in` — combining Chapter 10 lists with
Chapter 8 file reading.

Run from the chapter10 folder so the bare filename resolves:

    python3 examples/word_filter.py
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


def words_in_range(words: list[str], min_len: int, max_len: int) -> list[str]:
    """Return the words whose length is between min_len and max_len."""
    result: list[str] = []
    for word in words:
        if min_len <= len(word) <= max_len:
            result.append(word)
    return result


def count_containing(words: list[str], letter: str) -> int:
    """Return how many of the words contain the given letter."""
    count = 0
    for word in words:
        if letter in word:
            count += 1
    return count


if __name__ == '__main__':
    words = load_words('words.txt')
    if len(words) == 0:
        print('No words found in words.txt — run this from the chapter10 folder.')
    else:
        medium = words_in_range(words, 4, 8)
        z_count = count_containing(medium, 'z')
        print('Word list: ' + str(len(words)) + ' words')
        print('Words of 4-8 letters: ' + str(len(medium)))
        print('Of those, containing "z": ' + str(z_count))
        sample: list[str] = []
        for word in medium:
            if 'z' in word:
                sample.append(word)
                if len(sample) == 5:
                    break
        print('Sample: ' + ', '.join(sample))
        print('First word: "' + words[0] + '"  Last word: "' + words[-1] + '"')
