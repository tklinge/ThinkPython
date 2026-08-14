"""
Exercise: Write a function called rectangle that draws a rectangle
with given side lengths. For example, a rectangle that's 80 units
wide and 40 units tall.

Run this file in VS Code to see your rectangle in a turtle window.
"""
from turtle import forward, left, right, Turtle


def rectangle(width: int, height: int) -> None:
    """Draw a rectangle with the given side lengths.

    width: length of the top and bottom sides
    height: length of the left and right sides
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    turtle = Turtle()
    turtle.speed(0)
    rectangle(80, 40)
    # Keep the window open until clicked
    turtle.screen.exitonclick()
