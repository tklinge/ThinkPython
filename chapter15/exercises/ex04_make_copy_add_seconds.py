"""
Exercise: 1. Write a function called make_copy that takes a Time object
   and returns a copy of it — a different object with the same attribute
   values — using copy.copy.

2. Write a function called add_seconds that takes a Time object and an
   integer number of seconds and returns a new Time object that is that
   many seconds later. The original must not be modified. You may assume
   the result is fewer than 24 hours.

Hint: add_seconds is a one-liner if you convert to seconds with
time_to_int, add, and convert back with int_to_time.
"""


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

from copy import copy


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


def int_to_time(seconds: int) -> Time:
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)


def make_copy(time: Time) -> Time:
    """Return a copy of a Time object.

    >>> t = make_time(9, 40, 0)
    >>> c = make_copy(t)
    >>> c is t
    False
    >>> c.hour, c.minute, c.second
    (9, 40, 0)
    >>> c.hour = 1
    >>> t.hour
    9
    """
    # YOUR CODE HERE
    return None


def add_seconds(time: Time, seconds: int) -> Time:
    """Return a new Time object that is `seconds` later.

    >>> t = make_time(9, 40, 0)
    >>> e = add_seconds(t, 3661)
    >>> e.hour, e.minute, e.second
    (10, 41, 1)
    >>> t.hour, t.minute, t.second
    (9, 40, 0)
    >>> e = add_seconds(make_time(23, 50, 0), 300)
    >>> e.hour, e.minute, e.second
    (23, 55, 0)
    """
    # YOUR CODE HERE
    return None


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
