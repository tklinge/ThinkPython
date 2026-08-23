"""Explore chaos: a simple program illustrating chaotic behavior.

This is Chapter 2's worked example program. It asks for a number between
0 and 1, repeatedly applies a chaotic function to it, and prints the
results — showing how a small change in the starting value produces
wildly different output.

Author:
  John Zelle, Python Programming, Third Edition
  https://mcsp.wartburg.edu/zelle/python/ppics3/
"""


def main() -> None:
    """Illustrate a chaotic function."""
    print("This program illustrates a chaotic function")
    x = float(input("Enter a number between 0 and 1: "))
    for _ in range(10):
        x = 3.9 * x * (1 - x)
        print(x)

if __name__ == "__main__":
    main()
