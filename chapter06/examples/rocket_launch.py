"""Count down to launch, using recursion.

Chapter 6 worked example. This is the chapter's first idea — a function
calling itself — as a runnable program. Each call does a little work
(print one number) and then calls itself with a simpler argument
(``n - 1``) until the base case (``n <= 0``) fires the countdown to
Blastoff!. The same base-case / recursive-case pattern drives
``print_n_times``.

Run this file in VS Code to see the output.
"""


def countdown(n: int) -> None:
    """Count down from n to Blastoff! using recursion.

    Base case: n <= 0 — print 'Blastoff!' and stop.
    Recursive case: print n, then call countdown(n - 1).
    """
    if n <= 0:
        print('Blastoff!')
    else:
        print(n)
        countdown(n - 1)


def print_n_times(string: str, n: int) -> None:
    """Print a string n times using recursion.

    Base case: n <= 0 — do nothing.
    Recursive case: print once, then call print_n_times(n - 1).
    """
    if n > 0:
        print(string)
        print_n_times(string, n - 1)


def main() -> None:
    """Run the worked examples from the chapter reading."""
    print("=== countdown(3) ===")
    countdown(3)

    print("\n=== print_n_times('Spam', 4) ===")
    print_n_times('Spam', 4)


if __name__ == "__main__":
    main()
