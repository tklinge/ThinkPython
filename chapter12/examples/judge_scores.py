"""Judge scores: tuple returns and unpacking for the puzzle night panel.

Chapter 12 worked example. It is puzzle night at the Anagram Club, and a
team's solve is rated by a panel of judges. The club's one rule is that
the highest mark and the lowest mark are thrown out before the average --
so every part of this job hands back more than one number, which is
exactly what a tuple is for.

The tuple patterns, in order:

- ``min_max`` -- ``return min(t), max(t)``: one return statement, two values.
- ``mean`` / ``trimmed_mean`` -- ``*args`` packs any number of arguments
  into a tuple, and ``mean(*trimmed)`` unpacks a list back into an argument
  list.
- ``summary`` -- a function that returns three values, and the caller that
  unpacks them into three names.
- ``two_decimals`` -- a plain function, so the summary line prints evenly.

Run from anywhere:

    python3 examples/judge_scores.py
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

    The arguments arrive packed into a tuple named ``args``.

    >>> mean(1, 2, 3)
    2.0
    >>> mean(10, 20, 30, 40)
    25.0
    """
    return sum(args) / len(args)


def trimmed_mean(*args: float) -> float:
    """Compute the mean after removing the lowest and highest values.

    This is the club's judging rule. ``low, high = min_max(args)`` unpacks
    the tuple into two names, and each ``remove`` drops one copy.

    >>> trimmed_mean(1, 2, 3, 10)
    2.5
    >>> trimmed_mean(5, 10, 15)
    10.0
    >>> trimmed_mean(7, 7, 7, 7)
    7.0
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

    Reproduces `:.2f`-style formatting using round and str, which is all
    the tools a Chapter 12 reader has.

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
    """Print one summary line for a list, unpacking the tuple result.

    The left-hand side of that assignment is a tuple of names, and the
    right-hand side is a tuple of values -- Python matches them up
    position by position.
    """
    low, high, average = summary(values)
    print(label + ': low=' + str(low) + '  high=' + str(high)
          + '  panel mean=' + two_decimals(average))


if __name__ == '__main__':
    panels = [
        ('The Anagrams', [7, 8, 9, 6, 8]),
        ('Rediffusion', [9, 9, 7, 10, 8]),
        ('Metathesis', [5, 7, 6, 8, 6]),
    ]

    print('=== Puzzle night: the panel says ===\n')
    for team, marks in panels:
        print_summary(team, marks)
        print('  after dropping the high and the low: '
              + two_decimals(trimmed_mean(*marks)))

    print('\n--- Unpacking, one value at a time ---')
    all_marks = []
    for team, marks in panels:
        for mark in marks:
            all_marks.append(mark)
    low, high = min_max(all_marks)
    print('Across the whole night the panel ranged from ' + str(low)
          + ' to ' + str(high) + ' (' + str(len(all_marks)) + ' marks)')

    print('\n--- A tuple is also just an argument list, packed ---')
    winning_marks = [9, 9, 7, 10, 8]
    print('mean(*' + str(winning_marks) + ') = ' + str(mean(*winning_marks)))
