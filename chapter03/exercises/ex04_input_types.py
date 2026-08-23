"""
Exercise (bug hunt): Find the bug — run it, predict the output, then locate
the one-line fix.

This script asks for two numbers and prints their sum, but the result it
prints is not a numeric sum. Run it, enter two numbers, predict what happens,
then find the single line that is wrong and fix it.
"""

x = input("Please enter a number to be stored in x: ")
y = input("Please enter a number to be stored in y: ")
print("The sum of the numbers is ", x + y)
