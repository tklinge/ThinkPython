"""Card-hand statistics with sets and Counters.

Chapter 19 worked example: the chapter's `Card` and `Deck` classes
(re-homed from the reading, including the loop-based `Deck.__str__` —
the list-comprehension version is an exercise), a seeded deal for
deterministic output, and small statistics functions: rank counts with
`collections.Counter`, suits with a set comprehension, and duplicate
detection with set operations.

Run from anywhere:

    python3 examples/poker_card_stats.py
"""

import random
from collections import Counter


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
    """Represents a deck of cards."""

    def __init__(self, cards: list["Card"]) -> None:
        self.cards = cards

    def __str__(self) -> str:
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    @staticmethod
    def make_cards() -> list["Card"]:
        """Create a standard 52-card deck."""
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
        return self.cards.pop()

    def add_card(self, card: "Card") -> None:
        self.cards.append(card)


def rank_counts(cards: list[Card]) -> Counter:
    """Return a Counter of the ranks in a list of cards."""
    return Counter(card.rank for card in cards)


def suits_in_hand(cards: list[Card]) -> set[int]:
    """Return the set of distinct suits among the cards."""
    return {card.suit for card in cards}


def has_duplicate_ranks(cards: list[Card]) -> bool:
    """Check whether any rank appears more than once, using set size."""
    ranks = [card.rank for card in cards]
    return len(set(ranks)) < len(ranks)


def describe_hand(label: str, cards: list[Card]) -> str:
    """Return a one-line statistics summary of a dealt hand."""
    counts = rank_counts(cards)
    top_rank, top_count = counts.most_common(1)[0]
    dup = 'repeats a rank' if has_duplicate_ranks(cards) else 'all ranks distinct'
    return (f'{label}: {len(cards)} cards, {len(suits_in_hand(cards))} suit(s), '
            f'most common rank {Card.rank_names[top_rank]} x{top_count}, {dup}')


if __name__ == '__main__':
    deck = Deck(Deck.make_cards())
    deck.shuffle(seed=1)

    for i in range(3):
        hand = [deck.pop_card() for _ in range(5)]
        print(describe_hand(f'Hand {i + 1}', hand))
        for card in hand:
            print(f'  {card}')
