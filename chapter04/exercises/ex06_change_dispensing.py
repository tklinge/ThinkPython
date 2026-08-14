"""
Exercise: Write a program that computes how many coins to dispense
in a vending machine.

a. Ask the user for the change amount in cents.
b. Compute how many quarters, dimes, nickels, and pennies are needed.
c. Print the number of each coin type.

Example:
    Enter change (in cents): 67
    Here are 2 quarters.
    Here are 1 dimes.
    Here are 2 nickels.
    Here are 2 pennies.
"""


def compute_change(cents: int) -> None:
    """Compute and print the coin breakdown for the given amount in cents.

    >>> compute_change(67)
    Here are 2 quarters.
    Here are 1 dimes.
    Here are 2 nickels.
    Here are 2 pennies.
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
