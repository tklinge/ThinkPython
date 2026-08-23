"""Small time-arithmetic library built on the chapter's Time class.

Chapter 15 worked example: a programmer-defined type (`Time`) with
`make_time`-style construction, pure functions that return new objects
(`add_time`), base-60 conversion to/from integers (Chapters 7 and 12
combined), f-string formatting for `print_time`, a `check_time` field
validator that returns error strings, and `describe_object` as a
debugging helper.

Run from anywhere:

    python3 examples/time_library.py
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
    """Print a Time object in HH:MM:SS format.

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

    Design-first: convert to seconds, add, convert back.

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

    >>> t = make_time(11, 59, 1)
    >>> describe_object(t)
    'Time | hour=11, minute=59, second=1'
    """
    attrs = vars(obj)
    attrs_str = ', '.join(f'{k}={v}' for k, v in attrs.items())
    return f"{type(obj).__name__} | {attrs_str}"


if __name__ == '__main__':
    print('=== Time library demo ===\n')

    start = make_time(9, 40, 0)
    print(f'start: {describe_object(start)}')
    print_time(start)

    print('\n--- Add 1 hour 32 minutes (pure add_time) ---')
    end = add_time(start, 1, 32, 0)
    print(f'end:   {describe_object(end)}')
    print('start unchanged:')
    print_time(start)

    print('\n--- Base-60 round trip ---')
    lunch = make_time(12, 0, 0)
    total = time_to_int(lunch)
    print(f'time_to_int(lunch) = {total}')
    print(f'int_to_time({total}):', end=' ')
    print_time(int_to_time(total))

    print('\n--- Field validation (check_time returns error strings) ---')
    for candidate in [(9, 40, 0), (24, 0, 0), (9, 60, 0), (0, 0, 90)]:
        error = check_time(*candidate)
        status = 'ok' if error == '' else f'error: {error}'
        print(f'{candidate} -> {status}')
