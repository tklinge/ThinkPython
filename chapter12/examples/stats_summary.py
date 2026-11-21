"""Small statistics toolkit over numbers.

Chapter 12 worked example: functions that return and unpack tuples
(`min_max`), variable-length argument tuples (`*args` in `mean` and
`trimmed_mean`), and using the unpacked values to build a summary
line — combining Chapter 12 tuples with Chapters 4-7 functions.

Run from anywhere:

    python3 examples/stats_summary.py
"""


def min_max(t: list[float]) -> tuple[float, float]:
    """Return the minimum and maximum values in a sequence as a tuple.

    >>> min_max([2, 4, 1, 3])
    (1, 4)
    >>> min_max([5])
    (5, 5)
    """
    return min(t), max(t)


def mean(*args: float) -> float:
    """Compute the arithmetic mean of any number of arguments.

    >>> mean(1, 2, 3)
    2.0
    >>> mean(10, 20, 30, 40)
    25.0
    """
    return sum(args) / len(args)


def trimmed_mean(*args: float) -> float:
    """Compute the mean after removing the lowest and highest values.

    >>> trimmed_mean(1, 2, 3, 10)
    2.5
    >>> trimmed_mean(5, 10, 15)
    10.0
    """
    low, high = min_max(args)
    trimmed = list(args)
    trimmed.remove(low)
    trimmed.remove(high)
    return mean(*trimmed)


def summary(values: list[float]) -> tuple[float, float, float]:
    """Return (min, max, mean) for a list of numbers as one tuple.

    >>> summary([2, 4, 1, 3])
    (1, 4, 2.5)
    """
    low, high = min_max(values)
    return low, high, mean(*values)


def two_decimals(value: float) -> str:
    """Return value as a string with exactly two decimal places.

    Reproduces `:.2f`-style formatting using round and str.

    >>> two_decimals(78.0)
    '78.00'
    >>> two_decimals(168.8333)
    '168.83'
    """
    text = str(round(value, 2))
    if '.' not in text:
        return text + '.00'
    whole, fraction = text.split('.')
    return whole + '.' + (fraction + '00')[:2]


def print_summary(label: str, values: list[float]) -> None:
    """Print one summary line for a list, unpacking the tuple result."""
    low, high, average = summary(values)
    print(label + ': min=' + str(low) + '  max=' + str(high)
          + '  mean=' + two_decimals(average))


if __name__ == '__main__':
    test_scores = [72, 85, 91, 64, 78]
    heights = [158, 171, 165, 183, 160, 176]

    print('=== Statistics summary ===\n')
    for label, values in [('Test scores', test_scores),
                          ('Heights (cm)', heights)]:
        print_summary(label, values)

    print('\n--- Trimmed means (drop one low and one high) ---')
    print('Trimmed mean of test scores: ' + two_decimals(trimmed_mean(*test_scores)))
    print('Trimmed mean of heights:     ' + two_decimals(trimmed_mean(*heights)))
