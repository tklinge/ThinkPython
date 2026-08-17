"""
Exercise: The following is a function that computes the binomial
coefficient recursively.

    def binomial_coeff(n: int, k: int) -> int:
        if k == 0:
            return 1

        if n == 0:
            return 0

        return binomial_coeff(n-1, k) + binomial_coeff(n-1, k-1)

Rewrite the body of the function using nested conditional expressions.

This function is not very efficient because it ends up computing the same
values over and over. Make it more efficient by memoizing it, as described
in Chapter 11.
"""


def binomial_coeff(n: int, k: int) -> int:
    """Compute the binomial coefficient "n choose k".

    n: number of trials
    k: number of successes

    returns: int

    >>> binomial_coeff(10, 4)
    210
    >>> binomial_coeff(5, 0)
    1
    >>> binomial_coeff(0, 1)
    0
    >>> binomial_coeff(6, 3)
    20
    """
    # YOUR CODE HERE
    return 0


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
