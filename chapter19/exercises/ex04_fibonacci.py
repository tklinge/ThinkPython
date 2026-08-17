"""
Exercise: Here's the function from Chapter 11 that computes Fibonacci
numbers:

    def fibonacci(n: int) -> int:
        if n == 0:
            return 0

        if n == 1:
            return 1

        return fibonacci(n-1) + fibonacci(n-2)

Write a version of this function with a single return statement that
uses two conditional expressions, one nested inside the other.
"""


def fibonacci(n: int) -> int:
    """Compute the nth Fibonacci number with a single return statement.

    >>> fibonacci(0)
    0
    >>> fibonacci(1)
    1
    >>> fibonacci(10)
    55
    >>> fibonacci(20)
    6765
    """
    # YOUR CODE HERE
    return 0


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
