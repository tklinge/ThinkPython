"""
Exercise: Write a function called total_bill that takes a subtotal, a tax
rate, and a tip rate (all floats between 0 and 1) and returns the total
amount owed as a float.

For example, total_bill(20.0, 0.10, 0.15) is 25.0 (20 + 2 tax + 3 tip).

The next chapter teaches functions — for now, treat the function as a
machine you fill in: it takes the inputs on the left, returns the result
on the right.
"""


def total_bill(subtotal: float, tax_rate: float, tip_rate: float) -> float:
    """Return the total bill including tax and tip.

    >>> total_bill(20.0, 0.10, 0.15)
    25.0
    >>> total_bill(10.0, 0.05, 0.10)
    11.5
    >>> total_bill(0.0, 0.20, 0.30)
    0.0
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
