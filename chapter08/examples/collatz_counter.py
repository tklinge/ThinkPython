"""Collatz sequence explorer: a famous unsolved mystery.

Chapter 8 worked example. The Collatz conjecture is a real open problem
in mathematics: start with any positive number, halve it if it's even or
map it to ``3 * n + 1`` if it's odd — it always (apparently!) reaches 1,
but no one has proved it. That "always, but unproven" nature is exactly
what a *while* loop is for: keep iterating until a condition is met.

The file shows ``while`` with a counter (accumulator), conditional
updates, and a ``for`` loop that tracks the "hardest" number under a
limit. This edition doesn't cover ``while`` in a dedicated section, so
ask your coding assistant to walk you through it.
"""


def collatz_steps(start: int) -> int:
    """Return the number of steps for start to reach 1.

    At each step: even numbers are halved, odd numbers are mapped to
    3 * n + 1. A number that starts at 1 takes 0 steps.

    >>> collatz_steps(1)
    0
    >>> collatz_steps(2)
    1
    >>> collatz_steps(7)
    16
    """
    count = 0
    while start != 1:
        if start % 2 == 0:
            start = start // 2
        else:
            start = 3 * start + 1
        count += 1
    return count


def collatz_sequence(start: int) -> None:
    """Print the Collatz sequence from start down to 1."""
    while start != 1:
        print(start, end=' ')
        if start % 2 == 0:
            start = start // 2
        else:
            start = 3 * start + 1
    print(start)


def hardest_number(upper: int) -> int:
    """Return the number below upper whose sequence takes the most steps.

    >>> hardest_number(6)
    3
    >>> hardest_number(10)
    9
    """
    hardest = 1
    hardest_steps = 0
    for number in range(1, upper):
        steps = collatz_steps(number)
        if steps > hardest_steps:
            hardest = number
            hardest_steps = steps
    return hardest


if __name__ == "__main__":
    print('Collatz explorer')
    start = int(input('Enter a starting number: '))
    while start < 1:
        print('The starting number must be a positive integer.')
        start = int(input('Enter a starting number: '))
    print(str(start) + ' takes ' + str(collatz_steps(start)) + ' steps to reach 1:')
    collatz_sequence(start)
    hardest = hardest_number(1000)
    print('Below 1000, the hardest number is ' + str(hardest)
          + ' with ' + str(collatz_steps(hardest)) + ' steps.')
