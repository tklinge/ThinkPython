"""Order form: namedtuple records and packed keyword arguments.

Chapter 19 worked example. The escape-room builder's other half is
paperwork, and paperwork is what namedtuples are for: a `Prop` is a
sku, a name and a price, and it wants no class, no `__init__`, no
mutability -- just a record with named fields and a useful repr. An
`Order` is a record that holds a list of them.

The `**options` parameter is the second idea: a function that takes an
open-ended set of *named* optional settings -- `discount=25.0`,
`tax_rate=0.08` -- collects them as a dictionary, and reads them with
`get` and a default. The caller gets to say which ones matter, in any
order, by name.

Run from anywhere:

    python3 examples/order_form.py
"""

from collections import namedtuple

Prop = namedtuple('Prop', ['sku', 'name', 'price'])
Order = namedtuple('Order', ['shop', 'items', 'subtotal', 'total'])


def make_prop(sku: str, name: str, price: float) -> Prop:
    """Create a Prop, rejecting negative prices.

    A namedtuple will hold anything you put in it -- it is a record, not a
    guardian -- so validation happens in the factory that builds one.

    >>> make_prop('P-1', 'Brass key', 12.5)
    Prop(sku='P-1', name='Brass key', price=12.5)
    >>> make_prop('P-2', 'Refund', -5.0)
    Traceback (most recent call last):
    ValueError: price must be >= 0, got -5.0
    """
    if price < 0:
        raise ValueError(f'price must be >= 0, got {price}')
    return Prop(sku, name, price)


def make_order(shop: str, props: list[Prop], **options: float) -> Order:
    """Build an Order from props, packing options as keyword arguments.

    Recognized options (all optional, applied in this order):
        discount: a flat amount subtracted from the subtotal
        tax_rate: a fraction (e.g. 0.08) applied after the discount

    >>> props = [make_prop('P-1', 'Brass key', 12.5), make_prop('P-2', 'Lens', 7.5)]
    >>> order = make_order('Room 7', props, tax_rate=0.1)
    >>> order.subtotal, order.total
    (20.0, 22.0)
    >>> make_order('Room 7', props).total
    20.0
    """
    subtotal = sum(prop.price for prop in props)
    discount = options.get('discount', 0.0)
    tax_rate = options.get('tax_rate', 0.0)
    if discount > subtotal:
        raise ValueError(f'discount {discount} exceeds subtotal {subtotal}')
    after_discount = subtotal - discount
    total = after_discount + after_discount * tax_rate
    return Order(shop, list(props), subtotal, total)


def render_order(order: Order) -> str:
    """Return a human-readable summary of an order.

    >>> print(render_order(make_order('Room 7', [make_prop('P-1', 'Brass key', 12.5)])))
    Order for Room 7
    <BLANKLINE>
      P-1      Brass key            $   12.50
    <BLANKLINE>
      subtotal: $12.50
      total:    $12.50 (no discount or tax)
    """
    lines = [f'Order for {order.shop}', '']
    for prop in order.items:
        lines.append(f'  {prop.sku:8} {prop.name:<20} ${prop.price:8.2f}')
    note = ' (no discount or tax)' if order.total == order.subtotal \
        else ' (discount/tax applied)'
    lines += ['', f'  subtotal: ${order.subtotal:.2f}',
              f'  total:    ${order.total:.2f}{note}']
    return '\n'.join(lines)


if __name__ == '__main__':
    key = make_prop('P-100', 'Brass key, locked', 24.00)
    lens = make_prop('P-200', 'Magnifying lens', 18.50)
    panel = make_prop('P-300', 'Letter tile panel', 96.00)

    plain = make_order('Room 7', [key, lens])
    print(render_order(plain))
    print()

    fitted = make_order('Room 12', [key, lens, panel],
                        discount=50.0, tax_rate=0.08)
    print(render_order(fitted))
    print()

    try:
        make_prop('P-000', 'Refund', -5.0)
    except ValueError as err:
        print(f'ValueError (expected): {err}')

    print('\nThe order is a record: immutable, named fields, and a repr that')
    print('prints itself -- which is the whole reason to reach for namedtuple.')
