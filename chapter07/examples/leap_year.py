"""Leap-year checker.

Chapter 7 worked example: boolean functions that return True/False (in
the concise `return x % y == 0` form), a boolean function with
conditional returns, and composing earlier-chapter skills (input, int
conversion, for loops with range).
"""


def is_divisible(x: int, y: int) -> bool:
    """Return True if x is divisible by y with no remainder.

    >>> is_divisible(6, 4)
    False
    >>> is_divisible(6, 3)
    True
    """
    return x % y == 0


def is_leap_year(year: int) -> bool:
    """Return True if year is a leap year in the Gregorian calendar.

    A year is a leap year if it is divisible by 4, except that years
    divisible by 100 are not leap years unless they are also divisible
    by 400.

    >>> is_leap_year(1900)
    False
    >>> is_leap_year(2000)
    True
    >>> is_leap_year(2024)
    True
    """
    if is_divisible(year, 400):
        return True
    elif is_divisible(year, 100):
        return False
    elif is_divisible(year, 4):
        return True
    else:
        return False


def leap_years(start: int, end: int) -> None:
    """Print every leap year from start through end (inclusive)."""
    for year in range(start, end + 1):
        if is_leap_year(year):
            print(year)


if __name__ == "__main__":
    print("Leap Year Checker")
    year_text = input("Enter a year to check: ")
    year = int(year_text)
    if is_leap_year(year):
        print(str(year) + " is a leap year.")
    else:
        print(str(year) + " is not a leap year.")
    print()
    print("Leap years from 1990 to 2025:")
    leap_years(1990, 2025)
