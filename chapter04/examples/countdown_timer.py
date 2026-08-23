"""Count down to launch.

Chapter 4 worked example: void functions with parameters, a for
loop with range(), and one function calling another function.
"""


def count_down(seconds: int) -> None:
    """Print a countdown from seconds down to 1.

    >>> count_down(3)
    3
    2
    1
    """
    for i in range(seconds, 0, -1):
        print(i)


def launch() -> None:
    """Announce the launch."""
    print("Liftoff!")


def run_timer(seconds: int) -> None:
    """Run the full countdown, then announce the launch."""
    print("T-minus", seconds, "seconds")
    count_down(seconds)
    launch()


if __name__ == "__main__":
    print("Countdown Timer")
    run_timer(5)
