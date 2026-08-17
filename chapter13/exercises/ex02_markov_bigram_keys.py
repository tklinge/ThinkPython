"""
Exercise: Now let's implement Markov chain text analysis with a
mapping from each bigram to a list of possible successors.

Starting with add_bigram (from the reading), write a function called
add_trigram that takes a list of three words and either adds or
updates an item in successor_map, using the first two words as the
key and the third word as a possible successor.

If you test with the lyrics of "Eric, the Half a Bee" (the song in
the reading), the predecessor ('half', 'a') should map to a list with
the single element 'bee'.
"""

# Module-level state, like the chapter's successor_map.
successor_map: dict[tuple[str, str], list[str]] = {}


def add_trigram(trigram: list[str]) -> None:
    """Add trigram[0:2] as a key in successor_map, mapping to a list
    that includes trigram[2].

    >>> successor_map.clear()
    >>> add_trigram(['half', 'a', 'bee'])
    >>> successor_map
    {('half', 'a'): ['bee']}
    >>> add_trigram(['half', 'a', 'bee'])
    >>> successor_map
    {('half', 'a'): ['bee', 'bee']}
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
