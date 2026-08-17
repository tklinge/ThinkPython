"""
Exercise: Write a function called is_after that takes two Time objects
and returns True if the first time is later in the day than the second,
and False otherwise.

Hint: You can use time_to_int (below) to convert each Time to a
comparable integer.
"""


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

class Time:
    """Represents a time of day."""


def make_time(hour: int, minute: int, second: int) -> Time:
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time


def time_to_int(time: Time) -> int:
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds


def is_after(t1: Time, t2: Time) -> bool:
    """Checks whether `t1` is after `t2`.

    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 0))
    True
    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 1))
    False
    >>> is_after(make_time(11, 12, 0), make_time(9, 40, 0))
    True
    """
    # YOUR CODE HERE
    return None


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
