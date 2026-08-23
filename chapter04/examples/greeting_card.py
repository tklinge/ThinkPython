"""Build a simple greeting card from the user's name.

Chapter 4 worked example: function definitions, parameters and
arguments, void functions, and one function calling another.
String repetition and input() come from earlier chapters.
"""


def print_rule(char: str, width: int) -> None:
    """Print a horizontal rule made from width copies of char.

    >>> print_rule("*", 10)
    **********
    """
    print(char * width)


def print_name_banner(name: str) -> None:
    """Print a name banner line for the greeting card.

    >>> print_name_banner("Alice")
    *** Alice ***
    """
    print("*** " + name + " ***")


def print_greeting_card(name: str) -> None:
    """Print a whole greeting card for the given name."""
    print_rule("*", 20)
    print()
    print_name_banner(name)
    print("Welcome aboard!")
    print()
    print_rule("*", 20)


if __name__ == "__main__":
    print("Greeting Card Builder")
    print_rule("=", 20)
    name = input("Who is the card for? ")
    print_greeting_card(name)
