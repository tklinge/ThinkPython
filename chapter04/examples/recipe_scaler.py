"""Scale a fixed recipe to any number of servings.

Chapter 4 worked example combining earlier material: input() and
int() from Chapter 3, arithmetic and string repetition from
Chapter 2, and function definitions and calls from Chapter 4.
"""

BASE_SERVINGS = 2


def print_ingredient(name: str, amount: float, factor: float) -> None:
    """Print one recipe line, scaled by factor.

    >>> print_ingredient("flour", 2.0, 3.0)
    6.0 cups of flour
    """
    scaled = amount * factor
    print(str(scaled) + " cups of " + name)


def print_recipe(servings: int) -> None:
    """Print the base recipe (which serves 2) scaled to servings."""
    factor = servings / BASE_SERVINGS
    print("Recipe, scaled to " + str(servings) + " servings")
    print("-" * 26)
    print_ingredient("flour", 2.0, factor)
    print_ingredient("sugar", 1.0, factor)
    print_ingredient("butter", 0.5, factor)


if __name__ == "__main__":
    print("Recipe Scaler")
    prompt = "How many servings? "
    answer = input(prompt)
    servings = int(answer)
    print_recipe(servings)
