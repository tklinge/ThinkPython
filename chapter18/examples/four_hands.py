"""Four hands at the Sunday table — the class hierarchy at work.

Chapter 18 worked example. The table has four regulars, and the chapter's
argument shows up in how the classes are built: a **bridge hand is a
hand**, and a **hand is a deck** that keeps its cards in a different order
and remembers whose it is. So `BridgeHand` inherits, without defining
anything itself, the ability to hold cards, to take one, and to have cards
moved into it -- and then adds one thing nobody else at the table can do:
count high card points.

Two chapter ideas, both visible in the run:

- **inheritance**: `Deck` -> `Hand` -> `BridgeHand`. A `BridgeHand` uses
  `Deck.put_card` and `Deck.take_card` without ever mentioning them, which
  is what `isinstance(north, Deck)` being True means in practice.
- **polymorphism**: `Deck.move_cards` works with *any* hand, because all it
  needs is `put_card`. It never asks what type the other object is.

Run it to see four seeded deals; the output is deterministic, so you can
change the seed and watch the point counts move.

    python3 examples/four_hands.py
"""

import random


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

        >>> str(Card(2, 14))
        'Ace of Hearts'
        """
        return f'{Card.rank_names[self.rank]} of {Card.suit_names[self.suit]}'


class Deck:
    """Represents a deck of playing cards."""

    def __init__(self, cards: list[Card]) -> None:
        """Initialize a deck from a list of cards."""
        self.cards = cards

    @staticmethod
    def make_cards() -> list[Card]:
        """Create a list of all 52 playing cards.

        >>> len(Deck.make_cards())
        52
        """
        cards: list[Card] = []
        for suit in range(4):
            for rank in range(2, 15):
                cards.append(Card(suit, rank))
        return cards

    def __str__(self) -> str:
        """Return one card per line -- the reason printing a hand just works."""
        return '\n'.join(str(card) for card in self.cards)

    def take_card(self) -> Card:
        """Remove and return the last card from the deck."""
        return self.cards.pop()

    def put_card(self, card: Card) -> None:
        """Add a card to the deck."""
        self.cards.append(card)

    def shuffle(self) -> None:
        """Shuffle the deck in place."""
        random.shuffle(self.cards)

    def move_cards(self, other: 'Deck', num: int) -> None:
        """Move num cards from this deck to another deck or hand.

        Note what this method does *not* do: ask what `other` is. Any
        object with `put_card` will do, which is why a `Hand`, a
        `BridgeHand` and another `Deck` are all acceptable destinations.
        """
        for _ in range(num):
            other.put_card(self.take_card())


class Hand(Deck):
    """Represents a hand of playing cards -- a Deck that knows whose it is."""

    def __init__(self, label: str = '') -> None:
        """Initialize an empty hand belonging to `label`.

        >>> hand = Hand('North')
        >>> hand.label, hand.cards
        ('North', [])
        """
        self.label = label
        self.cards: list[Card] = []


class BridgeHand(Hand):
    """A bridge hand, specialized with high card point counting."""

    hcp_points = {'Ace': 4, 'King': 3, 'Queen': 2, 'Jack': 1}

    def high_card_points(self) -> int:
        """Return the hand's total high card points (Ace=4, King=3, ...).

        The specialization: `Hand` has no idea what a point is, and does
        not need to.

        >>> hand = BridgeHand('North')
        >>> hand.put_card(Card(0, 14))
        >>> hand.put_card(Card(1, 13))
        >>> hand.put_card(Card(2, 5))
        >>> hand.high_card_points()
        7
        """
        total = 0
        for card in self.cards:
            total += BridgeHand.hcp_points.get(Card.rank_names[card.rank], 0)
        return total


def deal_match(seed: int) -> list[BridgeHand]:
    """Shuffle a fresh deck (with the given seed) and deal 13 cards to each player.

    The dealing is `Deck.move_cards` four times: the deck does not know it
    is dealing to bridge hands.
    """
    deck = Deck(Deck.make_cards())
    random.seed(seed)
    deck.shuffle()
    hands = [BridgeHand(name) for name in ('North', 'South', 'East', 'West')]
    for hand in hands:
        deck.move_cards(hand, 13)
    return hands


if __name__ == '__main__':
    hands = deal_match(11)
    north = hands[0]
    # A BridgeHand IS-A Hand and IS-A Deck -- that's what inheritance means:
    print(f'{north.label} is a Hand:    {isinstance(north, Hand)}')
    print(f'{north.label} is a Deck:    {isinstance(north, Deck)}')
    print(f'type is exactly Hand: {type(north) is Hand}')
    print(f'\n{north.label} was dealt {len(north.cards)} cards '
          f'({north.high_card_points()} high card points):')
    print(north)
    print()
    for hand in hands[1:]:
        print(f'{hand.label}: {hand.high_card_points()} high card points')
    print('\nNobody at the table wrote put_card twice -- they inherited it.')
