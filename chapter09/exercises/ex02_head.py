"""
Exercise: See if you can write a function that does the same thing as
the shell command head.

It should take as arguments the name of a file to read, the number of
lines to read, and the name of the file to write the lines into. If
the third parameter is None, it should display the lines rather than
write them to a file.

Consider asking your coding assistant for help (but tell it not to
use a `with` statement or a `try` statement).

You can use the following examples to test your function. Run them
from the chapter09 folder, after creating pg345_cleaned.txt in the
reading's Writing files section:

    head('pg345_cleaned.txt', 10)
    head('pg345_cleaned.txt', 100, 'pg345_cleaned_100_lines.txt')
"""


def head(filename: str, n: int, out: str | None = None) -> None:
    """Display (or write to out) the first n lines of filename.

    No doctests: the output depends on the contents of
    pg345_cleaned.txt. Test with the examples in the module docstring.
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    # Requires pg345_cleaned.txt (see the reading's Writing files section).
    head('pg345_cleaned.txt', 10)
