"""Demonstrate key concepts from Chapter 16: Classes and Methods.

Run this script in VS Code to see examples of methods, static methods,
special methods (__init__, __str__, __add__), operator overloading,
and the assert statement for debugging.
"""


# --- Time class with all methods ---

class Time:
    """Represents the time of day.

    Attributes:
        hour: int — hours (0-23)
        minute: int — minutes (0-59)
        second: float or int — seconds (0-59)
    """

    def __init__(self, hour: int = 0, minute: int = 0, second: int = 0) -> None:
        """Initialize a Time object.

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

    # NOTE: Complete solution to Exercise 2 (`add_time`) — coach with hints,
    # don't paste this in.
    def add_time(self, hours: int, minutes: int, seconds: int) -> Time:
        """Return a new Time with the given duration added.

        Instance method — called on a Time object.

        >>> start = Time(9, 40, 0)
        >>> end = start.add_time(1, 32, 0)
        >>> str(end)
        '11:12:00'
        >>> str(start)
        '09:40:00'
        """
        duration = Time(hours, minutes, seconds)
        total_seconds = self.time_to_int() + duration.time_to_int()
        return Time.int_to_time(total_seconds)

    def is_after(self, other: Time) -> bool:
        """Return True if this time is after other.

        >>> Time(11, 12, 0).is_after(Time(9, 40, 0))
        True
        >>> Time(9, 40, 0).is_after(Time(11, 12, 0))
        False
        >>> Time(9, 40, 0).is_after(Time(9, 40, 0))
        False
        """
        return self.time_to_int() > other.time_to_int()

    # NOTE: Complete solution to Exercise 2 (`__add__`) — coach with hints,
    # don't paste this in.
    def __add__(self, other: Time) -> Time:
        """Add two Time objects using the + operator.

        >>> t1 = Time(9, 40, 0)
        >>> t2 = Time(1, 32, 0)
        >>> str(t1 + t2)
        '11:12:00'
        """
        total_seconds = self.time_to_int() + other.time_to_int()
        return Time.int_to_time(total_seconds)

    def is_valid(self) -> bool:
        """Check invariants: hour >= 0, 0 <= minute < 60, 0 <= second < 60,
        hour and minute are integers.

        >>> Time(9, 40, 0).is_valid()
        True
        >>> Time(0, 0, 0).is_valid()
        True
        >>> Time(-1, 0, 0).is_valid()
        False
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
        """Convert total seconds to a new Time object.

        Static method — invoked on the class, not an instance.

        >>> t = Time.int_to_time(3661)
        >>> str(t)
        '01:01:01'
        >>> t = Time.int_to_time(34800)
        >>> str(t)
        '09:40:00'
        """
        minute, second = divmod(seconds, 60)
        hour, minute = divmod(minute, 60)
        return Time(hour, minute, second)


# --- Helper function (backward compat) ---

def make_time(hour: int, minute: int, second: int) -> Time:
    """Create and return a Time object with the given values.

    Kept for backward compatibility — Time.__init__ makes this redundant.

    >>> t = make_time(11, 59, 1)
    >>> t.hour, t.minute, t.second
    (11, 59, 1)
    """
    return Time(hour, minute, second)


# NOTE: The Date class below is the complete solution to Exercise 1 —
# coach with hints, don't paste it in.

# --- Date class (exercise solution) ---

class Date:
    """Represents a year, month, and day.

    Attributes:
        year: int
        month: int (1-12)
        day: int (1-31)
    """

    def __init__(self, year: int, month: int, day: int) -> None:
        """Initialize a Date object.

        >>> d = Date(1933, 6, 22)
        >>> d.year, d.month, d.day
        (1933, 6, 22)
        """
        self.year = year
        self.month = month
        self.day = day

    def __str__(self) -> str:
        """Return a string representation in YYYY-MM-DD format.

        >>> str(Date(1933, 6, 22))
        '1933-06-22'
        >>> str(Date(2026, 1, 5))
        '2026-01-05'
        """
        return f'{self.year:04d}-{self.month:02d}-{self.day:02d}'

    def to_tuple(self) -> tuple[int, int, int]:
        """Return (year, month, day) tuple for comparison.

        >>> Date(1933, 6, 22).to_tuple()
        (1933, 6, 22)
        >>> Date(2026, 1, 1).to_tuple()
        (2026, 1, 1)
        """
        return (self.year, self.month, self.day)

    def is_after(self, other: Date) -> bool:
        """Return True if this date comes after other.

        Uses tuple comparison on (year, month, day).

        >>> d1 = Date(1933, 6, 22)
        >>> d2 = Date(1933, 9, 17)
        >>> d1.is_after(d2)
        False
        >>> d2.is_after(d1)
        True
        >>> d1.is_after(d1)
        False
        """
        return self.to_tuple() > other.to_tuple()


if __name__ == '__main__':
    print('=== Chapter 16: Classes and Methods Demo ===')

    # Defining methods — function vs method syntax
    print('\n--- Defining methods ---')
    start = make_time(9, 40, 0)
    print('Function syntax: Time.print_time(start)')
    Time.print_time(start)
    print('Method syntax: start.print_time()')
    start.print_time()

    # time_to_int as method
    print('\n--- time_to_int as method ---')
    print(f"start.time_to_int() = {start.time_to_int()}")

    # Static methods — int_to_time
    print('\n--- Static methods ---')
    start = Time.int_to_time(34800)
    print(f"Time.int_to_time(34800)")
    start.print_time()

    # Instance methods — add_time
    print('\n--- Instance methods: add_time ---')
    end = start.add_time(1, 32, 0)
    print(f"start.add_time(1, 32, 0):")
    end.print_time()

    # Comparing Time objects
    print('\n--- Comparing Time objects: is_after ---')
    print(f"end.is_after(start) = {end.is_after(start)}")
    print(f"start.is_after(end) = {start.is_after(end)}")

    # __str__ method
    print('\n--- __str__ method ---')
    print(f"end.__str__() = {end.__str__()}")
    print(f"str(end) = {str(end)}")
    print("print(end):", end)
    print()

    # __init__ method
    print('\n--- __init__ method ---')
    print(f"Time(9, 40, 0) => {Time(9, 40, 0)}")
    print(f"Time() => {Time()}")
    print(f"Time(9) => {Time(9)}")
    print(f"Time(9, 45) => {Time(9, 45)}")

    # Operator overloading — __add__
    print('\n--- Operator overloading: __add__ ---')
    start = Time(9, 40, 0)
    duration = Time(1, 32, 0)
    end = start + duration
    print(f"Time(9, 40, 0) + Time(1, 32, 0) = {end}")

    # What happens behind the scenes
    print('\n--- Behind the scenes ---')
    print("start + duration triggers:")
    print("  1. __init__ when creating Time objects")
    print("  2. __add__ when using the + operator")
    print("  3. __str__ when printing the result")

    # Debugging — invariants and assert
    print('\n--- Debugging: invariants and assert ---')
    bad_time = Time(minute=132)
    print(f"bad_time = Time(minute=132) => {bad_time}")
    print(f"bad_time.is_valid() = {bad_time.is_valid()}")
    print("Trying: start.is_after(bad_time) with assert check...")
    print("(This raises AssertionError because minute=132 is invalid)")

    # Exercise: Date class
    print('\n--- Exercise: Date class with methods ---')
    birthday1 = Date(1933, 6, 22)
    birthday2 = Date(1933, 9, 17)
    print(f"Date(1933, 6, 22) => {birthday1}")
    print(f"Date(1933, 9, 17) => {birthday2}")
    print(f"birthday1.is_after(birthday2) = {birthday1.is_after(birthday2)}")
    print(f"birthday2.is_after(birthday1) = {birthday2.is_after(birthday1)}")

    print('\n=== Demo complete ===')
