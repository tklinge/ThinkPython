"""Money class with operator overloading.

Chapter 16 worked example: a `Money` class that applies the chapter's
special-method pattern to a new domain (a first for the `+` operator
in the reading's own examples). `__init__` stores whole dollars and
cents, `__str__` formats like `$12.34`, `__add__` overloads `+` so two
Money objects can be added directly, a static `from_cents` factory
converts total cents (using `divmod` from Chapter 12), and `is_valid`
documents the invariant that cents stay normalized below 100
(Chapters 12 and 15 for `divmod` and classes).

Run from anywhere:

    python3 examples/money_arithmetic.py
"""


class Money:
    """Represents a dollar amount as whole dollars and cents.

    Attributes:
        dollars: int — whole dollars (nonnegative)
        cents: int — cents (0-99)
    """

    def __init__(self, dollars: int = 0, cents: int = 0) -> None:
        """Initialize a Money object from dollars and cents (normalized).

        >>> m = Money(12, 34)
        >>> m.dollars, m.cents
        (12, 34)
        >>> m2 = Money(1, 150)
        >>> m2.dollars, m2.cents
        (2, 50)
        """
        dollars, cents = divmod(dollars * 100 + cents, 100)
        self.dollars = dollars
        self.cents = cents

    def __str__(self) -> str:
        """Return a string like '$12.34'.

        >>> str(Money(12, 34))
        '$12.34'
        >>> str(Money(0, 5))
        '$0.05'
        """
        return f'${self.dollars}.{self.cents:02d}'

    def __add__(self, other: Money) -> Money:
        """Add two Money objects using the + operator.

        >>> str(Money(9, 95) + Money(1, 5))
        '$11.00'
        """
        assert self.is_valid(), 'self is not a valid Money'
        assert other.is_valid(), 'other is not a valid Money'
        total_cents = ((self.dollars * 100 + self.cents)
                       + (other.dollars * 100 + other.cents))
        return Money.from_cents(total_cents)

    def is_valid(self) -> bool:
        """Check the invariants: nonnegative int dollars, 0 <= cents < 100.

        >>> Money(12, 34).is_valid()
        True
        >>> m = Money(1, 150)
        >>> m.cents = 150
        >>> m.is_valid()
        False
        """
        if not isinstance(self.dollars, int) or not isinstance(self.cents, int):
            return False
        if self.dollars < 0:
            return False
        if self.cents < 0 or self.cents >= 100:
            return False
        return True

    @staticmethod
    def from_cents(total_cents: int) -> Money:
        """Create a Money object from a total number of cents.

        >>> str(Money.from_cents(1195))
        '$11.95'
        >>> str(Money.from_cents(50))
        '$0.50'
        """
        dollars, cents = divmod(total_cents, 100)
        return Money(dollars, cents)


if __name__ == '__main__':
    print('=== Money arithmetic demo ===\n')

    price = Money(9, 99)
    tax = Money.from_cents(84)

    print('--- Construction (via __init__ and the from_cents factory) ---')
    print(f'price = Money(9, 99)      => {price}')
    print(f'tax   = Money.from_cents(84) => {tax}')

    print('\n--- Normalizing out of range ---')
    unnormalized = Money(1, 150)
    print(f'Money(1, 150) => {unnormalized}  (cents rolled into dollars)')

    print('\n--- Operator overloading: __add__ ---')
    total = price + tax
    print(f'price + tax = {total}   (99 + 84 cents carries into dollars)')
    cart = Money(3, 50)
    print(f'cart + price + tax = {cart + price + tax}')

    print('\n--- __str__ (invoked by print and str) ---')
    print(f'print(total):    {total}')
    print(f"str(total):      {str(total)}")

    print('\n--- Invariants: is_valid and assert ---')
    bad_money = Money.from_cents(150)
    bad_money.cents = 150
    print(f'bad_money.cents = 150 -> is_valid() = {bad_money.is_valid()}')
    try:
        price + bad_money
    except AssertionError as err:
        print(f'assert caught the invalid money: {err}')

    print('\n=== Demo complete ===')
