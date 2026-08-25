"""Letter search tools.

Chapter 8 worked example: counters and linear search over a string with
an index variable (the chapter's accumulator pattern), combined with
Chapter 7 return-value design — functions that return counts and
positions, including a sentinel value for "not found". The input
validation below uses `while` loops to retry until the input is valid:
`while` is the loop Python provides for retrying until a condition is
met, and this edition doesn't cover it in a dedicated section, so ask
your coding assistant to walk you through it.
"""


def count_letter(word: str, letter: str) -> int:
    """Return the number of times letter appears in word.

    Case-insensitive.

    >>> count_letter('banana', 'a')
    3
    >>> count_letter('banana', 'z')
    0
    >>> count_letter('Banana', 'A')
    3
    """
    count = 0
    for char in word.lower():
        if char == letter.lower():
            count += 1
    return count


def find_letter(word: str, letter: str) -> int:
    """Return the index of the first occurrence of letter in word.

    Returns -1 if letter is not in word (a sentinel value, like
    returning a special number to mean "no result").

    >>> find_letter('banana', 'a')
    1
    >>> find_letter('banana', 'b')
    0
    >>> find_letter('banana', 'z')
    -1
    """
    index = 0
    for char in word:
        if char == letter:
            return index
        index += 1
    return -1


def letter_report(word: str, letter: str) -> None:
    """Print a small report about letter's appearances in word."""
    total = count_letter(word, letter)
    first = find_letter(word, letter)
    print("'" + letter + "' appears " + str(total) + " time(s) in '" + word + "'" + ".")
    if total > 0:
        print('First appearance at index ' + str(first) + '.')


if __name__ == "__main__":
    word = input('Enter a word: ')
    while word == '':
        word = input('The word cannot be empty. Enter a word: ')
    letter = input('Enter a letter to count: ')
    while len(letter) != 1:
        letter = input('Enter a single letter: ')
    letter_report(word, letter)
