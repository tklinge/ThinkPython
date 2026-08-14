"""
Exercise: Write a program that subtracts two times and computes
the elapsed time.

a. Ask the user for the start time (minutes and seconds) and
   end time (minutes and seconds).
b. Compute the difference between the end time and start time.
c. Output the elapsed time in minutes and seconds.

Note: Seconds should be between 0 and 59. Use % and // operators.

Example:
    Enter start minutes: 2
    Enter start seconds: 30
    Enter end minutes: 3
    Enter end seconds: 45
    Elapsed time: 1 minute and 15 seconds
"""


def compute_elapsed(start_min: int, start_sec: int,
                    end_min: int, end_sec: int) -> tuple[int, int]:
    """Compute elapsed time between start and end in minutes and seconds.

    Returns a tuple of (elapsed_minutes, elapsed_seconds).

    >>> compute_elapsed(2, 30, 3, 45)
    (1, 15)
    >>> compute_elapsed(1, 45, 2, 30)
    (0, 45)
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
