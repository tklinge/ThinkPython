"""
Exercise: Write a function called celsius_to_fahrenheit that takes a
temperature in degrees Celsius (a float) and returns the equivalent
temperature in degrees Fahrenheit (a float).

The conversion is: Fahrenheit = Celsius * 9 / 5 + 32.

For example, celsius_to_fahrenheit(0) is 32.0.

The next chapter teaches functions — for now, treat the function as a
machine you fill in: it takes the inputs on the left, returns the result
on the right.
"""


def celsius_to_fahrenheit(celsius: float) -> float:
    """Convert a Celsius temperature to Fahrenheit.

    >>> celsius_to_fahrenheit(0)
    32.0
    >>> celsius_to_fahrenheit(100)
    212.0
    >>> celsius_to_fahrenheit(37)
    98.6
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
