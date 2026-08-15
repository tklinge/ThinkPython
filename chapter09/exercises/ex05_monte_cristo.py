"""
Exercise: The Count of Monte Cristo — counting repetition.

*The Count of Monte Cristo* is a novel by Alexandre Dumas. In the
introduction of an English translation, the writer Umberto Eco
confesses that he found the book to be "one of the most badly written
novels of all time", "shameless in its repetition of the same
adjective".

To see whether his objection is valid, count the number of lines that
contain the word pale in any form -- including pale, pales, paled, and
paleness -- as well as the related word pallor. Use a single regular
expression that matches any of these words.

As an additional challenge, make sure that it doesn't match any other
words, like impale -- you might want to ask your coding assistant for
help.

First run the reading's clean_file code to create
pg1184_cleaned.txt, then run the doctest below from the chapter09
folder. The reading reports that, with a case-sensitive pattern, these
words appear on 223 lines of the book. (If you make the pattern
case-insensitive with re.IGNORECASE, you find 3 more lines where
'Pale' starts a sentence -- 226.)
"""

import re


def count_pale_lines(filename: str) -> int:
    """Return the number of lines in filename that contain pale, pales,
    paled, paleness, or pallor (as whole words).

    >>> count_pale_lines('pg1184_cleaned.txt')
    223
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
