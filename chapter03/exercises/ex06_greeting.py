"""
Exercise: Write a function called make_greeting that takes a name (a string)
and returns the string "Hello, <name>!" (note the comma and the exclamation
mark).

For example, make_greeting("Ada") is "Hello, Ada!".

The next chapter teaches functions — for now, treat the function as a
machine you fill in: it takes the inputs on the left, returns the result
on the right.
"""


def make_greeting(name: str) -> str:
    """Return a greeting string for the given name.

    >>> make_greeting("Ada")
    'Hello, Ada!'
    >>> make_greeting("Grace")
    'Hello, Grace!'
    """
    # YOUR CODE HERE
    pass


if __name__ == "__main__":
    import doctest
    doctest.testmod(verbose=True)
