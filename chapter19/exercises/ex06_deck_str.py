"""
Exercise: Here's the `__str__` method from the `Deck` class in Chapter 18.

    def __str__(self) -> str:
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\\n'.join(res)

Write a more concise version of this method with a list comprehension or
generator expression.

To test your code beyond the doctests, create a full deck with
`Deck.make_cards()` and print it — all 52 cards, one per line.
"""


# ---- Working helpers from the chapter's reading (not part of the exercise) ----
# The only part of the exercise is the `__str__` method below.

class Card:
    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit: int, rank: int) -> None:
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'


class Deck:
    def __init__(self, cards: list["Card"]) -> None:
        self.cards = cards

    def __str__(self) -> str:
        """Return a string with one card per line.

        >>> deck = Deck([Card(0, 2), Card(1, 10)])
        >>> print(deck)
        2 of Clubs
        10 of Diamonds
        """
        # YOUR CODE HERE
        return ''

    @staticmethod
    def make_cards() -> list["Card"]:
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
