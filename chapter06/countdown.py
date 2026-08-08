"""Recursive countdown and print_n_times functions.

Run this script in VS Code to see the recursive functions from Chapter 6.
"""


def countdown(n: int) -> None:
    """Count down from n to Blastoff! using recursion."""
    if n <= 0:
        print('Blastoff!')
    else:
        print(n)
        countdown(n - 1)


def print_n_times(string: str, n: int) -> None:
    """Print a string n times using recursion."""
    if n > 0:
        print(string)
        print_n_times(string, n - 1)


# Run examples
print("=== countdown(3) ===")
countdown(3)

print("\n=== print_n_times('Spam', 4) ===")
print_n_times('Spam', 4)
