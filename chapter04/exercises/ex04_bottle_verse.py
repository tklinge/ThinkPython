"""
Exercise: Write a function called bottle_verse that takes a number
as a parameter and displays the verse of "99 Bottles of Beer" that
starts with the given number of bottles.

Hint: Consider starting with a function that can print the first,
second, or last line of the verse, then use it to write bottle_verse.

Note: the first doctest (3 bottles) is reachable with this chapter's
tools. The second one needs `if`, which is Chapter 6 — get the first
doctest green now, and come back for the second one after you've read it.
"""


def bottle_verse(n: int) -> None:
    """Print the verse starting with n bottles of beer.

    >>> bottle_verse(3)
    3 bottles of beer on the wall
    3 bottles of beer
    Take one down, pass it around
    2 bottles of beer on the wall

    >>> bottle_verse(1)
    1 bottle of beer on the wall
    1 bottle of beer
    Take one down, pass it around
    No more bottles of beer on the wall
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
