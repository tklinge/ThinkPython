"""A number-guessing game with a fixed number of tries.

Chapter 6 worked example. Can you out-guess the computer? The secret
number is fixed at ``TARGET`` (this chapter hasn't met the ``random``
module yet — see Chapter 13), so the game is learnable: study the
"too low" / "too high" feedback and narrow it down.

The program is built from this chapter's conditionals: a chained
conditional for the feedback, a boolean ``won`` flag that gates the
loop, and ``input()`` with ``int()`` conversion.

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
