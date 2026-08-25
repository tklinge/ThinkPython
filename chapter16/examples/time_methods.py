"""Time class library: the chapter's `Time` class with all of its methods.

Chapter 16 worked example: the `Time` class from the reading, re-homed as
a self-contained library. It shows method definitions with `self`, both
calling syntaxes (`Time.print_time(start)` and `start.print_time()`),
a static method (`int_to_time`) invoked on the class, `__init__` with
field validation, `__str__`, the `is_after` comparison method, and
invariant checking with `is_valid` plus `assert`-based debugging
(Chapters 6 and 7 for conditionals and `isinstance`).

Run from anywhere:

    python3 examples/time_methods.py
"""


class Time:
    """Represents the time of day.

    Attributes:
        hour: int — hours (nonnegative)
        minute: int — minutes (0-59)
        second: int — seconds (0-59)
    """

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        """Initialize a Time object and validate that hour and minute are integers.

        >>> t = Time(9, 40, 0)
        >>> t.hour, t.minute, t.second
        (9, 40, 0)
        >>> t = Time()
        >>> t.hour, t.minute, t.second
        (0, 0, 0)
        """
        self.hour = hour
        self.minute = minute
        self.second = second
        assert isinstance(hour, int), 'hour must be an int'
        assert isinstance(minute, int), 'minute must be an int'

    def __str__(self) -> str:
        """Return a string representation in HH:MM:SS format.

        >>> str(Time(9, 40, 0))
        '09:40:00'
        >>> str(Time(11, 5, 3))
        '11:05:03'
        """
        return f'{self.hour:02d}:{self.minute:02d}:{self.second:02d}'

    def print_time(self) -> None:
        """Print the time in HH:MM:SS format."""
        print(str(self))

    def time_to_int(self) -> int:
        """Convert to total seconds since midnight.

        >>> Time(1, 1, 1).time_to_int()
        3661
        >>> Time(9, 40, 0).time_to_int()
        34800
        """
        minutes = self.hour * 60 + self.minute
        seconds = minutes * 60 + self.second
        return seconds

    def is_after(self, other: Time) -> bool:
        """Return True if this time is after other.

        The `assert` checks catch invalid state early — if one of the
        operands violates the invariants, the method raises
        `AssertionError` instead of silently comparing bad data.

        >>> Time(11, 12, 0).is_after(Time(9, 40, 0))
        True
        >>> Time(9, 40, 0).is_after(Time(11, 12, 0))
        False
        >>> Time(9, 40, 0).is_after(Time(9, 40, 0))
        False
        """
        assert self.is_valid(), 'self is not a valid Time'
        assert other.is_valid(), 'other is not a valid Time'
        return self.time_to_int() > other.time_to_int()

    def is_valid(self) -> bool:
        """Check the invariants: hour >= 0, 0 <= minute < 60, 0 <= second < 60,
        and hour and minute are integers.

        >>> Time(9, 40, 0).is_valid()
        True
        >>> Time(0, 60, 0).is_valid()
        False
        >>> Time(0, 0, 60).is_valid()
        False
        """
        if self.hour < 0 or self.minute < 0 or self.second < 0:
            return False
        if self.minute >= 60 or self.second >= 60:
            return False
        if not isinstance(self.hour, int):
            return False
        if not isinstance(self.minute, int):
            return False
        return True

    @staticmethod
    def int_to_time(seconds: int) -> Time:
        """Convert total seconds to a new Time object (a static method).

        >>> t = Time.int_to_time(3661)
        >>> str(t)
        '01:01:01'
        >>> str(Time.int_to_time(34800))
        '09:40:00'
        """
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return Time(hour, minute, second)


if __name__ == '__main__':
    print('=== Time methods demo ===\n')

    start = Time(9, 40, 0)

    print('--- Both calling syntaxes for one method ---')
    print('Function syntax: Time.print_time(start)')
    Time.print_time(start)
    print('Method syntax: start.print_time()')
    start.print_time()

    print('\n--- Instance method: time_to_int ---')
    print(f'start.time_to_int() = {start.time_to_int()}')

    print('\n--- Static method: Time.int_to_time ---')
    lunch = Time.int_to_time(36000)
    print(f'Time.int_to_time(36000) = {lunch}')

    print('\n--- Comparing Time objects: is_after ---')
    print(f'lunch.is_after(start) = {lunch.is_after(start)}')
    print(f'start.is_after(lunch) = {start.is_after(lunch)}')

    print('\n--- __str__ (invoked by print and str) ---')
    print(f'print(start):        {start}')
    print(f"str(start):          {str(start)}")
    print(f"start.__str__():     {start.__str__()}")

    print('\n--- __init__ with optional fields ---')
    for label, args in [('Time(9)', (9,)), ('Time(9, 45)', (9, 45)),
                        ('Time(9, 45, 12)', (9, 45, 12))]:
        print(f'{label} => {Time(*args)}')

    print('\n--- Invariants: is_valid and assert ---')
    bad_time = Time(minute=132)
    print(f'bad_time = Time(minute=132) -> is_valid() = {bad_time.is_valid()}')
    try:
        lunch.is_after(bad_time)
    except AssertionError as err:
        print(f'assert caught the invalid time: {err}')

    print('\n=== Demo complete ===')
