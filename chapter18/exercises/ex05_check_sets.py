"""
Exercise: A poker hand has a pair if it contains two or more cards
with the same rank.

First, write a general-purpose method called check_sets that checks
whether a hand contains sets of cards with specific sizes. It takes
a variable number of arguments (using *need_list) that specify the
sizes of sets to look for: check_sets(2) checks for at least one
pair; check_sets(3, 2) checks for three-of-a-kind and a pair. You'll
need to figure out how to use get_rank_counts to implement this.

Then has_pair is already written below — it composes check_sets.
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

    def check_sets(self, *need_list: int) -> bool:
        """Check if the hand has sets of sizes specified in
        need_list.

        For example, check_sets(2) checks for at least one pair.
        check_sets(3, 2) checks for three-of-a-kind and a pair.

        >>> pair = PokerHand('pair')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     pair.put_card(card)
        >>> pair.put_card(Card(1, 2))
        >>> pair.has_pair()
        True
        >>> bad_hand = PokerHand('bad_hand')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     bad_hand.put_card(card)
        >>> bad_hand.has_pair()
        False
        >>> good_hand = PokerHand('good_hand')
        >>> for rank in range(10, 15):
        ...     good_hand.put_card(Card(0, rank))
        >>> good_hand.has_pair()
        False
        """
        # YOUR CODE HERE
        return True

    def has_pair(self) -> bool:
        """Check whether this hand contains a pair.

        Working code from the reading — it composes check_sets.
        """
        return self.check_sets(2)


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
