"""
Exercise: Here's a definition for a Date class that represents a date
— that is, a year, month, and day of the month.

1. Write a function called make_date that takes year, month, and day
   as parameters, makes a Date object, assigns the parameters to
   attributes, and returns the new object. Create an object that
   represents June 22, 1933.

2. Write a function called print_date that takes a Date object, uses
   an f-string to format the attributes, and prints the result. If you
   test it with the Date you created, the result should be
   1933-06-22.

3. Write a function called is_after that takes two Date objects as
   parameters and returns True if the first comes after the second.
   Create a second object that represents September 17, 1933, and
   check whether it comes after the first object.

Hint: You might find it useful to write a function called date_to_tuple
that takes a Date object and returns a tuple that contains its
attributes in year, month, day order.
"""


class Date:
    """Represents a year, month, and day."""


def make_date(year: int, month: int, day: int) -> Date:
    """Create a Date object and return it.

    >>> d = make_date(1933, 6, 22)
    >>> d.year, d.month, d.day
    (1933, 6, 22)
    """
    # YOUR CODE HERE
    return None


def print_date(date: Date) -> None:
    """Print a Date object in YYYY-MM-DD format.

    >>> print_date(make_date(1933, 6, 22))
    1933-06-22
    """
    # YOUR CODE HERE
    pass


def is_after(date1: Date, date2: Date) -> bool:
    """Return True if date1 comes after date2.

    >>> is_after(make_date(1933, 9, 17), make_date(1933, 6, 22))
    True
    """
    # YOUR CODE HERE
    return None


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
