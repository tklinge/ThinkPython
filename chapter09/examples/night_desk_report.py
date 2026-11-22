"""Night-desk report: triage the manuscript that landed on your desk.

Chapter 9 worked example. You are the night copy editor at the *City
Ledger*. At eleven o'clock a thick manuscript gets dropped on your desk
with the publisher's boilerplate still stapled to the front, and the
morning edition needs three facts about it before anyone sits down to
read it: how long it is, how long its longest line runs, and how often
it mentions the reporter Jonathan Harker.

Every answer comes from reading the file one line at a time -- this
chapter's file-reading tools, plus the counter and search patterns from
[Chapter 8](../chapter08/reading-08-iteration-and-search.md):

- ``clean_file`` -- **writing files**: copy the book text into a file you
  can work on, dropping the publisher's marker lines (the reading's step).
- ``count_lines`` / ``count_lines_with`` -- loop over a file with a counter.
- ``count_mentions`` -- ``str.count`` totals every occurrence, not just lines.
- ``first_line_with`` -- the search pattern: return as soon as you find it.
- ``longest_line`` -- the running-maximum accumulator.
- ``truncate`` -- string slices, to fit a line into the column measure.

The report runs on the chapter-local ``pg345_cleaned.txt`` -- the file you
built by hand in the reading's Writing files section. It is generated from
``pg345.txt`` rather than committed, so this program rebuilds it first (the
same cleaning step as the reading) and runs from a fresh copy of the
repository. Run it from the chapter09 folder so the bare filenames resolve:

    python3 examples/night_desk_report.py
"""


def is_special_line(line: str) -> bool:
    """Return True for the Project Gutenberg marker lines that bracket the book.

    >>> is_special_line('*** START OF THE PROJECT GUTENBERG EBOOK 345 ***')
    True
    >>> is_special_line('Dracula')
    False
    """
    return line.strip().startswith('*** ')


def clean_file(input_file: str, output_file: str) -> None:
    """Write output_file containing only the book text of input_file.

    This is the reading's cleaning step as a function: read until the
    first `*** ` marker, copy the lines after it, and stop at the next
    marker. The `encoding` argument tells Python the file is UTF-8 text,
    so the book's accented characters read the same way on every computer.

    Not a pure function -- it reads one file and writes another -- so it
    has no doctests. The reading walks through it line by line.
    """
    reader = open(input_file, encoding='utf-8')
    writer = open(output_file, 'w', encoding='utf-8')

    for line in reader:
        if is_special_line(line):
            break

    for line in reader:
        if is_special_line(line):
            break
        writer.write(line)

    reader.close()
    writer.close()


def count_lines(filename: str) -> int:
    """Return the total number of lines in the file."""
    total = 0
    for line in open(filename):
        total += 1
    return total


def has_fragment(line: str, fragment: str) -> bool:
    """Return True if fragment appears anywhere in line.

    The comparison ignores case, so 'Jonathan' matches 'jonathan'.

    >>> has_fragment('Jonathan Harker opened the journal.', 'harker')
    True
    >>> has_fragment('Jonathan Harker opened the journal.', 'vampire')
    False
    """
    return fragment.lower() in line.lower()


def count_lines_with(filename: str, fragment: str) -> int:
    """Return the number of lines that contain fragment.

    The comparison is case-insensitive. A line that mentions the name
    twice still counts once -- see count_mentions for the other total.
    """
    count = 0
    for line in open(filename):
        if has_fragment(line, fragment):
            count += 1
    return count


def mentions_in_line(line: str, name: str) -> int:
    """Return how many times name appears in a single line, ignoring case.

    >>> mentions_in_line('Jonathan and Jonathan and Jonathan', 'Jonathan')
    3
    >>> mentions_in_line('jonathan came back. Jonathan followed.', 'Jonathan')
    2
    >>> mentions_in_line('The Count rode north.', 'Jonathan')
    0
    """
    return line.lower().count(name.lower())


def count_mentions(filename: str, name: str) -> int:
    """Return the total number of occurrences of name, ignoring case.

    Unlike count_lines_with, a name that appears twice on one line
    is counted twice -- so this total is never smaller.
    """
    total = 0
    for line in open(filename):
        total += mentions_in_line(line, name)
    return total


def first_line_with(fragment: str, filename: str) -> str:
    """Return the first line that contains fragment.

    This is the Chapter 8 search pattern: scan the file until a
    match is found and stop. Returns the empty string if no line
    matches.
    """
    for line in open(filename):
        if fragment in line:
            return line.strip()
    return ''


def longest_line(filename: str) -> str:
    """Return the longest line in the file (without trailing newline).

    Tracks a running maximum, the Chapter 8 accumulator pattern.
    """
    longest = ''
    for line in open(filename):
        line = line.strip()
        if len(line) > len(longest):
            longest = line
    return longest


def truncate(line: str, width: int) -> str:
    """Return line shortened to width characters, with '...' if it was cut.

    The desk uses this to set a long line in the column measure without
    printing the whole thing: a slice, not a loop.

    >>> truncate('Jonathan Harker checked the front of the inn', 8)
    'Jonathan...'
    >>> truncate('Short line', 40)
    'Short line'
    """
    if len(line) > width:
        return line[:width] + '...'
    return line


if __name__ == '__main__':
    filename = 'pg345_cleaned.txt'
    print('City Ledger, night desk -- incoming manuscript')
    print('Preparing ' + filename + ' from pg345.txt ...')
    clean_file('pg345.txt', filename)

    lines = count_lines(filename)
    if lines == 0:
        print('No lines found in ' + filename + '!')
    else:
        longest = longest_line(filename)
        first = first_line_with('Jonathan', filename)
        jonathan_lines = count_lines_with(filename, 'Jonathan')
        jonathan_mentions = count_mentions(filename, 'Jonathan')
        print('File: ' + filename)
        print('Total lines: ' + str(lines))
        print('Longest line: ' + str(len(longest)) + ' characters')
        print('  ' + truncate(longest, 60))
        print('First line mentioning Jonathan: ' + repr(first))
        print('Lines containing "Jonathan": ' + str(jonathan_lines))
        print('Total "Jonathan" mentions: ' + str(jonathan_mentions))
        print('Longest line mentions Jonathan: '
              + str(has_fragment(longest, 'Jonathan')))
