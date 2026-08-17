"""
Exercise: In contract bridge, a "trick" is a round of play in which
each of four players plays one card. The first card sets the "led
suit"; players who play a card of the led suit "follow suit". The
winner of the trick is the player who played the highest card in the
led suit.

For example, if the first player leads with the 3 of Diamonds, and
the second and third players follow suit with the 10 and Queen of
Diamonds while the fourth plays the King of Hearts, the winner is the
third player (index 2), because they played the highest card in the
led suit.

Write a Trick method called find_winner that loops through the cards
in the Trick and returns the index of the card that wins.
"""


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


class Trick(Deck):
    """Represents a trick in contract bridge."""

    def find_winner(self) -> int:
        """Return the index of the card that wins the trick.

        The first card sets the led suit; the highest card of the led
        suit wins (if no one else follows suit, the first card wins).

        >>> cards = [Card(1, 3),
        ...          Card(1, 10),
        ...          Card(1, 12),
        ...          Card(2, 13)]
        >>> trick = Trick(cards)
        >>> trick.find_winner()
        2
        >>> cards2 = [Card(0, 2),
        ...           Card(1, 14),
        ...           Card(2, 14),
        ...           Card(3, 14)]
        >>> trick2 = Trick(cards2)
        >>> trick2.find_winner()
        0
        """
        # YOUR CODE HERE
        return -1


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
