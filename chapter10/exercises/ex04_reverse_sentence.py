"""
Exercise: Reverse a sentence.

Write a function called reverse_sentence that takes as an argument a
string that contains any number of words separated by spaces. It
should return a new string that contains the same words in reverse
order.

For example, if the argument is "Reverse this sentence", the result
should be "Sentence this reverse".

Hint: You can use the `capitalize` and `lower` methods to capitalize
the first word and convert the other words to lowercase.
"""


def reverse_sentence(input_string: str) -> str:
    '''Reverse the words in a string and capitalize the first.

    >>> reverse_sentence('Reverse this sentence')
    'Sentence this reverse'

    >>> reverse_sentence('Python')
    'Python'

    >>> reverse_sentence('')
    ''

    >>> reverse_sentence('One for all and all for one')
    'One for all and all for one'
    '''
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
