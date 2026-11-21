"""Pizza party planner: turn a headcount into a shopping list.

Chapter 3 worked example. You've just learned values, expressions,
variables, and statements — this is what they look like in a real
program. The script:

- names every reusable number as an upper-snake_case constant,
- reads two values with ``input()`` (one string, one ``int()`` conversion),
- evaluates shopping-list expressions with ``*`` and the round-up trick
  of ``//`` integer division, and
- prints a report using string concatenation and multi-argument ``print``.

Run it from the chapter folder:

    python3 examples/pizza_party_planner.py

The work happens in ``main()``, which runs only when you run this file —
the same shape as Chapter 2's ``mission_control.py``. Keeping the ``input()``
calls inside ``main()`` means the file can also be imported (or opened by
your coding assistant) without it stopping to ask you questions.
"""

# The party recipe: named constants for every reusable number.
GUESTS_PER_PIZZA = 3
SLICES_PER_PIZZA = 8
TOPPINGS_PER_PIZZA = 2
DRINKS_PER_GUEST = 2
NAPKINS_PER_GUEST = 4


def main() -> None:
    """Ask for the party details and print the shopping list."""

    # input() always returns a string; convert before doing arithmetic.
    party_name = input("What should we call the party? ")
    guests_text = input("How many guests are coming? ")
    guests = int(guests_text)

    # A remainder still gets its own pizza: add GUESTS_PER_PIZZA - 1
    # before dividing, so 10 guests order 4 pizzas, not 3.
    pizzas = (guests + GUESTS_PER_PIZZA - 1) // GUESTS_PER_PIZZA
    slices = pizzas * SLICES_PER_PIZZA
    toppings = pizzas * TOPPINGS_PER_PIZZA
    drinks = guests * DRINKS_PER_GUEST
    napkins = guests * NAPKINS_PER_GUEST

    # Print the shopping-list report.
    print("Pizza party planner")
    print("=" * 20)
    print("Party: " + party_name)
    print("Guests:", guests)
    print()
    print("Shopping list:")
    print("  Pizzas:", pizzas)
    print("  Slices:", slices)
    print("  Toppings:", toppings, "cups")
    print("  Drinks:", drinks)
    print("  Napkins:", napkins)


if __name__ == "__main__":
    main()
