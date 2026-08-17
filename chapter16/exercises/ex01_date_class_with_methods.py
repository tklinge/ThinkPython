"""
Exercise: In the previous chapter, a series of exercises asked you to
write a Date class and several functions that work with Date objects.
Now let's practice rewriting those functions as methods.

1. Write a definition for a Date class that represents a date — that
   is, a year, month, and day of the month.

2. Write an __init__ method that takes year, month, and day as
   parameters and assigns the parameters to attributes. Create an
   object that represents June 22, 1933.

3. Write a __str__ method that uses an f-string to format the
   attributes and returns the result. If you test it with the Date you
   created, the result should be 1933-06-22.

4. Write a method called is_after that takes two Date objects and
   returns True if the first comes after the second. Create a second
   object that represents September 17, 1933, and check whether it
   comes after the first object.

Hint: You might find it useful to write a method called to_tuple that
returns a tuple that contains the attributes of a Date object in
year-month-day order.

You can use these examples to test your solution:

>>> birthday1 = Date(1933, 6, 22)
>>> print(birthday1)
1933-06-22
>>> birthday2 = Date(1933, 9, 17)
>>> birthday1.is_after(birthday2)
False
>>> birthday2.is_after(birthday1)
True
"""


class Date:
    """Represents a year, month, and day."""
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
