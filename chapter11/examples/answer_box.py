"""The answer box: a memo for a function that asks the same question twice.

Chapter 11 worked example. The reading's `fibonacci` is slow for a simple
reason: the call graph asks for `fibonacci(2)` over and over, and each
time the function does the work again. A publisher does not re-count the
same slips either -- somebody writes the answer on a card and puts it in
the box. That box is a dictionary, and a stored answer is called a
**memo**.

What this file demonstrates, in order:

- ``fibonacci_slow`` -- the Chapter 7 recursion, with a call counter so we
  can see the repeated work without timing anything.
- ``fibonacci_memo`` -- the reading's memoized version: check the box, and
  if the answer is not there, compute it and write a card.
- ``slow_calls_for`` / ``memo_calls_for`` -- count the calls each version
  needs from a cold box, the timing-free comparison the main block reports.
- ``cards_written`` -- how many answers the box is holding.

No data files needed:

    python3 examples/answer_box.py
"""

# A counter shared by the slow function, so we can count its calls.
slow_calls: int = 0


def fibonacci_slow(n: int) -> int:
    """Compute the nth Fibonacci number recursively (no memo).

    Counts every call in the global slow_calls so the main block can
    show how many calls the naive version needs.

    >>> fibonacci_slow(0)
    0
    >>> fibonacci_slow(1)
    1
    >>> fibonacci_slow(10)
    55
    """
    global slow_calls
    slow_calls += 1
    if n <= 1:
        return n
    return fibonacci_slow(n - 1) + fibonacci_slow(n - 2)


# The answer box: two cards to start, one added for each answer computed.
known: dict[int, int] = {0: 0, 1: 1}

# A counter for the memoized version too, so both sides are measured alike.
memo_calls: int = 0


def fibonacci_memo(n: int) -> int:
    """Compute the nth Fibonacci number using a memo dictionary.

    This is the reading's version: `known` is the box of cards. If the
    answer is in the box, return it; if not, compute it, write a card,
    then return it. The `memo_calls` line is instrumentation only.

    >>> fibonacci_memo(0)
    0
    >>> fibonacci_memo(1)
    1
    >>> fibonacci_memo(10)
    55
    >>> fibonacci_memo(40)
    102334155
    """
    global memo_calls
    memo_calls += 1
    if n in known:
        return known[n]
    res = fibonacci_memo(n - 1) + fibonacci_memo(n - 2)
    known[n] = res
    return res


def slow_calls_for(n: int) -> int:
    """Return how many calls fibonacci_slow needs to compute n.

    The counter is reset first, so the result does not depend on what has
    been computed before.

    >>> slow_calls_for(4)
    9
    >>> slow_calls_for(10)
    177
    """
    global slow_calls
    slow_calls = 0
    fibonacci_slow(n)
    return slow_calls


def memo_calls_for(n: int) -> int:
    """Return how many calls fibonacci_memo needs to compute n from a cold box.

    The box is emptied (``clear``, then the two starting cards back in) and
    the counter reset, so both counts in the report measure one cold run.

    >>> memo_calls_for(4)
    7
    >>> memo_calls_for(10)
    19
    """
    known.clear()
    known[0] = 0
    known[1] = 1
    global memo_calls
    memo_calls = 0
    fibonacci_memo(n)
    return memo_calls


def cards_written() -> int:
    """Return how many answers the box holds beyond the two it started with.

    No doctest: this depends on how much has already been computed, which
    is the point of a memo -- earlier work is never wasted.
    """
    return len(known) - 2


if __name__ == '__main__':
    print("--- The answer box (Chapter 11's memo) ---")
    print('fibonacci_memo(10) = ' + str(fibonacci_memo(10)))
    print('fibonacci_memo(20) = ' + str(fibonacci_memo(20)))
    print('fibonacci_memo(40) = ' + str(fibonacci_memo(40)))
    print('Cards written for that: ' + str(cards_written()))

    print('\n--- Counting calls instead of seconds ---')
    for n in [10, 20, 30]:
        print('n = ' + str(n) + ':  slow needs ' + str(slow_calls_for(n))
              + ' calls,  memo needs ' + str(memo_calls_for(n)))
    print('Same answers, wildly different amounts of work.')