"""
Exercise: Write a function that counts the number of times each
trigram (sequence of three words) appears.

If you test your function with the text of *Dr. Jekyll and Mr. Hyde*
(dr_jekyll.txt, which you created earlier in this chapter), you
should find that the most common trigram is "said the lawyer".

Hint: Write a function called count_trigram that is similar to
count_bigram. Then write a function called process_word_trigram that
is similar to process_word_bigram (but its window holds three words).

The reading provides the loop that feeds words into
process_word_trigram and the print_most_common capstone.
"""

# Module-level state, like the chapter's bigram_counter and window.
trigram_counter: dict[tuple[str, str, str], int] = {}
window: list[str] = []


def count_trigram(trigram: list[str]) -> None:
    """Add one occurrence of the trigram to trigram_counter.

    >>> trigram_counter.clear()
    >>> count_trigram(['a', 'b', 'c'])
    >>> trigram_counter
    {('a', 'b', 'c'): 1}
    >>> count_trigram(['a', 'b', 'c'])
    >>> trigram_counter
    {('a', 'b', 'c'): 2}
    """
    # YOUR CODE HERE
    pass


def process_word_trigram(word: str) -> None:
    """Add a word to the sliding window and count each new trigram.

    >>> trigram_counter.clear()
    >>> window.clear()
    >>> process_word_trigram('a')
    >>> process_word_trigram('b')
    >>> process_word_trigram('c')
    >>> trigram_counter
    {('a', 'b', 'c'): 1}
    >>> process_word_trigram('d')
    >>> trigram_counter
    {('a', 'b', 'c'): 1, ('b', 'c', 'd'): 1}
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
