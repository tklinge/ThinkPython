"""Depot clocks: time arithmetic on the night shift's departure board.

Chapter 15 worked example. At the depot, time-of-day is a value that has
to be *computed* -- a route leaves at 05:12, the run takes an hour and a
half, when does the bus get back? -- and Python has no type for it. So the
chapter builds one: `Time`, a programmer-defined type with `hour`, `minute`
and `second` attributes, and then plain functions over it.

The chapter's moves, in the order they appear:

- ``Time`` / ``make_time`` -- a type you define, and a constructor that
  returns an object of it.
- ``print_time`` -- f-strings doing the two-digit padding.
- ``time_to_int`` / ``int_to_time`` -- base 60 in both directions, the
  Chapter 7 accumulator and the Chapter 12 ``divmod`` tuple in one pair.
- ``add_time`` -- **design first**: convert, add in seconds, convert back.
  Pure: it returns a new Time and leaves its argument alone.
- ``check_time`` -- a validator that returns an error *string*, so the
  caller decides what to do about it.
- ``describe_object`` -- the debugging helper, printing type and attributes.

Run from anywhere:

    python3 examples/depot_clocks.py
"""


class Time:
    """Represents a time of day.

    Attributes:
        hour: int — hours (0-23)
        minute: int — minutes (0-59)
        second: int — seconds (0-59)
    """


def check_time(hour: int, minute: int, second: int) -> str:
    """Return an error string if any field is out of range, else ''.

    A printed departure board is full of times that are almost right, and
    'almost right' is what this catches.

    >>> check_time(9, 40, 0)
    ''
    >>> check_time(24, 0, 0)
    'hour must be 0-23'
    >>> check_time(9, 60, 0)
    'minute must be 0-59'
    """
    if not 0 <= hour <= 23:
        return 'hour must be 0-23'
    if not 0 <= minute <= 59:
        return 'minute must be 0-59'
    if not 0 <= second <= 59:
        return 'second must be 0-59'
    return ''


def make_time(hour: int, minute: int, second: int) -> Time:
    """Create and return a Time object with the given values.

    >>> t = make_time(11, 59, 1)
    >>> t.hour, t.minute, t.second
    (11, 59, 1)
    """
    time = Time()
    time.hour = hour
    time.minute = minute
    time.second = second
    return time


def print_time(time: Time) -> None:
    """Print a Time object in HH:MM:SS format, as the board shows it.

    >>> print_time(make_time(9, 30, 0))
    09:30:00
    """
    print(f'{time.hour:02d}:{time.minute:02d}:{time.second:02d}')


def time_to_int(time: Time) -> int:
    """Convert a Time object to total seconds since midnight.

    >>> time_to_int(make_time(1, 1, 1))
    3661
    """
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds


def int_to_time(seconds: int) -> Time:
    """Convert total seconds to a Time object (fewer than 24 hours).

    >>> t = int_to_time(3661)
    >>> t.hour, t.minute, t.second
    (1, 1, 1)
    """
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)


def add_time(time: Time, hours: int, minutes: int, seconds: int) -> Time:
    """Return a new Time that is hours/minutes/seconds later (pure).

    Design-first: convert to seconds, add, convert back. The alternative
    -- adding each field and carrying -- is longer and easier to get wrong.

    >>> start = make_time(9, 40, 0)
    >>> end = add_time(start, 1, 32, 0)
    >>> end.hour, end.minute, end.second
    (11, 12, 0)
    >>> start.hour, start.minute, start.second
    (9, 40, 0)
    """
    duration = make_time(hours, minutes, seconds)
    total = time_to_int(time) + time_to_int(duration)
    return int_to_time(total)


def describe_object(obj: object) -> str:
    """Describe an object's type, attributes, and values for debugging.

    When two of these look the same in a traceback, ``is`` is the
    question to ask -- see ``shared_probe.py``.

    >>> t = make_time(11, 59, 1)
    >>> describe_object(t)
    'Time | hour=11, minute=59, second=1'
    """
    attrs = vars(obj)
    attrs_str = ', '.join(f'{k}={v}' for k, v in attrs.items())
    return f"{type(obj).__name__} | {attrs_str}"


if __name__ == '__main__':
    print('=== Depot clocks ===\n')

    departure = make_time(5, 12, 0)
    print(f'Route 9 departs: {describe_object(departure)}')
    print_time(departure)

    print('\n--- The run takes 1 hour 32 minutes (pure add_time) ---')
    back_in = add_time(departure, 1, 32, 0)
    print(f'Route 9 is back: {describe_object(back_in)}')
    print('The departure time is untouched:')
    print_time(departure)

    print('\n--- Base-60 round trip ---')
    midnight = make_time(12, 0, 0)
    total = time_to_int(midnight)
    print(f'time_to_int(12:00:00) = {total} seconds since midnight')
    print(f'int_to_time({total}):', end=' ')
    print_time(int_to_time(total))

    print('\n--- Proofreading the printed board (check_time) ---')
    for candidate in [(5, 12, 0), (24, 0, 0), (5, 60, 0), (5, 12, 60)]:
        error = check_time(*candidate)
        status = 'ok' if error == '' else f'error: {error}'
        print(f'{candidate} -> {status}')
