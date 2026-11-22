"""House style: the style desk's regular expressions.

Chapter 9 worked example. It is 2 a.m. at the *City Ledger* and you are
the style desk: the wire copy arrives in British spellings, and the
classified ads arrive in whatever spelling their authors felt like. Your
job is to answer the morning editor's questions with `re.search` and to
clean the copy with `re.sub` -- the chapter's two tools, plus the loop
over lines from [Chapter 8](../chapter08/reading-08-iteration-and-search.md):

- ``find_first`` -- ``re.search`` over the lines until one matches, and the
  ``Match`` object's ``group``, ``span`` and ``string``.
- ``count_matches`` -- a counter over lines that match.
- ``count_lines_starting_with`` -- the ``'^'`` anchor.
- ``count_lines_ending_with`` -- the ``'$'`` anchor.
- ``americanize`` -- ``re.sub`` with ``cent(er|re)`` and ``colou?r``, the
  reading's own house-style patterns.
- ``single_space`` -- ``re.sub`` on a plain literal, the desk's double-space fix.

Every pattern here uses only what the reading teaches: literal text, ``|``
for "either side", ``^`` and ``$`` anchors, parentheses to group an
alternation, and ``?`` to make the previous character optional.

Built-in sample copy, so it runs from any folder:

    python3 examples/house_style.py
"""
import re

COPY = (
    'WANTED: a colour television set, small, for the front room.\n'
    'LOST: brown leather case left on the 9:15 to Bistritz.\n'
    'For sale: writing desk,  centre drawer missing,  reasonable offer\n'
    'THE LEDGER, 12 MARKET STREET -- telephone 555-0134, ask for the desk.\n'
    'WANTED: one coloured curtain, blue, to match the centre of the room.\n'
    'Notice to subscribers: the colour supplement ships on Friday.\n'
    'Volunteers for the dawn watch -- apply within\n'
    'Volunteers for the night watch -- apply within\n'
)


def find_first(pattern: str, text: str) -> re.Match | None:
    """Return the first line of text that matches pattern.

    Scans the lines until `re.search` succeeds, the Chapter 8
    search pattern applied to regular expressions. Returns None if
    no line matches -- which is why the caller has to check.

    >>> match = find_first('WANTED|LOST', COPY)
    >>> match.group()
    'WANTED'
    >>> match.span()
    (0, 6)
    >>> print(find_first('pigeons', COPY))
    None
    """
    for line in text.splitlines():
        result = re.search(pattern, line)
        if result is not None:
            return result
    return None


def count_matches(pattern: str, text: str) -> int:
    """Return the number of lines of text that match pattern.

    >>> count_matches('colour|color', COPY)
    3
    >>> count_matches('midnight', COPY)
    0
    """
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

    >>> count_lines_starting_with('WANTED', COPY)
    2
    >>> count_lines_starting_with('colour', COPY)
    0
    """
    count = 0
    for line in text.splitlines():
        if re.search('^' + pattern, line) is not None:
            count += 1
    return count


def count_lines_ending_with(pattern: str, text: str) -> int:
    """Return the number of lines that end with pattern.

    The `'$'` anchor matches the end of the string, so this finds the ads
    that close with the desk's own wording -- here, the two watch notices.

    >>> count_lines_ending_with('apply within', COPY)
    2
    >>> count_lines_ending_with('reasonable offer', COPY)
    1
    """
    count = 0
    for line in text.splitlines():
        if re.search(pattern + '$', line) is not None:
            count += 1
    return count


def americanize(text: str) -> str:
    """Return text with British spellings replaced by American ones.

    Uses `re.sub`, the string-substitution pattern from the reading:
    'cent(er|re)' matches both spellings, and in 'colou?r' the '?' makes
    the 'u' optional so it matches 'colour' and 'color' alike.

    >>> americanize('the centre of the room, in colour')
    'the center of the room, in color'
    """
    text = re.sub('cent(er|re)', 'center', text)
    text = re.sub('colou?r', 'color', text)
    return text


def single_space(text: str) -> str:
    """Return text with every pair of spaces reduced to one.

    The wire copy arrives double-spaced; the desk charges by the column,
    and `re.sub` does not need a regular expression to fix this one.

    >>> single_space('two  spaces  in')
    'two spaces in'
    """
    return re.sub('  ', ' ', text)


if __name__ == '__main__':
    print('=== Copy as it arrived ===')
    print(COPY)

    match = find_first('WANTED|LOST', COPY)
    if match is None:
        print('No want-ads or lost-property notices in tonight copy.')
    else:
        print('First want-ad or notice:')
        print('  matched: ' + repr(match.group()) + '  at span: ' + str(match.span()))
        print('  in the line: ' + match.string)

    print('Ads mentioning colour: ' + str(count_matches('colour|color', COPY)))
    print('Ads that begin with "WANTED": '
          + str(count_lines_starting_with('WANTED', COPY)))
    print('Ads that close with "apply within": '
          + str(count_lines_ending_with('apply within', COPY)))

    print('=== After the style desk ===')
    print(single_space(americanize(COPY)))
