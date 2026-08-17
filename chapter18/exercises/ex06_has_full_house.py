"""
Exercise: A hand has a full house if it contains three cards of one
rank and two cards of another rank. Write a PokerHand method called
has_full_house that checks whether a hand has a full house.

A working check_sets (from Exercise 5) is included below — a full
house is a set of three and a set of two.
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
        # Working solution from Exercise 5.
        rank_counts = self.get_rank_counts()
        counts = sorted(rank_counts.values(), reverse=True)
        for need in need_list:
            found = False
            for count in counts:
                if count >= need:
                    found = True
                    counts.remove(count)
                    break
            if not found:
                return False
        return True

    def has_full_house(self) -> bool:
        """Check whether this hand has a full house.

        >>> bad_hand = PokerHand('bad_hand')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     bad_hand.put_card(card)
        >>> pair = deepcopy(bad_hand)
        >>> pair.put_card(Card(1, 2))
        >>> boat = deepcopy(pair)
        >>> boat.put_card(Card(2, 2))
        >>> boat.put_card(Card(2, 3))
        >>> boat.has_full_house()
        True
        >>> pair.has_full_house()
        False
        >>> good_hand = PokerHand('good_hand')
        >>> for rank in range(10, 15):
        ...     good_hand.put_card(Card(0, rank))
        >>> good_hand.has_full_house()
        False
        """
        # YOUR CODE HERE
        return False


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
