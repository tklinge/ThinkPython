"""
Exercise: The time module provides a function, also called time, that
returns the number of seconds since the "Unix epoch" (January 1, 1970,
00:00:00 UTC).

Use integer division and the modulus operator to compute the number of
days since January 1, 1970 and the current time of day in hours,
minutes, and seconds.

Hint: 60 seconds in a minute, 60 minutes in an hour, 24 hours in a day.
Note that time() returns a float, so convert it with int() first.
"""
from time import time


def main() -> None:
    """Compute and print the number of days since January 1, 1970 and
    the current time of day in hours, minutes, and seconds.

    The output depends on when you run it, so this file has no doctest.
    """
    now = int(time())
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    main()
