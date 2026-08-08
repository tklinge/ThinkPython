"""Demonstrate all Chapter 4 concepts in one runnable script.

See the "Code Exploration" section in reading-04-functions.md.
"""

import math


# Test basic function definition and calling
def greet(name: str) -> None:
    """Greet someone by name."""
    print(f"Hello, {name}!")


# Test parameter assignment and return type annotation
def square(x: float) -> float:
    """Return the square of x."""
    return x * x


# Test function calling another function
def double_and_print(x: float) -> None:
    """Double x and print the result."""
    result = square(x)
    print(f"The square of {x} is {result}")


# Test for loop
def count_down(n: int) -> None:
    """Count down from n to 1."""
    for i in range(n, 0, -1):
        print(i)


# Test local variables and fruitful function
def add_and_print(a: float, b: float) -> float:
    """Add a and b, then print the result."""
    result = a + b
    print(f"The sum of {a} and {b} is {result}")
    return result


# Test with Monty Python references
def spam_song() -> None:
    """Print the first two lines of the Spam Song."""
    spam = 'Spam, '
    print(spam * 4)
    print(spam * 4)


# Test type conversion
def test_type_conversion() -> None:
    """Test int, float, and str conversion functions."""
    print("=== Type Conversion Tests ===\n")

    # Test int conversion
    print(f"int('32') = {int('32')}")
    print(f"int(3.99999) = {int(3.99999)}")
    print(f"int(-2.3) = {int(-2.3)}")

    # Test float conversion
    print(f"float(32) = {float(32)}")
    print(f"float('3.14159') = {float('3.14159')}")

    # Test str conversion
    print(f"str(32) = {str(32)}")
    print(f"str(3.14159) = {str(3.14159)}")
    print()


# Test fruitful vs void functions
def test_fruitful_void() -> None:
    """Test fruitful and void functions."""
    print("=== Fruitful vs Void Tests ===\n")

    # Fruitful function
    result = math.sqrt(25)
    print(f"math.sqrt(25) = {result}")

    # Void function
    print_result = print("Hello, World!")
    print(f"print_result = {print_result}")

    print()


# Test input function (interactive)
def test_input() -> None:
    """Test the input function."""
    print("=== Input Function Test ===\n")
    try:
        name = input("What is your name? ")
        print(f"Hello, {name}!")
    except EOFError:
        print("\nInput test completed.")
    print()


# Test floor division and modulus
def test_floor_modulus() -> None:
    """Test floor division and modulus operators."""
    print("=== Floor Division and Modulus Tests ===\n")

    # Positive numbers
    print(f"5 // 3 = {5 // 3}")
    print(f"5 % 3 = {5 % 3}")
    print(f"10 // 2 = {10 // 2}")
    print(f"10 % 2 = {10 % 2}")

    # Negative numbers
    print(f"-3 // 2 = {-3 // 2}")
    print(f"-3 % 2 = {-3 % 2}")
    print(f"3 // -2 = {3 // -2}")
    print(f"3 % -2 = {3 % -2}")

    # Extract digits
    print(f"123 % 10 = {123 % 10} (last digit)")
    print(f"123 % 100 = {123 % 100} (last two digits)")
    print()


# Test round function
def test_round() -> None:
    """Test the round function."""
    print("=== Round Function Tests ===\n")

    print(f"round(5.7) = {round(5.7)}")
    print(f"round(5) = {round(5)}")
    print(f"round(5.0) = {round(5.0)}")
    print(f"round(-13.9) = {round(-13.9)}")
    print(f"round(7.91227, 2) = {round(7.91227, 2)}")
    print(f"round(7.91227, 3) = {round(7.91227, 3)}")
    print(f"round(math.pi, 2) = {round(math.pi, 2)}")
    print()


# Main test section
if __name__ == '__main__':
    print("=== Function Tests ===\n")

    # Test greet
    greet("World")
    print()

    # Test square
    print(f"Square of 5: {square(5)}")
    print()

    # Test double_and_print
    double_and_print(5)
    print()

    # Test count_down
    print("Counting down:")
    count_down(5)
    print()

    # Test add_and_print
    add_and_print(3, 4)
    print()

    # Test spam_song
    print("Spam Song:")
    spam_song()
    print()

    # Run additional tests
    test_type_conversion()
    test_fruitful_void()
    test_floor_modulus()
    test_round()
    test_input()
