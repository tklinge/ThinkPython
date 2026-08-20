"""
Exercise: In one of the exercises from Chapter 18, a solution to
has_straightflush uses a method that partitions a PokerHand into a
list of four hands, where each hand contains cards of the same suit.

Write a simplified version of this function using a defaultdict.

To test your code beyond the doctests, create a deck, shuffle it, make
a PokerHand and add seven cards to it. If you invoke partition and
print the results, each hand should contain cards of one suit only.
"""
import random
from collections import defaultdict


# ---- Working helpers from the chapter's reading (not part of the exercise) ----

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
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    @staticmethod
    def make_cards() -> list["Card"]:
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def shuffle(self) -> None:
        random.shuffle(self.cards)

    def pop_card(self) -> "Card":
        return self.cards.pop()

    def add_card(self, card: "Card") -> None:
        self.cards.append(card)


class Hand(Deck):
    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards = []


# ------------------------------- the exercise -------------------------------

class PokerHand(Hand):

    def partition(self) -> dict:
        """Partition cards by suit using defaultdict.

        Returns:
            dict mapping suit index to Hand objects

        >>> hand = PokerHand()
        >>> for card in [Card(0, 2), Card(0, 5), Card(1, 3),
        ...              Card(1, 7), Card(1, 12), Card(2, 8), Card(3, 13)]:
        ...     hand.add_card(card)
        >>> hands = hand.partition()
        >>> sorted(hands)
        [0, 1, 2, 3]
        >>> [str(card) for card in hands[1].cards]
        ['3 of Diamonds', '7 of Diamonds', 'Queen of Diamonds']
        >>> [str(card) for card in hands[3].cards]
        ['King of Spades']
        """
        # YOUR CODE HERE
        return {}


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
