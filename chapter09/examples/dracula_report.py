"""Reading report for the *Dracula* text.

Chapter 9 worked example: reading a text file line by line, combined
with Chapter 8 loops, counters, and search patterns. Uses Chapter 9
string methods (`strip`, `count`, `lower`), string comparison and
`len`, and slicing for display.

Uses the chapter-local pg345_cleaned.txt — the file you built by hand in
the reading's Writing files section. It is generated from pg345.txt
rather than committed, so this program rebuilds it first (same cleaning
step as the reading) and runs from a fresh copy of the repository.
Run it from the chapter09 folder so the bare filenames resolve:

    python3 examples/dracula_report.py
"""


def is_special_line(line: str) -> bool:
    """Return True for the Project Gutenberg marker lines that bracket the book."""
    return line.strip().startswith('*** ')


def clean_file(input_file: str, output_file: str) -> None:
    """Write output_file containing only the book text of input_file.

    This is the reading's cleaning step as a function: read until the
    first `*** ` marker, copy the lines after it, and stop at the next
    marker. The `encoding` argument tells Python the file is UTF-8 text,
    so the book's accented characters read the same way on every computer.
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


def count_lines_with(filename: str, fragment: str) -> int:
    """Return the number of lines that contain fragment.

    The comparison is case-insensitive.
    """
    count = 0
    for line in open(filename):
        if fragment.lower() in line.lower():
            count += 1
    return count


def count_mentions(filename: str, name: str) -> int:
    """Return the total number of occurrences of name.

    Unlike count_lines_with, a name that appears twice on one line
    is counted twice.
    """
    total = 0
    for line in open(filename):
        total += line.count(name)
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


if __name__ == '__main__':
    filename = 'pg345_cleaned.txt'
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
        if len(longest) > 60:
            print('  ' + longest[:60] + '...')
        else:
            print('  ' + longest)
        print('First line mentioning Jonathan: ' + repr(first))
        print('Lines containing "Jonathan": ' + str(jonathan_lines))
        print('Total "Jonathan" mentions: ' + str(jonathan_mentions))
