"""Demonstrate key concepts from Chapter 9: Strings and Regular Expressions.

Run this script in VS Code to see examples of string indexing, slicing,
methods, file processing, and regular expressions.
"""
import re


def is_special_line(line: str) -> bool:
    """Check if a line is a Project Gutenberg marker line."""
    return line.startswith('*** ')


def compare_word(word: str) -> None:
    """Compare a word to 'banana' alphabetically."""
    if word < 'banana':
        print(word, 'comes before banana.')
    elif word > 'banana':
        print(word, 'comes after banana.')
    else:
        print('All right, banana.')


def find_first(pattern: str, filename: str = 'pg345_cleaned.txt') -> re.Match | None:
    """Find the first line in a file that matches a regex pattern."""
    for line in open(filename):
        result = re.search(pattern, line)
        if result is not None:
            return result
    return None


def count_matches(pattern: str, filename: str = 'pg345_cleaned.txt') -> int:
    """Count the number of lines matching a regex pattern."""
    count = 0
    for line in open(filename):
        result = re.search(pattern, line)
        if result is not None:
            count += 1
    return count


# NOTE: head below is a complete solution to Exercise 2 — coach with
# hints, don't paste it in.

def head(filename: str, num_lines: int, outfilename: str | None = None) -> None:
    """Read the first num_lines from a file. Write to outfilename or print.

    Args:
        filename: Name of the file to read.
        num_lines: Number of lines to read.
        outfilename: Name of the file to write to. If None, display the lines.

    Requires pg345_cleaned.txt (created by running the cleaning code in the reading).

    Usage:
        head('pg345_cleaned.txt', 10)  # prints first 10 lines
        head('pg345_cleaned.txt', 100, 'pg345_cleaned_100_lines.txt')

    """
    if outfilename is None:
        for i, line in enumerate(open(filename)):
            if i >= num_lines:
                break
            print(line, end='')
    else:
        writer = open(outfilename, 'w')
        for i, line in enumerate(open(filename)):
            if i >= num_lines:
                break
            writer.write(line)
        writer.close()


def uses_any(word: str, letters: str) -> bool:
    """Check if word contains any of the letters.

    >>> uses_any('apple', 'xyz')
    False
    >>> uses_any('apple', 'pie')
    True
    """
    for letter in word.lower():
        if letter in letters.lower():
            return True
    return False


# NOTE: check_word and check_word2 below are complete solutions to
# Exercises 3 and 4 — coach with hints, don't paste these in.

def check_word(word: str) -> bool:
    """Check if a 5-letter word could be the Wordle target given clues.

    Clues: E is in word (not in positions 2,4 from SPADE/CLERK),
    T/I/D/S/P/A/C/L/R/K are NOT in the word.

    >>> check_word('BEGIN')
    True
    >>> check_word('APPLE')
    False
    >>> check_word('EAGLE')
    False
    """
    if len(word) != 5:
        return False

    lowercase = word.lower()

    # Must contain 'e'
    if 'e' not in lowercase:
        return False

    # E cannot be at position 2 (from CLERK) or 4 (from SPADE)
    # CLERK: C-L-E-R-K, E at index 2
    # SPADE: S-P-A-D-E, E at index 4
    if lowercase[2] == 'e' or lowercase[4] == 'e':
        return False

    # None of these letters appear in the word
    eliminated = 'spadclrk'
    if uses_any(word, eliminated):
        return False

    return True


def check_word2(word: str) -> bool:
    """Extended Wordle check: also TOTEM guess.

    TOTEM: T-O-T-E-M. E is still not in right place (index 3),
    M IS in right place (index 4).

    >>> check_word2('FEMES')
    False
    """
    if not check_word(word):
        return False

    lowercase = word.lower()

    # From TOTEM: M must be at index 4
    if lowercase[4] != 'm':
        return False

    # From TOTEM: E is still not in right place (index 3)
    if lowercase[3] == 'e':
        return False

    # T and O are not in the word (from TOTEM, only E and M had results)
    if 't' in lowercase or 'o' in lowercase:
        return False

    return True


if __name__ == '__main__':
    print('=== Chapter 9: Strings and Regular Expressions ===')
    print()

    # String indexing and slicing
    fruit = 'banana'
    print(f'fruit = {fruit!r}')
    print(f'fruit[0] = {fruit[0]!r}')
    print(f'fruit[-1] = {fruit[-1]!r}')
    print(f'fruit[0:3] = {fruit[0:3]!r}')
    print(f'fruit[3:] = {fruit[3:]!r}')
    print(f'fruit[:] = {fruit[:]!r}')
    print(f'len(fruit) = {len(fruit)}')
    print()

    # Immutability
    greeting = 'Hello, world!'
    new_greeting = 'J' + greeting[1:]
    print(f'Original: {greeting!r}')
    print(f'Modified: {new_greeting!r}')
    print()

    # String methods
    word = 'banana'
    print(f'{word!r}.upper() = {word.upper()!r}')
    print(f'{word!r}.count(\"a\") = {word.count("a")}')
    print(f'{word!r}.replace(\"a\", \"o\") = {word.replace("a", "o")!r}')
    print()

    # String comparison
    print('String comparison:')
    compare_word('apple')
    compare_word('cherry')
    compare_word('banana')
    compare_word('Pineapple')
    print()

    # Regular expressions
    print('Regular expressions:')
    text = "I am Dracula; and I bid you welcome, Mr. Harker, to my house."
    pattern = 'Dracula'
    result = re.search(pattern, text)
    print(f're.search({pattern!r}, text)')
    print(f'  group(): {result.group()!r}')
    print(f'  span(): {result.span()}')
    print()

    # Alternative patterns
    print('Alternative pattern (|):')
    result = re.search('Mina|Murray', 'Hello Mina and Murray')
    print(f'  match: {result.group()!r}')
    print()

    # Optional character
    pattern = 'colou?r'
    print(f'Pattern {pattern!r} matches "colour":',
          bool(re.search(pattern, 'colour')))
    print(f'Pattern {pattern!r} matches "color":',
          bool(re.search(pattern, 'color')))
    print()

    # String substitution
    line = '  The colour of the sky.\n'
    result = re.sub('colou?r', 'color', line)
    print(f're.sub result: {result!r}')
    print()

    print('=== Demo complete ===')
