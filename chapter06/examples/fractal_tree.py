"""Draw a recursive fractal tree with the turtle module.

Chapter 6 worked example — the "oh, that's cool" payoff of recursion.
One tiny rule (go forward, branch left and right with shorter copies of
yourself) repeated by the function calling itself produces a whole
tree. It stops when a branch gets short enough — the base case.

This file is also the reference for Exercise 4, so its ``draw`` function
is intentionally kept simple; try tweaking ``angle`` and ``factor`` and
see what happens.

Run this file in VS Code to see the turtle draw the tree.
Close the turtle window when done.
"""
from turtle import back, forward, left, right, Turtle


def draw(length: float) -> None:
    """Draw a recursive fractal branch.

    At each level, the turtle moves forward, then branches left and
    right with shorter copies of itself, until the branch length is
    small enough (the base case: length <= 5).
    """
    angle = 50
    factor = 0.6

    if length > 5:
        forward(length)
        left(angle)
        draw(factor * length)
        right(2 * angle)
        draw(factor * length)
        left(angle)
        back(length)


def main() -> None:
    """Set up the turtle window and draw the tree from below."""
    t = Turtle()
    t.speed(0)  # 0 = fastest drawing

    # Move turtle to the bottom so the tree grows upward
    t.penup()
    t.goto(0, -150)
    t.pendown()
    t.left(90)

    draw(100)

    # Keep window open until clicked
    t.screen.exitonclick()


if __name__ == "__main__":
    main()
