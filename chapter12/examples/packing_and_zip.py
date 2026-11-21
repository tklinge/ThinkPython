"""Argument packing and zip: pairing up two lists of game scores.

Chapter 12 worked example: variable-length argument tuples
(`*values` in `total` and `average`), unpacking a tuple into a
call with `divmod(*pair)`, and `zip` to iterate two lists in
parallel — the chapter's tuple patterns applied to a small
scorekeeping task.

Run from anywhere:

    python3 examples/packing_and_zip.py
"""


def total(*values: float) -> float:
    """Add up any number of values (packed into a tuple).

    >>> total(1, 2, 3)
    6
    >>> total(10.5, 20.5)
    31.0
    """
    return sum(values)


def average(*values: float) -> float:
    """Compute the mean of any number of values.

    >>> average(1, 2, 3)
    2.0
    >>> average(10, 20, 30, 40)
    25.0
    """
    if len(values) == 0:
        raise ValueError('average() requires at least one value')
    return total(*values) / len(values)


def paired_scores(home: list[int], away: list[int]) -> list[tuple[int, int]]:
    """Pair up two score lists with zip, one pair per game.

    >>> paired_scores([1, 2], [5, 5])
    [(1, 5), (2, 5)]
    """
    return list(zip(home, away))


def wins(score_pairs: list[tuple[int, int]]) -> int:
    """Count how many times the home score in a pair beats the away score.

    >>> wins([(1, 5), (2, 2), (7, 3)])
    1
    """
    count = 0
    for home, away in score_pairs:
        if home > away:
            count += 1
    return count


if __name__ == '__main__':
    home_scores = [1, 2, 4, 5, 1, 5, 2]
    away_scores = [5, 5, 2, 2, 5, 2, 3]

    print('=== Packing and zip ===\n')

    print('--- Packed arguments ---')
    print('total(*home_scores)  = ' + str(total(*home_scores)))
    print('average(*home_scores) = ' + str(round(average(*home_scores), 2)))

    print('\n--- Zip pairing ---')
    for game, (home, away) in enumerate(paired_scores(home_scores, away_scores), 1):
        print('  game ' + str(game) + ': home ' + str(home) + ' - away ' + str(away))

    print('\nHome wins: ' + str(wins(list(zip(home_scores, away_scores)))))

    print('\n--- Unpacking into a call ---')
    pair = (7, 3)
    quotient, remainder = divmod(*pair)
    print('divmod(*' + str(pair) + ') -> quotient=' + str(quotient)
          + ', remainder=' + str(remainder))
