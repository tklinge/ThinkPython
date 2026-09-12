"""Tour poster printer: frame a band's show details in ASCII art.

Chapter 4 worked example. The star concept: small functions that call
other functions. This file is a tiny poster-printing *library* —

- ``print_rule`` draws a line from repeated characters (string
  repetition from earlier chapters),
- ``print_centered`` pads a line so it sits in the middle of the poster
  (``len`` plus the ``//`` operator), and
- ``print_poster`` composes the two to frame the show's details.

The ``__main__`` section reads the show name, the act, and the venue
with ``input()`` and prints the finished poster.

Run it from the chapter folder:

    python3 examples/tour_poster.py
"""


def print_rule(char: str, width: int) -> None:
    """Print a horizontal rule of width copies of char.

    >>> print_rule("*", 10)
    **********
    """
    print(char * width)


def print_centered(text: str, width: int) -> None:
    """Print text centered on a line of the given width.

    The left padding is the spare space divided by two (floor
    division), so a 6-letter act on a 16-wide line gets 5 spaces.

    >>> print_centered("BIG ECHO", 16)
        BIG ECHO
    """
    padding = (width - len(text)) // 2
    print(" " * padding + text)


def print_poster(title: str, act: str, venue: str, width: int) -> None:
    """Print a framed tour poster: rules top and bottom, details inside."""
    print_rule("=", width)
    print_centered(title, width)
    print_centered("TONIGHT: " + act, width)
    print_centered(venue, width)
    print_rule("=", width)


if __name__ == "__main__":
    print("Tour Poster Printer")
    title = input("Show title: ")
    act = input("The act: ")
    venue = input("Venue and time: ")
    print()
    print_poster(title, act, venue, 40)
