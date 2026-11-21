"""
Exercise: Write a function that subtracts two times and computes
the elapsed time.

a. Compute the difference between the end time and start time, where
   each time is given as minutes and seconds, and return the elapsed
   time in seconds.
b. Convert that number of seconds back into minutes and seconds.

The doctests are the spec. If you want to run it interactively, add
your own prompts that ask the user for the start and end times.

Note: The leftover seconds have to land between 0 and 59, which is why
you convert both times to seconds first, subtract, and only then convert
back with % and // — the same take-and-keep pattern as Exercise 6.

Example (interactive version):
    Enter start minutes: 2
    Enter start seconds: 30
    Enter end minutes: 3
    Enter end seconds: 45
    Elapsed time: 75 seconds
    That is 1 minutes and 15 seconds.
"""


def compute_elapsed(start_min: int, start_sec: int,
                    end_min: int, end_sec: int) -> int:
    """Return the number of seconds between two times on the same day.

    Each time is given as a minute count and a second count.

    >>> compute_elapsed(2, 30, 3, 45)
    75
    >>> compute_elapsed(1, 45, 2, 30)
    45
    >>> compute_elapsed(0, 0, 1, 0)
    60
    """
    # YOUR CODE HERE
    pass


def minutes_and_seconds(total_seconds: int) -> str:
    """Return total_seconds written out as minutes and seconds.

    The wording is always plural -- "1 minutes" and "0 seconds" included
    -- for the same reason Exercise 6 prints "Here are 1 dimes.": picking
    between "minute" and "minutes" takes an ``if``, which is Chapter 6.

    >>> minutes_and_seconds(75)
    '1 minutes and 15 seconds'
    >>> minutes_and_seconds(45)
    '0 minutes and 45 seconds'
    >>> minutes_and_seconds(120)
    '2 minutes and 0 seconds'
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares text exactly. If it reports a failure but your
# output looks correct, check for extra or missing spaces.

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
