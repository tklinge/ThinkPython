"""Pure vs. impure functions on a custom type.

Chapter 15 worked example: a small `Ticket` class with a pair of
functions over it — `scale_prices` (pure: builds and returns a new
Ticket, never modifies its parameter) and `apply_fee` (impure: modifies
the ticket in place and returns None). Running the demo shows the
difference in what happens to the original object.

Run from anywhere:

    python3 examples/pure_vs_impure.py
"""


class Ticket:
    """Represents a concert ticket.

    Attributes:
        seat: str — seat label
        price: float — price in dollars
    """


def make_ticket(seat: str, price: float) -> Ticket:
    """Create and return a Ticket with the given seat and price.

    >>> t = make_ticket('A1', 42.5)
    >>> t.seat, t.price
    ('A1', 42.5)
    """
    ticket = Ticket()
    ticket.seat = seat
    ticket.price = price
    return ticket


def scale_prices(ticket: Ticket, factor: float) -> Ticket:
    """Return a new ticket whose price is `factor` times the original (pure).

    >>> t = make_ticket('A1', 42.5)
    >>> discounted = scale_prices(t, 0.8)
    >>> discounted.price
    34.0
    >>> t.price
    42.5
    """
    result = make_ticket(ticket.seat, ticket.price * factor)
    return result


def apply_fee(ticket: Ticket, fee: float) -> None:
    """Add a fee to the ticket's price in place (impure).

    >>> t = make_ticket('A1', 42.5)
    >>> apply_fee(t, 5.0)
    >>> t.price
    47.5
    """
    ticket.price += fee


if __name__ == '__main__':
    ticket = make_ticket('A1', 42.5)
    print(f'ticket: {ticket.seat}, price={ticket.price}\n')

    print('--- Pure: scale_prices (factor 0.8) ---')
    discounted = scale_prices(ticket, 0.8)
    print(f'discounted: {discounted.seat}, price={discounted.price}')
    print(f'ticket (unchanged): price={ticket.price}')

    print('\n--- Impure: apply_fee (fee 5.00) ---')
    apply_fee(ticket, 5.0)
    print(f'ticket (modified): price={ticket.price}')
