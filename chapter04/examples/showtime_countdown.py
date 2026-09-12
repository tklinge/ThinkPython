"""Count down to showtime.

Chapter 4 worked example: void functions with parameters, a for loop
with range(), and one function calling another function — the band is
about to take the stage, and the show opens on three...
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


def lights_out() -> None:
    """Announce the house lights going down."""
    print("Lights out...")


def curtain_up() -> None:
    """Announce the band taking the stage."""
    print("The band takes the stage!")


def run_countdown(seconds: int) -> None:
    """Run the full pre-show sequence: countdown, lights, curtain."""
    print("Showtime in", seconds, "seconds")
    count_down(seconds)
    lights_out()
    curtain_up()


if __name__ == "__main__":
    print("Showtime Countdown")
    run_countdown(5)
