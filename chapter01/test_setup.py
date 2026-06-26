"""
Test script for verifying Python and turtle library functionality.

This script demonstrates basic turtle graphics to ensure your Python
environment is properly configured and working.
"""

import turtle
import time

def draw_square(t: turtle.Turtle):
    """Draw a square using the given turtle."""
    for _ in range(4):
        t.forward(100)
        t.right(90)

def draw_spiral(t: turtle.Turtle):
    """Draw a colorful spiral using the given turtle."""
    for i in range(100):
        t.forward(i * 5)
        t.left(89)

if __name__ == "__main__":
    print("Python Turtle Test Script")
    print("=" * 40)
    print("This script tests your Python environment and turtle library.")
    print("\nChoose a test to run:")
    print("1. Square drawing")
    print("2. Spiral drawing")
    print("3. Both tests")
    print("\nNote: Turtle graphics require a GUI window.")
    print("If you're using a remote server or headless environment,")
    print("these tests may not work properly.")
    print("=" * 40)

    choice = input("\nEnter your choice (1, 2, or 3): ")

    window = turtle.Screen()
    window.title("Python Turtle Test")
    window.bgcolor("lightblue")

    tiptup = turtle.Turtle()
    tiptup.shape("turtle")
    tiptup.color("black")
    tiptup.speed(1)

    if choice == "1":
        draw_square(tiptup)
    elif choice == "2":
        draw_spiral(tiptup)
    elif choice == "3":
        draw_square(tiptup)
        time.sleep(1)
        draw_spiral(tiptup)
    else:
        print("Invalid choice. Running default square test.")
        draw_square(tiptup)
    
    window.mainloop()
