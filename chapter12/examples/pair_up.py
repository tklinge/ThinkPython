"""Pair up: zip, packing and unpacking on the club's game board.

Chapter 12 worked example. Running puzzle night means a lot of small
bookkeeping jobs that are all the same shape: **two lists that belong
together**, and a bundle of values that needs to be split apart. Teams and
tables, one round's two scores, a plan of puzzles per round. The chapter
gives you four tools for those jobs, and this file uses each of them on a
job the club actually has.

- ``pair_teams`` / ``round_results`` -- ``zip`` stitches two lists into a
  list of tuples, one tuple per row of the board.
- ``print_board`` -- ``enumerate`` plus nested unpacking:
  ``for number, (team, table) in ...``.
- ``wins`` -- unpacking each ``(home, away)`` pair straight in the ``for``
  statement.
- ``total`` / ``average`` -- ``*values`` packs any number of arguments into
  one tuple.
- ``rounds_and_leftovers`` -- the reverse move, ``divmod(*plan)``, unpacking
  a tuple into an argument list.

Run from anywhere:

    python3 examples/pair_up.py
"""


def total(*values: float) -> float:
    """Add up any number of values (packed into a tuple).

    >>> total(1, 2, 3)
    6
    >>> total(10.5, 20.5)
    31.0
    """
    return sum(values)


def average(*values: float) -> float | None:
    """Compute the mean of any number of values.

    Returns None for no values at all -- a round that nobody scored has no
    average, and ``None`` (Chapter 9's answer to "no result") says so more
    honestly than 0.0 would.

    >>> average(1, 2, 3)
    2.0
    >>> average(10, 20, 30, 40)
    25.0
    >>> print(average())
    None
    """
    if len(values) == 0:
        return None
    return total(*values) / len(values)


def pair_teams(teams: list[str], tables: list[int]) -> list[tuple[str, int]]:
    """Pair up team names with table numbers, one tuple per row.

    ``zip`` stops with the shorter list, so an unpaired team simply does
    not appear on the board.

    >>> pair_teams(['Anagrams', 'Metathesis'], [1, 2])
    [('Anagrams', 1), ('Metathesis', 2)]
    >>> pair_teams(['Anagrams', 'Orphans'], [1])
    [('Anagrams', 1)]
    """
    return list(zip(teams, tables))


def print_board(board: list[tuple[str, int]]) -> None:
    """Print the seating board, numbering the rows with enumerate."""
    for number, (team, table) in enumerate(board, 1):
        print('  ' + str(number) + '. ' + team + ' at table ' + str(table))


def round_results(home: list[int], away: list[int]) -> list[tuple[int, int]]:
    """Pair up two score lists with zip, one pair per round.

    >>> round_results([1, 2], [5, 5])
    [(1, 5), (2, 5)]
    """
    return list(zip(home, away))


def wins(score_pairs: list[tuple[int, int]]) -> int:
    """Count how many times the home score in a pair beats the away score.

    The loop statement does the unpacking: each pair lands in two names.

    >>> wins([(1, 5), (2, 2), (7, 3)])
    1
    """
    count = 0
    for home, away in score_pairs:
        if home > away:
            count += 1
    return count


def rounds_and_leftovers(plan: tuple[int, int]) -> tuple[int, int]:
    """Turn a (puzzles, per_round) plan into (full rounds, leftovers).

    The star of this function is the one line: ``divmod(*plan)`` unpacks
    the tuple into the two arguments ``divmod`` wants.

    >>> rounds_and_leftovers((17, 4))
    (4, 1)
    >>> rounds_and_leftovers((12, 4))
    (3, 0)
    """
    return divmod(*plan)


if __name__ == '__main__':
    teams = ['The Anagrams', 'Rediffusion', 'Metathesis', 'Doublets']
    tables = [1, 2, 3, 4]
    home_scores = [1, 2, 4, 5, 1, 5, 2]
    away_scores = [5, 5, 2, 2, 5, 2, 3]

    print('=== Puzzle night, tonight\'s board ===\n')
    print_board(pair_teams(teams, tables))

    print('\n--- Two lists that belong together ---')
    pairs = round_results(home_scores, away_scores)
    for number, (home, away) in enumerate(pairs, 1):
        print('  round ' + str(number) + ': ' + str(home) + ' - ' + str(away))

    print('\nHome wins: ' + str(wins(pairs)))
    print('Home total: ' + str(total(*home_scores))
          + '   away total: ' + str(total(*away_scores)))
    home_average = average(*home_scores)
    if home_average is None:
        print('No home scores recorded, so no home average.')
    else:
        print('Home average per round: ' + str(round(home_average, 2)))
    print('An unscored round averages: ' + str(average()))

    print('\n--- Unpacking a tuple into a call ---')
    for plan in [(17, 4), (12, 4), (9, 4)]:
        rounds, leftovers = rounds_and_leftovers(plan)
        print('  ' + str(plan[0]) + ' puzzles at ' + str(plan[1])
              + ' a round -> ' + str(rounds) + ' full rounds, '
              + str(leftovers) + ' left over')
