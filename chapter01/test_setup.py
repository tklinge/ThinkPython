"""
Test script for verifying Python and turtle library functionality.

This script demonstrates basic turtle graphics to ensure your Python
environment is properly configured and working.
"""

import turtle

def draw_square(t: turtle.Turtle) -> None:
    """Draw a square using the given turtle."""
    for _ in range(4):
        t.forward(100)
        t.right(90)

if __name__ == "__main__":
    print("Python Turtle Test Script")
    print("=" * 40)
    print("This script tests your Python environment and turtle library.")
    print("You should see a window appear, a turtle draw a square, and then close.")

    window = turtle.Screen()
    window.title("Python Turtle Test")
    window.bgcolor("lightblue")

    tiptup = turtle.Turtle()
    tiptup.shape("turtle")
    tiptup.color("black")
    tiptup.speed(1)

    draw_square(tiptup)
    