"""Bridge hand deal — inheritance in action (Chapter 18).

This program deals bridge hands to four players using the chapter's
class hierarchy: `Deck` → `Hand` → `BridgeHand`. Because `Hand`
inherits from `Deck` and `BridgeHand` inherits from `Hand`, a
`BridgeHand` can use `Deck`'s methods (like `put_card`) without ever
defining them — and `Deck.move_cards` works with any hand because it
only needs `put_card`, whatever the hand's exact type (polymorphism).

Run it to see four seeded deals; the output is deterministic.
"""

import random


class Card:
    """Represents a standard playing card."""

    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit: int, rank: int) -> None:
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        return f'{Card.rank_names[self.rank]} of {Card.suit_names[self.suit]}'


class Deck:
    """Represents a deck of playing cards."""

    def __init__(self, cards: list[Card]) -> None:
        self.cards = cards

    @staticmethod
    def make_cards() -> list[Card]:
        """Create a list of all 52 playing cards."""
        cards: list[Card] = []
        for suit in range(4):
            for rank in range(2, 15):
                cards.append(Card(suit, rank))
        return cards

    def __str__(self) -> str:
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
        """Move num cards from this deck to another deck or hand."""
        for _ in range(num):
            other.put_card(self.take_card())


class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards: list[Card] = []


class BridgeHand(Hand):
    """A bridge hand, specialized with high card point counting."""

    hcp_points = {'Ace': 4, 'King': 3, 'Queen': 2, 'Jack': 1}

    def high_card_points(self) -> int:
        """Return the hand's total high card points (Ace=4, King=3, ...)."""
        total = 0
        for card in self.cards:
            total += BridgeHand.hcp_points.get(Card.rank_names[card.rank], 0)
        return total


def deal_match(seed: int) -> list[BridgeHand]:
    """Shuffle a fresh deck (with the given seed) and deal 13 cards to each player."""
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
    # A BridgeHand IS-A Hand and IS-A Deck — that's what inheritance means:
    print(f'{north.label} is a Hand:    {isinstance(north, Hand)}')
    print(f'{north.label} is a Deck:    {isinstance(north, Deck)}')
    print(f'type is exactly Hand: {type(north) is Hand}')
    print(f'\n{north.label} was dealt {len(north.cards)} cards '
          f'({north.high_card_points()} high card points):')
    print(north)
    print()
    for hand in hands[1:]:
        print(f'{hand.label}: {hand.high_card_points()} high card points')
