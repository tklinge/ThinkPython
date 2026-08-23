"""Card deck report — a working example of Chapter 18's card classes.

This program builds a standard 52-card deck, shuffles it with a seeded
random number generator (so the output is deterministic every time),
sorts it back into order, and prints a summary report: the cards by
suit and the count of each rank.

The `Card` and `Deck` classes come from the chapter's reading, including
the comparison methods (`__eq__`, `__lt__`, `__le__`) that make `Deck.sort`
possible.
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

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Card):
            return NotImplemented
        return self.suit == other.suit and self.rank == other.rank

    def __lt__(self, other: object) -> bool:
        return (self.suit, self.rank) < (other.suit, other.rank)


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

    def shuffle(self, seed: int) -> None:
        """Shuffle the deck in place, using a seed for reproducibility."""
        random.seed(seed)
        random.shuffle(self.cards)

    def cards_by_suit(self, suit: int) -> list[Card]:
        """Return this deck's cards of one suit, in the deck's order."""
        return [card for card in self.cards if card.suit == suit]

    def rank_report(self) -> dict[int, int]:
        """Return a dict mapping each rank code to its count (13 codes, 4 each)."""
        report: dict[int, int] = {rank: 0 for rank in range(1, 15)}
        for card in self.cards:
            report[card.rank] += 1
        return report


def print_report(deck: Deck) -> None:
    """Print the deck summary: one section per suit plus the rank report."""
    for suit in range(4):
        cards = deck.cards_by_suit(suit)
        names = ', '.join(str(card) for card in cards)
        print(f'{Card.suit_names[suit]} ({len(cards)}): {names}')
    report = deck.rank_report()
    for rank in range(14, 1, -1):
        print(f'{Card.rank_names[rank]:>5}: {report[rank]} card(s)')


if __name__ == '__main__':
    deck = Deck(Deck.make_cards())
    deck.shuffle(42)
    print('First five cards after a seeded shuffle:')
    for card in deck.cards[:5]:
        print(f'  {card}')
    deck.cards.sort()
    print(f'\nAfter sorting: {len(deck.cards)} cards, '
          f'{len(deck.cards_by_suit(0))} of each suit.')
    print_report(deck)
