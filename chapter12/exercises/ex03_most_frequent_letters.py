"""
Exercise: Write a function called most_frequent_letters that takes a
string and prints the letters in decreasing order of frequency.

To get the items in decreasing order, you can use reversed along with
sorted, or you can pass reverse=True as a keyword parameter to sorted.
Note that both are stable sorts: letters with the same frequency keep
the order in which they first appear in the string (as in the doctest
below).

Once your function is working, you can use it to print the most common
letters in Dracula:

    string = open('pg345.txt').read()
    most_frequent_letters(string)
"""


def most_frequent_letters(string: str) -> None:
    """Print the letters of string in decreasing order of frequency.

    >>> most_frequent_letters('brontosaurus')
    r 2
    o 2
    s 2
    u 2
    b 1
    n 1
    t 1
    a 1
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
