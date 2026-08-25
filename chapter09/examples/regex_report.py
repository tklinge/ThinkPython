"""Finding patterns in text with the `re` module.

Chapter 9 worked example: regular expressions with `re.search` and
`re.sub`, combined with Chapter 8 loops over the lines of a text and
Chapter 7 return values.

Uses a small built-in sample text, so it runs from any folder:

    python3 examples/regex_report.py
"""
import re

SAMPLE_TEXT = (
    'Jonathan Harker checked the front of the inn in Bistritz.\n'
    'Count Dracula appeared at the window just before dusk.\n'
    'The office can be reached at 555-0134 during business hours.\n'
    'For emergencies, call 555-0199 or email desk@example.com.\n'
    'The meeting is at the centre of the campus at nine o\'clock.\n'
    'Please check the colour chart before printing the poster.\n'
)


def find_first(pattern: str, text: str) -> re.Match | None:
    """Return the first line of text that matches pattern.

    Scans the lines until `re.search` succeeds, the Chapter 8
    search pattern applied to regular expressions. Returns None if
    no line matches.
    """
    for line in text.splitlines():
        result = re.search(pattern, line)
        if result is not None:
            return result
    return None


def count_matches(pattern: str, text: str) -> int:
    """Return the number of lines of text that match pattern."""
    count = 0
    for line in text.splitlines():
        result = re.search(pattern, line)
        if result is not None:
            count += 1
    return count


def count_lines_starting_with(pattern: str, text: str) -> int:
    """Return the number of lines that begin with pattern.

    Uses `re.search` with a `^` anchor, so only lines that begin
    with pattern are counted.
    """
    count = 0
    for line in text.splitlines():
        if re.search('^' + pattern, line) is not None:
            count += 1
    return count


def americanize(text: str) -> str:
    """Return text with British spellings replaced by American ones.

    Uses `re.sub`, the string-substitution pattern from the reading:
    'cent(er|re)' and 'colou?r' match both spellings.
    """
    text = re.sub('cent(er|re)', 'center', text)
    text = re.sub('colou?r', 'color', text)
    return text


def mask_phone_numbers(text: str) -> str:
    """Return text with US-style (3-4 digit) phone numbers masked."""
    return re.sub(r'\d\d\d-\d\d\d\d', 'XXX-XXXX', text)


if __name__ == '__main__':
    print('=== Sample text ===')
    print(SAMPLE_TEXT)

    result = find_first('Dracula|Harker', SAMPLE_TEXT)
    print('First line matching "Dracula|Harker":')
    print('  match: ' + repr(result.group()) + ', span: ' + str(result.span()))

    phones = count_matches(r'\d\d\d-\d\d\d\d', SAMPLE_TEXT)
    print('Lines with a phone number: ' + str(phones))

    starts = count_lines_starting_with('The', SAMPLE_TEXT)
    print('Lines starting with "The": ' + str(starts))

    print('Masked phone numbers:')
    print(mask_phone_numbers(SAMPLE_TEXT))
    print('Americanized spellings:')
    print(americanize(SAMPLE_TEXT))
