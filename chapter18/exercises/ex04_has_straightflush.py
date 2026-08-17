"""
Exercise: A hand has a straight flush if it contains a set of five
cards that are both a straight and a flush — that is, five cards of
the same suit with consecutive ranks. Write a PokerHand method
called has_straightflush that checks whether a hand has a straight
flush.

Note that it is not enough to check whether a hand has a straight
and a flush: the flush and the straight might use different cards.
"""

from copy import deepcopy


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

    def has_straight(self, n: int = 5) -> bool:
        # Working solution from Exercise 3 — has_straightflush
        # composes it (e.g., by testing each suit's cards).
        counter = self.get_rank_counts()
        aces = counter.get(1, 0) + counter.get(14, 0)
        if aces:
            if 1 not in counter:
                counter[1] = aces
            if 14 not in counter:
                counter[14] = aces
        ranks = sorted(r for r in counter if counter[r] > 0)
        for i in range(len(ranks) - n + 1):
            if all(ranks[i + j] == ranks[i] + j for j in range(1, n)):
                return True
        return False

    def has_straightflush(self) -> bool:
        """Check whether this hand has a straight flush.

        >>> good_hand = PokerHand('good_hand')
        >>> for rank in range(10, 15):
        ...     good_hand.put_card(Card(0, rank))
        >>> good_hand.has_straightflush()
        True
        >>> bad_hand = PokerHand('bad_hand')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     bad_hand.put_card(card)
        >>> bad_hand.has_straightflush()
        False
        >>> straight_and_flush = deepcopy(bad_hand)
        >>> straight_and_flush.put_card(Card(0, 6))
        >>> straight_and_flush.put_card(Card(0, 9))
        >>> straight_and_flush.has_straightflush()
        False
        """
        # YOUR CODE HERE
        return False


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
