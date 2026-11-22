"""Deck fairness: set and Counter statistics over seeded deals.

Chapter 19 worked example. A card-lock puzzle is only solvable if the deck
in the box is a real deck, so the escape-room bench runs a few deals
through it and asks set questions: how many distinct suits are in this
hand, does any rank repeat, and is the deck 52 unique cards? Sets answer
those; `collections.Counter` answers the counting version.

The chapter's tools, in the order they appear:

- ``rank_counts`` -- ``Counter`` over a generator of ranks.
- ``suits_in_hand`` -- a **set comprehension**, which drops duplicates for
  free: `{card.suit for card in cards}`.
- ``has_duplicate_ranks`` -- comparing `len(set(...))` with `len(...)`, the
  cheapest duplicate detector there is.
- ``is_fair_deck`` -- the same trick on the whole deck.

The `Card` and `Deck` classes are the chapter's, re-homed from the reading
including the loop-based `Deck.__str__` -- the list-comprehension version
is an exercise, so it is not in here.

Run from anywhere:

    python3 examples/deck_fairness.py
"""

import random
from collections import Counter


class Card:
    """Represents a standard playing card."""

    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit: int, rank: int) -> None:
        """Initialize a card by its suit and rank codes (0-3 and 2-14)."""
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        """Return the card the way somebody at the table would name it.

        >>> str(Card(1, 14))
        'Ace of Diamonds'
        """
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'


class Deck:
    """Represents a deck of cards."""

    def __init__(self, cards: list["Card"]) -> None:
        """Initialize a deck from a list of cards."""
        self.cards = cards

    def __str__(self) -> str:
        """Return one card per line (the loop version; see the exercise)."""
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    @staticmethod
    def make_cards() -> list["Card"]:
        """Create a standard 52-card deck.

        >>> len(Deck.make_cards())
        52
        """
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def shuffle(self, seed: int) -> None:
        """Shuffle the deck in place, using a seed for reproducible deals."""
        random.seed(seed)
        random.shuffle(self.cards)

    def pop_card(self) -> "Card":
        """Remove and return the last card."""
        return self.cards.pop()

    def add_card(self, card: "Card") -> None:
        """Add a card to the deck."""
        self.cards.append(card)


def rank_counts(cards: list[Card]) -> Counter:
    """Return a Counter of the ranks in a list of cards.

    >>> counts = rank_counts([Card(0, 5), Card(1, 5), Card(2, 9)])
    >>> counts[5], counts[9], counts[2]
    (2, 1, 0)
    """
    return Counter(card.rank for card in cards)


def suits_in_hand(cards: list[Card]) -> set[int]:
    """Return the set of distinct suits among the cards.

    >>> sorted(suits_in_hand([Card(0, 5), Card(0, 9), Card(3, 2)]))
    [0, 3]
    """
    return {card.suit for card in cards}


def has_duplicate_ranks(cards: list[Card]) -> bool:
    """Check whether any rank appears more than once, using set size.

    >>> has_duplicate_ranks([Card(0, 5), Card(1, 5)])
    True
    >>> has_duplicate_ranks([Card(0, 5), Card(1, 6)])
    False
    """
    ranks = [card.rank for card in cards]
    return len(set(ranks)) < len(ranks)


def is_fair_deck(cards: list[Card]) -> bool:
    """Return True if the deck has 52 cards and 52 distinct (suit, rank) pairs.

    A set of tuples is the whole test: duplicates collapse, so a shorter
    set than the list means the deck has a doubled card.

    >>> is_fair_deck(Deck.make_cards())
    True
    >>> rigged = Deck.make_cards()
    >>> rigged[0] = Card(1, 4)
    >>> is_fair_deck(rigged)
    False
    """
    return len(cards) == 52 and len({(card.suit, card.rank) for card in cards}) == 52


def describe_hand(label: str, cards: list[Card]) -> str:
    """Return a one-line statistics summary of a dealt hand.

    >>> describe_hand('Test', [Card(0, 5), Card(1, 5), Card(2, 9)])
    'Test: 3 cards, 3 suit(s), most common rank 5 x2, repeats a rank'
    """
    counts = rank_counts(cards)
    top_rank, top_count = counts.most_common(1)[0]
    dup = 'repeats a rank' if has_duplicate_ranks(cards) else 'all ranks distinct'
    return (f'{label}: {len(cards)} cards, {len(suits_in_hand(cards))} suit(s), '
            f'most common rank {Card.rank_names[top_rank]} x{top_count}, {dup}')


if __name__ == '__main__':
    deck = Deck(Deck.make_cards())
    print(f'Is the deck in the box fair? {is_fair_deck(deck.cards)}')

    deck.shuffle(seed=1)

    for i in range(3):
        hand = [deck.pop_card() for _ in range(5)]
        print(describe_hand(f'Deal {i + 1}', hand))
        for card in hand:
            print(f'  {card}')

    print('\nSame seed, same deals -- which is what makes a puzzle testable.')
