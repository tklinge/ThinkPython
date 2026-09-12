"""Merch stand: scale the evening's supplies to the expected crowd.

Chapter 4 worked example combining earlier material: ``input()`` and
``int()`` from Chapter 3, arithmetic and string repetition from
Chapter 2, and function definitions and calls from Chapter 4. One small
function prints a single supply line, and ``run_stand`` calls it three
times with different named constants — change the rates in one place
and the whole order updates.
"""

# How many of each item to stock per 100 expected fans.
T_SHIRTS_PER_100 = 40
POSTERS_PER_100 = 25
STICKERS_PER_100 = 100


def order_item(name: str, per_100: int, fans: int) -> None:
    """Print one supply line, scaled to the expected crowd.

    >>> order_item("T-shirts", 40, 300)
    120 T-shirts
    """
    amount = per_100 * fans // 100
    print(str(amount) + " " + name)


def run_stand(fans: int) -> None:
    """Print the full merch order scaled to fans."""
    print("Merch stand, expecting " + str(fans) + " fans")
    print("-" * 30)
    order_item("T-shirts", T_SHIRTS_PER_100, fans)
    order_item("posters", POSTERS_PER_100, fans)
    order_item("stickers", STICKERS_PER_100, fans)


if __name__ == "__main__":
    print("Merch Stand")
    answer = input("How many fans do you expect? ")
    fans = int(answer)
    run_stand(fans)
