"""The deck on the Sunday table — Chapter 18's Card and Deck, in use.

Every Sunday somebody deals, and the whole argument of this chapter fits
on the table: a card is not a string, a deck is not a list you poke at
directly, and "which of these two cards is higher" is a question the
*objects* should answer for you. This file builds the deck, shuffles it
with a seed (so the same "shuffle" happens every run, which is the only
honest way to print a report a learner can compare against), sorts it
back into order, and reports it.

The `Card` and `Deck` classes come from the chapter's reading, including
the comparison methods (`__eq__`, `__lt__`) that make `sort` work: `sort`
asks pairs of cards `<`, and the class has an opinion.

Run from anywhere:

    python3 examples/the_deck.py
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

        >>> str(Card(3, 1))
        'Ace of Spades'
        >>> str(Card(1, 12))
        'Queen of Diamonds'
        """
        return f'{Card.rank_names[self.rank]} of {Card.suit_names[self.suit]}'

    def __eq__(self, other: object) -> bool:
        """Return True if the two cards are the same card.

        Returning `NotImplemented` (not `False`) for a non-Card is the
        polite answer: it tells Python to let the other object try, and
        the `==` still comes out False in the end.

        >>> Card(0, 14) == Card(0, 14)
        True
        >>> Card(0, 14) == Card(0, 1)
        False
        >>> Card(0, 14) == 'Ace of Spades'
        False

        The middle line is the interesting one: rank codes 1 and 14 both
        print as "Ace" (the reading's table lists Ace twice), but `__eq__`
        compares the codes, so they are not the same object. Printing the
        same and being equal are different questions.
        """
        if not isinstance(other, Card):
            return NotImplemented
        return self.suit == other.suit and self.rank == other.rank

    def __lt__(self, other: object) -> bool:
        """Return True if this card ranks below other (suit first, then rank).

        Sorting a list of cards works because of this one method.

        >>> Card(0, 5) < Card(1, 2)
        True
        >>> Card(1, 5) < Card(0, 14)
        False
        """
        return (self.suit, self.rank) < (other.suit, other.rank)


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

    def shuffle(self, seed: int) -> None:
        """Shuffle the deck in place, using a seed for reproducibility."""
        random.seed(seed)
        random.shuffle(self.cards)

    def cards_by_suit(self, suit: int) -> list[Card]:
        """Return this deck's cards of one suit, in the deck's order.

        >>> deck = Deck([Card(0, 2), Card(1, 5), Card(0, 9)])
        >>> [str(card) for card in deck.cards_by_suit(0)]
        ['2 of Clubs', '9 of Clubs']
        """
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
    print('The Sunday shuffle (seed 42), first five cards up:')
    for card in deck.cards[:5]:
        print(f'  {card}')
    deck.cards.sort()
    print(f'\nAfter sorting: {len(deck.cards)} cards, '
          f'{len(deck.cards_by_suit(0))} of each suit.')
    print_report(deck)
