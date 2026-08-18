"""Demonstrate key concepts from Chapter 15: Classes and Functions.

Run this script in VS Code to see examples of programmer-defined types,
attributes, pure vs. impure functions, and exercise solutions.
"""

from copy import copy


# --- Chapter classes ---

class Time:
    """Represents a time of day.

    Attributes:
        hour: int — hours (0-23)
        minute: int — minutes (0-59)
        second: int — seconds (0-59)
    """

    # NOTE: __init__ is covered in the next chapter; this is just a convenience constructor.
    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        self.hour = hour
        self.minute = minute
        self.second = second


class Date:
    """Represents a year, month, and day.

    Attributes:
        year: int
        month: int (1-12)
        day: int (1-31)
    """

    # NOTE: __init__ is covered in the next chapter; this is just a convenience constructor.
    def __init__(self, year: int = 0, month: int = 0, day: int = 0) -> None:
        self.year = year
        self.month = month
        self.day = day


# --- Reading functions ---

def print_time(time: Time) -> None:
    """Print a Time object in HH:MM:SS format.

    Usage:
        >>> print_time(make_time(9, 30, 0))
        09:30:00
        >>> print_time(make_time(11, 59, 1))
        11:59:01
    """
    s = f'{time.hour:02d}:{time.minute:02d}:{time.second:02d}'
    print(s)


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


def increment_time(time: Time, hours: int, minutes: int, seconds: int) -> None:
    """Modify a Time object by adding hours, minutes, and seconds.

    Uses divmod to handle carry-over correctly. Modifies the object in place.

    >>> t = make_time(9, 40, 0)
    >>> increment_time(t, 1, 32, 0)
    >>> t.hour, t.minute, t.second
    (11, 12, 0)
    """
    time.hour += hours
    time.minute += minutes
    time.second += seconds

    carry, time.second = divmod(time.second, 60)
    carry, time.minute = divmod(time.minute + carry, 60)
    carry, time.hour = divmod(time.hour + carry, 24)


def add_time(time: Time, hours: int, minutes: int, seconds: int) -> Time:
    """Return a new Time object that is the result of adding duration.

    Pure function — does not modify the original Time object.

    >>> start = make_time(9, 40, 0)
    >>> end = add_time(start, 1, 32, 0)
    >>> end.hour, end.minute, end.second
    (11, 12, 0)
    >>> start.hour, start.minute, start.second
    (9, 40, 0)
    """
    total = copy(time)
    increment_time(total, hours, minutes, seconds)
    return total


def time_to_int(time: Time) -> int:
    """Convert a Time object to total seconds since midnight.

    >>> time_to_int(make_time(1, 1, 1))
    3661
    >>> time_to_int(make_time(0, 0, 0))
    0
    >>> time_to_int(make_time(12, 30, 45))
    45045
    """
    minutes = time.hour * 60 + time.minute
    seconds = minutes * 60 + time.second
    return seconds


def int_to_time(seconds: int) -> Time:
    """Convert total seconds to a Time object.

    >>> t = int_to_time(3661)
    >>> t.hour, t.minute, t.second
    (1, 1, 1)
    >>> t = int_to_time(0)
    >>> t.hour, t.minute, t.second
    (0, 0, 0)
    """
    minute, second = divmod(seconds, 60)
    hour, minute = divmod(minute, 60)
    return make_time(hour, minute, second)


# --- Design-first version of add_time ---

def add_time_design_first(time: Time, hours: int, minutes: int, seconds: int) -> Time:
    """Add time using the design-first base-60 conversion approach.

    This version converts to seconds, adds, and converts back.
    It is shorter, easier to read, and more reliable.

    >>> start = make_time(9, 40, 0)
    >>> end = add_time_design_first(start, 1, 32, 0)
    >>> end.hour, end.minute, end.second
    (11, 12, 0)
    >>> start.hour, start.minute, start.second
    (9, 40, 0)
    """
    duration = make_time(hours, minutes, seconds)
    total_seconds = time_to_int(time) + time_to_int(duration)
    return int_to_time(total_seconds)


# --- Debugging helpers ---

def describe_object(obj: object) -> str:
    """Describe an object's type, attributes, and values.

    Useful for debugging. Returns a formatted string.

    >>> t = make_time(11, 59, 1)
    >>> describe_object(t)
    'Time | hour=11, minute=59, second=1'
    """
    attrs = vars(obj)
    parts: list[str] = []
    for k, v in attrs.items():
        parts.append(f'{k}={v}')
    attrs_str = ', '.join(parts)
    return f"{type(obj).__name__} | {attrs_str}"


# NOTE: Everything in this section (and the Date class functions below) are
# complete solutions to Exercises 1-4 — coach with hints, don't paste these in.

# --- Exercise solutions ---

def subtract_time(t1: Time, t2: Time) -> int:
    """Compute the difference between two times in seconds.

    Returns the number of seconds between t1 and t2 (t1 - t2).

    >>> subtract_time(make_time(3, 2, 1), make_time(3, 2, 0))
    1
    >>> subtract_time(make_time(3, 2, 1), make_time(3, 0, 0))
    121
    >>> subtract_time(make_time(11, 12, 0), make_time(9, 40, 0))
    5520
    """
    return time_to_int(t1) - time_to_int(t2)


def is_after(t1: Time, t2: Time) -> bool:
    """Check whether t1 is after t2.

    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 0))
    True
    >>> is_after(make_time(3, 2, 1), make_time(3, 2, 1))
    False
    >>> is_after(make_time(11, 12, 0), make_time(9, 40, 0))
    True
    """
    return time_to_int(t1) > time_to_int(t2)


def make_copy(time: Time) -> Time:
    """Return a copy of a Time object (a different object, same values).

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
    return copy(time)


def add_seconds(time: Time, seconds: int) -> Time:
    """Return a new Time object that is `seconds` later (does not modify `time`).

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
    return int_to_time(time_to_int(time) + seconds)


# --- Date class functions ---

def make_date(year: int, month: int, day: int) -> Date:
    """Create and return a Date object with the given values.

    >>> d = make_date(1933, 6, 22)
    >>> d.year, d.month, d.day
    (1933, 6, 22)
    """
    date = Date()
    date.year = year
    date.month = month
    date.day = day
    return date


def print_date(date: Date) -> None:
    """Print a Date object in YYYY-MM-DD format.

    >>> print_date(make_date(1933, 6, 22))
    1933-06-22
    >>> print_date(make_date(2026, 1, 5))
    2026-01-05
    """
    print(f'{date.year:04d}-{date.month:02d}-{date.day:02d}')


def date_to_tuple(date: Date) -> tuple[int, int, int]:
    """Convert a Date object to a (year, month, day) tuple for comparison.

    >>> date_to_tuple(make_date(1933, 6, 22))
    (1933, 6, 22)
    >>> date_to_tuple(make_date(2026, 1, 1))
    (2026, 1, 1)
    """
    return (date.year, date.month, date.day)


def date_is_after(date1: Date, date2: Date) -> bool:
    """Check whether date1 comes after date2.

    Uses tuple comparison on (year, month, day).

    >>> date1 = make_date(1933, 6, 22)
    >>> date2 = make_date(1933, 9, 17)
    >>> date_is_after(date1, date2)
    False
    >>> date_is_after(date2, date1)
    True
    >>> date_is_after(date1, date1)
    False
    """
    return date_to_tuple(date1) > date_to_tuple(date2)


if __name__ == '__main__':
    print('=== Chapter 15: Classes and Functions Demo ===')

    # Class definition and instantiation
    print('\n--- Creating a Time object ---')
    lunch = Time()
    lunch.hour = 11
    lunch.minute = 59
    lunch.second = 1
    print(f"type(lunch) = {type(lunch)}")
    print(f"print(lunch) = <__main__.Time object at 0x...>")
    print(f"lunch.hour = {lunch.hour}")

    # Attributes in expressions
    print('\n--- Attributes in expressions ---')
    total_minutes = lunch.hour * 60 + lunch.minute
    print(f"total_minutes = {lunch.hour} * 60 + {lunch.minute} = {total_minutes}")
    print(f"f-string: {lunch.hour}:{lunch.minute}:{lunch.second}")
    print(f"formatted: {lunch.hour}:{lunch.minute:02d}:{lunch.second:02d}")

    # print_time and make_time
    print('\n--- print_time and make_time ---')
    time = make_time(11, 59, 1)
    print('print_time(make_time(11, 59, 1)):')
    print_time(time)

    # Objects are mutable
    print('\n--- Objects are mutable ---')
    start = make_time(9, 20, 0)
    print('Before increment:')
    print_time(start)
    increment_time(start, 1, 32, 0)
    print('After increment_time(start, 1, 32, 0):')
    print_time(start)

    # Copying
    print('\n--- Copying ---')
    start = make_time(9, 20, 0)
    end = copy(start)
    print(f"start is end: {start is end}")
    print(f"start == end: {start == end}  (default checks identity)")
    print('start and end have same values but are different objects')

    # Pure functions
    print('\n--- Pure functions (add_time) ---')
    start = make_time(9, 20, 0)
    end = add_time(start, 1, 32, 0)
    print('end time:')
    print_time(end)
    print('start (unchanged):')
    print_time(start)

    # Prototype and patch: corrected result
    print('\n--- Prototype and patch: corrected result ---')
    start = make_time(9, 40, 0)
    end = add_time(start, 1, 32, 0)
    print('With fixed increment_time (9:40 + 1h 32m):')
    print_time(end)

    # Design-first development
    print('\n--- Design-first: base-60 conversion ---')
    time = make_time(1, 1, 1)
    print(f"time_to_int(make_time(1, 1, 1)) = {time_to_int(time)}")
    back = int_to_time(3661)
    print(f"int_to_time(3661):")
    print_time(back)

    print('add_time_design_first(make_time(9, 40, 0), 1, 32, 0):')
    start = make_time(9, 40, 0)
    end = add_time_design_first(start, 1, 32, 0)
    print_time(end)

    # Debugging
    print('\n--- Debugging ---')
    start = make_time(9, 40, 0)
    print(f"isinstance(start, Time) = {isinstance(start, Time)}")
    print(f"hasattr(start, 'hour') = {hasattr(start, 'hour')}")
    print(f"hasattr(start, 'year') = {hasattr(start, 'year')}")
    print(f"vars(start) = {vars(start)}")
    print(f"describe_object(start) = {describe_object(start)}")

    # Exercise: subtract_time
    print('\n--- Exercise: subtract_time ---')
    t1 = make_time(11, 12, 0)
    t2 = make_time(9, 40, 0)
    diff = subtract_time(t1, t2)
    print(f"subtract_time(11:12:00, 9:40:00) = {diff} seconds")

    # Exercise: is_after
    print('\n--- Exercise: is_after ---')
    print(f"is_after(make_time(3, 2, 1), make_time(3, 2, 0)) = {is_after(make_time(3, 2, 1), make_time(3, 2, 0))}")
    print(f"is_after(make_time(3, 2, 1), make_time(3, 2, 1)) = {is_after(make_time(3, 2, 1), make_time(3, 2, 1))}")
    print(f"is_after(make_time(11, 12, 0), make_time(9, 40, 0)) = {is_after(make_time(11, 12, 0), make_time(9, 40, 0))}")

    # Exercise: make_copy and add_seconds
    print('\n--- Exercise: make_copy and add_seconds ---')
    t = make_time(9, 40, 0)
    c = make_copy(t)
    print(f"make_copy: c is t = {c is t}, c = {describe_object(c)}")
    c.hour = 1
    print(f"After c.hour = 1, t = {describe_object(t)} (unchanged)")
    e = add_seconds(t, 3661)
    print(f"add_seconds(make_time(9, 40, 0), 3661):")
    print_time(e)
    print(f"t unchanged: {describe_object(t)}")

    # Exercise: Date class
    print('\n--- Exercise: Date class ---')
    birthday1 = make_date(1933, 6, 22)
    birthday2 = make_date(1933, 9, 17)
    print('birthday1:')
    print_date(birthday1)
    print('birthday2:')
    print_date(birthday2)
    print(f"is_after(birthday2, birthday1) = {date_is_after(birthday2, birthday1)}")
    print(f"is_after(birthday1, birthday2) = {date_is_after(birthday1, birthday2)}")

    print('\n=== Demo complete ===')
