"""
Exercise: Text generation with bigram keys.

For this exercise, we'll assume that successor_map is a dictionary
that maps from each bigram to the list of words that follow it (the
result of Exercise 2, run on the book).

To generate random text, we'll start by choosing a random key from
successor_map:

    successors = list(successor_map)
    bigram = random.choice(successors)

Now write a loop that generates 50 more words following these steps:

1. In successor_map, look up the list of words that can follow bigram.

2. Choose one of them at random and print it.

3. For the next iteration, make a new bigram that contains the second
   word from bigram and the chosen successor.

For example, if we start with the bigram ('doubted', 'if') and choose
'from' as its successor, the next bigram is ('if', 'from').

If everything is working, you should find that the generated text is
recognizably similar in style to the original, and some phrases make
sense, but the text might wander from one topic to another.

As a bonus exercise, modify your solution to the last two exercises to
use trigrams as keys in successor_map, and see what effect it has on
the results.
"""

import random

# NOTE: successor_map must exist first — run Exercise 2's book loop.
# Then choose a random starting bigram and generate 50 more words:
#
# successors = list(successor_map)
# bigram = random.choice(successors)
#
# YOUR CODE HERE
