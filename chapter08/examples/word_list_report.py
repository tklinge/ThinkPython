"""Evidence locker: a census of the 113,783-word list.

Chapter 8 worked example. You've been handed the case file ``words.txt``
and asked for a full census. The file shows the chapter's iteration
ideas at work:

- ``count_words`` — a plain *counter* over a ``for`` loop.
- ``longest_word`` / ``shortest_word`` — tracking a *running* maximum
  and minimum, updated by a conditional on each pass.
- ``count_with_e`` — the ``in`` operator to test membership.

Run from the chapter08 folder so the bare filename resolves:

    python3 examples/word_list_report.py
"""


def count_words(filename: str) -> int:
    """Return the total number of words in the word list.

    Blank lines are skipped.
    """
    total = 0
    for line in open(filename):
        word = line.strip()
        if word != '':
            total += 1
    return total


def longest_word(filename: str) -> str:
    """Return the longest word in the word list.

    On a tie, the first word in the file wins.
    """
    longest = ''
    for line in open(filename):
        word = line.strip()
        if len(word) > len(longest):
            longest = word
    return longest


def shortest_word(filename: str) -> str:
    """Return the shortest word in the word list (ignoring blank lines)."""
    shortest = ''
    for line in open(filename):
        word = line.strip()
        if word != '':
            if shortest == '' or len(word) < len(shortest):
                shortest = word
    return shortest


def count_with_e(filename: str) -> int:
    """Return how many words in the list contain the letter "e"."""
    count = 0
    for line in open(filename):
        word = line.strip()
        if 'e' in word.lower():
            count += 1
    return count


if __name__ == "__main__":
    filename = 'words.txt'
    total = count_words(filename)
    if total == 0:
        print('No words found in ' + filename + '!')
    else:
        longest = longest_word(filename)
        shortest = shortest_word(filename)
        with_e = count_with_e(filename)
        print('Word list: ' + filename)
        print('Total words: ' + str(total))
        print('Longest word: ' + longest + ' (' + str(len(longest)) + ' letters)')
        print('Shortest word: ' + shortest + ' (' + str(len(shortest)) + ' letters)')
        print('Words containing "e": ' + str(with_e)
              + ' (' + str(round(with_e / total * 100, 1)) + '%)')
