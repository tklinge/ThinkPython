"""Till totals: a `Money` type that knows how to add itself.

Chapter 16 worked example, and the chapter's idea applied to a new type
rather than to the reading's own `Time`: **operator overloading**. `+` does
not know what a `Money` is -- until the class tells it, by defining
``__add__``. The bakery's till is the place to see that work, because the
arithmetic there has an invariant nobody wants broken: cents are always
0-99, and a till that prints `$1.150` has lied to a customer.

The chapter's moves, applied to money:

- ``__init__`` with defaults, normalizing on the way in (150 cents becomes
  $2.50, so the invariant holds from birth).
- ``__str__`` -- what ``print`` shows: ``$12.34``, two decimal places.
- ``__add__`` -- so ``price + tax`` means something, and returns a *new*
  Money rather than editing either of its operands.
- ``from_cents`` -- a ``@staticmethod`` factory, with ``divmod`` from
  Chapter 12 doing the split.
- ``is_valid`` + ``assert`` -- the invariant, checked at the top of
  ``__add__`` so a broken amount is caught where it is noticed.

Run from anywhere:

    python3 examples/till_totals.py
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

        Pure, like the Chapter 15 pure functions: the operands are
        untouched and a third object comes back, which is why
        ``cart + price + tax`` chains.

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

        Called on the class: ``Money.from_cents(1195)``.

        >>> str(Money.from_cents(1195))
        '$11.95'
        >>> str(Money.from_cents(50))
        '$0.50'
        """
        dollars, cents = divmod(total_cents, 100)
        return Money(dollars, cents)


if __name__ == '__main__':
    print('=== The till ===\n')

    loaf = Money(4, 50)
    butter = Money(3, 25)
    tax = Money.from_cents(64)

    print('--- Construction (via __init__ and the from_cents factory) ---')
    print(f'loaf   = Money(4, 50)        => {loaf}')
    print(f'butter = Money(3, 25)        => {butter}')
    print(f'tax    = Money.from_cents(64) => {tax}')

    print('\n--- Normalizing out of range ---')
    miskeyed = Money(1, 150)
    print(f'Money(1, 150) => {miskeyed}  (cents rolled into dollars)')

    print('\n--- Operator overloading: __add__ makes + mean something ---')
    total = loaf + butter
    print(f'loaf + butter = {total}')
    print(f'loaf + butter + tax = {loaf + butter + tax}'
          '   (139 cents carry into the dollars)')

    print('\n--- __str__ is what print asks for ---')
    print(f'print(total):    {total}')
    print(f"str(total):      {str(total)}")

    print('\n--- Invariants: is_valid and assert ---')
    bad_amount = Money.from_cents(150)
    bad_amount.cents = 150
    print(f'amount with cents=150 -> is_valid() = {bad_amount.is_valid()}')
    try:
        loaf + bad_amount
    except AssertionError as err:
        print(f'assert caught the invalid amount: {err}')
    print('\nThe till refuses to add a number it cannot trust, and says which')
    print('side was bad -- which is the whole argument for invariants.')
