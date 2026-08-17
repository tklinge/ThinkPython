"""
Exercise: Write a method called has_flush that checks whether a hand
has a "flush" — that is, whether it contains at least five cards of
the same suit.

The PokerHand class below provides two working helpers from the
reading: get_suit_counts and get_rank_counts.
"""


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

class Card:
    """Represents a standard playing card."""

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

    def take_card(self) -> "Card":
        return self.cards.pop()

    def put_card(self, card: "Card") -> None:
        self.cards.append(card)


class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards = []


class PokerHand(Hand):
    """Represents a poker hand."""

    def get_suit_counts(self) -> dict[int, int]:
        # Working helper from the reading.
        counter = {}
        for card in self.cards:
            key = card.suit
            counter[key] = counter.get(key, 0) + 1
        return counter

    def get_rank_counts(self) -> dict[int, int]:
        # Working helper from the reading.
        counter = {}
        for card in self.cards:
            key = card.rank
            counter[key] = counter.get(key, 0) + 1
        return counter

    def has_flush(self) -> bool:
        """Check whether this hand has a flush — that is, at least
        five cards of the same suit.

        >>> good_hand = PokerHand('good_hand')
        >>> suit = 0
        >>> for rank in range(10, 15):
        ...     good_hand.put_card(Card(suit, rank))
        >>> good_hand.has_flush()
        True
        >>> bad_hand = PokerHand('bad_hand')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     bad_hand.put_card(card)
        >>> bad_hand.has_flush()
        False
        """
        # YOUR CODE HERE
        return False


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
