"""A number-guessing game with a fixed number of tries.

Chapter 6 worked example: chained conditionals, boolean expressions,
keyboard input with int() conversion, and a top-level for loop. The
program gives "too low" / "too high" feedback after each of six tries,
then reports whether the player won.

Run this file in VS Code and play along in the terminal.
"""

TARGET = 7   # the secret number
TRIES = 6    # how many guesses the player gets


def give_feedback(guess: int, target: int) -> None:
    """Print feedback for a wrong guess, using a chained conditional."""
    if guess < target:
        print("Too low!")
    elif guess > target:
        print("Too high!")


def main() -> None:
    """Play the guessing game with a fixed number of tries."""
    print("I'm thinking of a number between 1 and 20.")
    print("You have", TRIES, "tries. Can you find it?")

    won = False
    for i in range(1, TRIES + 1):
        # Once the number is guessed, the remaining tries are skipped
        if not won:
            guess = int(input("Try " + str(i) + ": "))
            if guess == TARGET:
                won = True
                print("Correct! You found it on try " + str(i) + ".")
            else:
                give_feedback(guess, TARGET)

    if won:
        print("You won!")
    else:
        print("Out of tries. The number was " + str(TARGET) + ".")


if __name__ == "__main__":
    main()
