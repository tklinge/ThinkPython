"""Bakery clock: the `Time` type, this time with its own methods.

Chapter 16 worked example. Chapter 15 passed the clock *in* to a
function; this chapter's move is to attach the behaviour to the object, so
the clock minds its own business: it converts itself to seconds, compares
itself against another clock, prints itself, and refuses to be compared
when it is in a state that makes no sense.

The bakery's front of house runs on that clock -- first bake out at 05:40,
second bake at 11:05, ovens down at 18:00 -- so every method below answers
a question somebody actually asks at the counter.

The chapter's moves, in the order they appear:

- method definitions with ``self``, and **both calling syntaxes**:
  ``Time.print_time(open_at)`` and ``open_at.print_time()``.
- ``__init__`` -- construction with defaults, and an ``assert`` on the way in.
- ``__str__`` -- the string ``print`` asks for.
- ``is_after`` -- comparison as a method, not a helper function.
- ``int_to_time`` as a ``@staticmethod`` -- a factory that needs no instance.
- ``is_valid`` + ``assert`` -- the **invariant**: the promise the object keeps,
  and the check that names the method that broke it.

Run from anywhere:

    python3 examples/bakery_clock.py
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

        The `assert` checks catch invalid state early -- if one of the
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

        A static method is called on the class, not an instance: there is
        no `self`, because it is a *factory* -- it has no object to work on
        yet, and its job is to make one.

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
    print('=== The bakery clock ===\n')

    open_at = Time(5, 40, 0)

    print('--- Both calling syntaxes for one method ---')
    print('Function syntax: Time.print_time(open_at)')
    Time.print_time(open_at)
    print('Method syntax: open_at.print_time()')
    open_at.print_time()

    print('\n--- Instance method: time_to_int ---')
    print(f'open_at.time_to_int() = {open_at.time_to_int()} seconds after midnight')

    print('\n--- Static method: Time.int_to_time (a factory, no instance) ---')
    second_bake = Time.int_to_time(40000)
    print(f'Time.int_to_time(40000) = {second_bake}')

    print('\n--- Comparing clocks: is_after ---')
    print(f'second_bake.is_after(open_at) = {second_bake.is_after(open_at)}')
    print(f'open_at.is_after(second_bake) = {open_at.is_after(second_bake)}')

    print('\n--- __str__ (invoked by print and str) ---')
    print(f'print(open_at):        {open_at}')
    print(f"str(open_at):          {str(open_at)}")
    print(f"open_at.__str__():     {open_at.__str__()}")

    print('\n--- __init__ with optional fields ---')
    for label, args in [('Time(9)', (9,)), ('Time(9, 45)', (9, 45)),
                        ('Time(9, 45, 12)', (9, 45, 12))]:
        print(f'{label} => {Time(*args)}')

    print('\n--- Invariants: is_valid and assert ---')
    ovens_down = Time(minute=132)
    print(f'Time(minute=132) -> is_valid() = {ovens_down.is_valid()}')
    try:
        second_bake.is_after(ovens_down)
    except AssertionError as err:
        print(f'assert caught the invalid clock: {err}')

    print('\nAn invariant is a promise; is_valid is how the object checks it,')
    print('and assert is how you find out which method broke it.')
