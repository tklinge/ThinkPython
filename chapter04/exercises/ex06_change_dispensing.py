"""
Exercise: Write a function that computes how many coins to dispense
in a vending machine.

a. Compute how many quarters, dimes, nickels, and pennies are needed
   for a given amount in cents.
b. Print the number of each coin type.

The doctests are the spec. If you want to run it interactively, add
your own prompts that ask the user for the change amount in cents.

Example (interactive version):
    Enter change (in cents): 67
    Here are 2 quarters.
    Here are 1 dimes.
    Here are 1 nickels.
    Here are 2 pennies.
"""


def compute_change(cents: int) -> None:
    """Compute and print the coin breakdown for the given amount in cents.

    >>> compute_change(67)
    Here are 2 quarters.
    Here are 1 dimes.
    Here are 1 nickels.
    Here are 2 pennies.
    """
    # YOUR CODE HERE
    pass


# Note: doctest compares printed output exactly. If it reports a failure
# but your output looks correct, check for extra or missing spaces/lines.

if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
