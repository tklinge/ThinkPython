"""
Exercise: Write a function called subtract_time that takes two Time
objects and returns the interval between them in seconds — assuming
that they are two times during the same day.

Hint: You can use time_to_int (below) to convert each Time to seconds,
then subtract.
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


def subtract_time(t1: Time, t2: Time) -> int:
    """Compute the difference between two times in seconds.

    >>> subtract_time(make_time(3, 2, 1), make_time(3, 2, 0))
    1
    >>> subtract_time(make_time(3, 2, 1), make_time(3, 0, 0))
    121
    >>> subtract_time(make_time(11, 12, 0), make_time(9, 40, 0))
    5520
    """
    # YOUR CODE HERE
    return None


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
