"""
Exercise: In the reading, `add_time` was rewritten as a method of the
`Time` class, and `__add__` made the `+` operator work on `Time` objects.
Now write them yourself from scratch.

1. Write an `add_time` method that takes `hours`, `minutes`, and `seconds`
   as parameters and returns a new `Time` representing the sum of `self`
   and that duration.

2. Write an `__add__` method so the `+` operator works on `Time` objects,
   returning the sum of the two times.

You can use these examples to test your solution:

>>> start = Time(9, 40, 0)
>>> end = start.add_time(1, 32, 0)
>>> print(end)
11:12:00
>>> print(start)
09:40:00
>>> duration = Time(1, 32, 0)
>>> print(start + duration)
11:12:00
"""

# ---- Working helpers from the chapter's reading (not part of the exercise) ----


class Time:
    """Represents the time of day."""

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        self.hour = hour
        self.minute = minute
        self.second = second

    def __str__(self) -> str:
        return f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'

    def time_to_int(self) -> int:
        minutes = self.hour * 60 + self.minute
        seconds = minutes * 60 + self.second
        return seconds

    @staticmethod
    def int_to_time(seconds: int) -> Time:
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return Time(hour, minute, second)

    # ---- Exercise: complete these two methods ----

    def add_time(self, hours: int, minutes: int, seconds: int) -> Time:
        """Return a new Time that is the sum of self and the given duration."""
        # YOUR CODE HERE
        pass

    def __add__(self, other: Time) -> Time:
        """Add two Time objects and return the sum as a new Time."""
        # YOUR CODE HERE
        pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
