"""Memoized fibonacci: the memo pattern from Chapter 11.

Chapter 11 worked example: storing previously computed results in a
dictionary (a memo) so a recursive function doesn't recompute them.
The main block counts how many times each version calls itself — a
timing-free way to see why the memo makes the difference.

No data files needed:

    python3 examples/fibonacci_memo.py
"""

# A counter shared by the slow function, so we can count its calls.
slow_calls: int = 0


def fibonacci_slow(n: int) -> int:
    """Compute the nth Fibonacci number recursively (no memo).

    Counts every call in the global slow_calls so the main block can
    show how many calls the naive version needs.
    """
    global slow_calls
    slow_calls += 1
    if n <= 1:
        return n
    return fibonacci_slow(n - 1) + fibonacci_slow(n - 2)


known: dict[int, int] = {0: 0, 1: 1}


def fibonacci_memo(n: int) -> int:
    """Compute the nth Fibonacci number using a memo dictionary."""
    if n in known:
        return known[n]
    res = fibonacci_memo(n - 1) + fibonacci_memo(n - 2)
    known[n] = res
    return res


def memo_lookups_saved(n: int) -> int:
    """Return how many entries the memo holds after computing n.

    Each stored entry is a value the recursive version would otherwise
    have to recompute.
    """
    return len(known) - 2  # subtract the two entries the memo starts with


if __name__ == '__main__':
    print('--- Memoized fibonacci ---')
    print(f'fibonacci_memo(10) = {fibonacci_memo(10)}')
    print(f'fibonacci_memo(20) = {fibonacci_memo(20)}')
    print(f'fibonacci_memo(40) = {fibonacci_memo(40)}')
    print(f'Memo holds {memo_lookups_saved(40)} entries after computing 40')

    print('\n--- Call-count comparison (timing-free) ---')
    n = 30
    slow_calls = 0
    fibonacci_slow(n)
    print(f'fibonacci_slow({n}) made {slow_calls} calls')
    print(f'fibonacci_memo({n}) makes at most {2 * n} new entries, '
          f'so roughly that many calls')
