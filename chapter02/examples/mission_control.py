"""Mission Control: a tiny launch program that previews Python's ingredients.

This is the worked example for Chapter 2. It is deliberately small and does
one fun thing — a launch sequence — while touching each of the building
blocks the chapter introduces, so you can see what each one *looks like* in
Python before you learn it in depth:

- Basic values: numbers (``int``, ``float``) and text (``str``)
- Basic operations: arithmetic, a comparison, and ``str()``
- Variables: names like ``pilot`` that refer to values
- Conditionals: an ``if`` statement that makes a choice
- Repetition: a ``for`` loop that counts down
- Functions: a named subroutine, ``countdown``, that you can call
- Inputs and outputs: ``input()`` reads, ``print()`` writes

Run it from the chapter folder:

    python3 examples/mission_control.py
"""


def countdown(start: int) -> None:
    """Count down from start to 1, then report liftoff.

    This is *repetition*: the loop body runs once for each number.
    """
    for count in range(start, 0, -1):
        print("T-minus", count, "...")
    print("Liftoff!")


def main() -> None:
    """Run the launch sequence."""

    # Inputs and outputs: data going in and results coming out.
    pilot: str = input("Who is flying today? ")
    destination: str = input("Where are we headed? ")

    # Basic values: a whole number (int), a decimal number (float).
    fuel: int = 75            # gallons of fuel on board
    cost_per_gallon: float = 9.75

    # Basic operations: arithmetic, a comparison, and a transformation.
    total_cost: float = fuel * cost_per_gallon
    enough_fuel: bool = fuel >= 50

    # Conditionals: a choice based on a condition.
    if enough_fuel:
        print("All systems nominal - cleared for launch!")
        # Functions: call the named subroutine we defined above.
        countdown(3)
    else:
        print("Refuel before launch.")

    print("Welcome aboard,", pilot, "bound for", destination + ".")
    print("Fuel cost:", str(total_cost), "dollars.")


if __name__ == "__main__":
    main()
