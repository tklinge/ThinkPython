"""Invoice builder: namedtuples and packed keyword arguments.

Chapter 19 worked example: `Product` and `Invoice` as namedtuples
(immutable, lightweight data records), a builder that packs optional
settings with `**kwargs`, a factory that validates input, and a summary
renderer.

Run from anywhere:

    python3 examples/invoice_builder.py
"""

from collections import namedtuple

Product = namedtuple('Product', ['sku', 'name', 'price'])
Invoice = namedtuple('Invoice', ['customer', 'items', 'subtotal', 'total'])


def make_product(sku: str, name: str, price: float) -> Product:
    """Create a Product, rejecting negative prices."""
    if price < 0:
        raise ValueError(f'price must be >= 0, got {price}')
    return Product(sku, name, price)


def make_invoice(customer: str, products: list[Product], **options: float) -> Invoice:
    """Build an Invoice from products, packing options as keyword arguments.

    Recognized options (all optional, applied in this order):
        discount: a flat amount subtracted from the subtotal
        tax_rate: a fraction (e.g. 0.08) applied after the discount
    """
    subtotal = sum(product.price for product in products)
    discount = options.get('discount', 0.0)
    tax_rate = options.get('tax_rate', 0.0)
    if discount > subtotal:
        raise ValueError(f'discount {discount} exceeds subtotal {subtotal}')
    after_discount = subtotal - discount
    total = after_discount + after_discount * tax_rate
    return Invoice(customer, list(products), subtotal, total)


def render_invoice(invoice: Invoice) -> str:
    """Return a human-readable summary of an invoice."""
    lines = [f'Invoice for {invoice.customer}', '']
    for product in invoice.items:
        lines.append(f'  {product.sku:8} {product.name:<20} ${product.price:8.2f}')
    note = ' (no discount or tax)' if invoice.total == invoice.subtotal \
        else ' (discount/tax applied)'
    lines += ['', f'  subtotal: ${invoice.subtotal:.2f}',
              f'  total:    ${invoice.total:.2f}{note}']
    return '\n'.join(lines)


if __name__ == '__main__':
    desk = make_product('D-100', 'Standing desk', 499.00)
    lamp = make_product('L-200', 'Desk lamp', 39.50)
    chair = make_product('C-300', 'Task chair', 249.99)

    plain = make_invoice('Ada Lovelace', [desk, lamp])
    print(render_invoice(plain))
    print()

    taxed = make_invoice('Alan Turing', [desk, lamp, chair],
                         discount=50.0, tax_rate=0.08)
    print(render_invoice(taxed))
    print()

    try:
        make_product('X-000', 'Refund', -5.0)
    except ValueError as err:
        print(f'ValueError (expected): {err}')
