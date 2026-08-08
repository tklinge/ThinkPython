# A simple program illustrating chaotic behavior
#
# Author:
#   John Zelle, Python Programming, Third Edition
#   https://mcsp.wartburg.edu/zelle/python/ppics3/
#
# Included here as a Chapter 2 exploration example.


def main() -> None:
    """Illustrate a chaotic function."""
    print("This program illustrates a chaotic function")
    x = float(input("Enter a number between 0 and 1: "))
    for _ in range(10):
        x = 3.9 * x * (1 - x)
        print(x)


main()
