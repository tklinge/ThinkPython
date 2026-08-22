"""Demonstrate key concepts from Chapter 18: Inheritance.

Run this script in VS Code to see examples of playing cards, decks, hands,
inheritance (Hand -> Deck, BridgeHand -> Hand, PokerHand -> Hand), and
exercise solutions (Trick, poker hand classification, the fixed Kangaroo).
"""
import random
from copy import deepcopy


# --- Chapter classes ---

class Card:
    """Represents a standard playing card.

    Attributes:
        suit: int — suit code (0=Clubs, 1=Diamonds, 2=Hearts, 3=Spades)
        rank: int — rank code (1=Ace(low), 2-10, 11=Jack, 12=Queen, 13=King, 14=Ace(high))

    Class variables:
        suit_names: list mapping suit codes to names
        rank_names: list mapping rank codes to names

    >>> queen = Card(1, 12)
    >>> str(queen)
    'Queen of Diamonds'
    >>> Card(1, 12) == Card(1, 12)
    True
    >>> Card(1, 6) < Card(1, 12)
    True
    >>> Card(1, 12) <= Card(1, 12)
    True
    >>> Card(2, 2) > Card(1, 14)
    True
    """

    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']

    def __init__(self, suit: int, rank: int) -> None:
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        """Return a human-readable card name.

        >>> str(Card(0, 2))
        '2 of Clubs'
        >>> str(Card(3, 13))
        'King of Spades'
        """
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'

    def __eq__(self, other: object) -> bool:
        """Two cards are equal if they have the same suit and rank.

        >>> Card(1, 12) == Card(1, 12)
        True
        >>> Card(1, 12) == Card(1, 6)
        False
        """
        return self.suit == other.suit and self.rank == other.rank

    def to_tuple(self) -> tuple[int, int]:
        """Return (suit, rank) tuple for comparison.

        >>> Card(1, 12).to_tuple()
        (1, 12)
        """
        return (self.suit, self.rank)

    def __lt__(self, other: object) -> bool:
        """Compare cards: suit first, then rank.

        All Spades outrank all Hearts, which outrank all Diamonds, etc.

        >>> Card(0, 14) < Card(1, 2)
        True
        >>> Card(1, 6) < Card(1, 12)
        True
        >>> Card(1, 12) < Card(1, 12)
        False
        """
        return self.to_tuple() < other.to_tuple()

    def __le__(self, other: object) -> bool:
        """Less than or equal comparison for cards.

        >>> Card(1, 12) <= Card(1, 12)
        True
        >>> Card(1, 12) <= Card(1, 6)
        False
        """
        return self.to_tuple() <= other.to_tuple()


class Deck:
    """Represents a deck of playing cards.

    Attributes:
        cards: list of Card objects

    >>> cards = Deck.make_cards()
    >>> deck = Deck(cards)
    >>> len(deck.cards)
    52
    """

    def __init__(self, cards: list["Card"]) -> None:
        self.cards = cards

    @staticmethod
    def make_cards() -> list["Card"]:
        """Create a list of all 52 playing cards (ranks 2-14 for each suit).

        >>> cards = Deck.make_cards()
        >>> len(cards)
        52
        >>> cards[0].suit, cards[0].rank
        (0, 2)
        >>> cards[-1].suit, cards[-1].rank
        (3, 14)
        """
        cards = []
        for suit in range(4):
            for rank in range(2, 15):
                card = Card(suit, rank)
                cards.append(card)
        return cards

    def __str__(self) -> str:
        """Return a string with one card per line.

        >>> d = Deck([Card(1, 12), Card(1, 6)])
        >>> lines = str(d).split('\\n')
        >>> lines[0]
        'Queen of Diamonds'
        >>> lines[1]
        '6 of Diamonds'
        """
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)

    def take_card(self) -> "Card":
        """Remove and return the last card from the deck.

        >>> d = Deck([Card(0, 2), Card(0, 3)])
        >>> card = d.take_card()
        >>> str(card)
        '3 of Clubs'
        >>> len(d.cards)
        1
        """
        return self.cards.pop()

    def put_card(self, card: "Card") -> None:
        """Add a card to the deck.

        >>> d = Deck([Card(0, 2)])
        >>> d.put_card(Card(0, 3))
        >>> len(d.cards)
        2
        """
        self.cards.append(card)

    def shuffle(self) -> None:
        """Shuffle the deck randomly.

        Uses random.shuffle from the random module.
        """
        random.shuffle(self.cards)

    def sort(self) -> None:
        """Sort the deck in place using Card.__lt__.

        After sorting, cards are ordered by suit (Clubs first) then rank.
        """
        self.cards.sort()

    def move_cards(self, other: Deck, num: int) -> None:
        """Move num cards from this deck to another deck or hand.

        This method is polymorphic — other can be a Deck, Hand, or any
        object with a put_card method.
        """
        for i in range(num):
            card = self.take_card()
            other.put_card(card)


# --- Inheritance: Hand inherits from Deck ---

class Hand(Deck):
    """Represents a hand of playing cards.

    Inherits from Deck, so it has take_card, put_card, __str__, etc.
    Adds a label attribute for identifying the hand.

    Attributes:
        label: string — identifier for the hand
        cards: list of Card objects

    >>> h = Hand('player 1')
    >>> h.label
    'player 1'
    >>> len(h.cards)
    0
    """

    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards = []


# --- Specialization: BridgeHand inherits from Hand ---

class BridgeHand(Hand):
    """Represents a hand in contract bridge.

    Inherits from Hand (and transitively from Deck).
    Adds high card point counting.

    Class variables:
        hcp_dict: dict mapping rank names to point values

    >>> bh = BridgeHand('N')
    >>> bh.label
    'N'
    """

    hcp_dict = {
        'Ace': 4,
        'King': 3,
        'Queen': 2,
        'Jack': 1,
    }

    def high_card_point_count(self) -> int:
        """Return the total high card points in this hand.

        Ace=4, King=3, Queen=2, Jack=1, others=0.

        >>> bh = BridgeHand('test')
        >>> bh.put_card(Card(3, 14))  # Ace of Spades
        >>> bh.put_card(Card(1, 12))  # Queen of Diamonds
        >>> bh.put_card(Card(0, 5))   # 5 of Clubs
        >>> bh.high_card_point_count()
        6
        """
        count = 0
        for card in self.cards:
            rank_name = Card.rank_names[card.rank]
            count += BridgeHand.hcp_dict.get(rank_name, 0)
        return count


# --- Debugging helper ---

def find_defining_class(obj: object, method_name: str) -> str | type:
    """Find the class where the given method is defined.

    Uses the MRO (method resolution order) to search for the method.

    >>> bh = BridgeHand('debug test')
    >>> find_defining_class(bh, 'shuffle')
    <class 'demo_inheritance.Deck'>
    >>> find_defining_class(bh, 'high_card_point_count')
    <class 'demo_inheritance.BridgeHand'>
    >>> find_defining_class(bh, '__init__')
    <class 'demo_inheritance.Hand'>
    >>> find_defining_class(bh, 'nonexistent')
    'Method nonexistent not found.'
    """
    for typ in type(obj).mro():
        if method_name in vars(typ):
            return typ
    return f'Method {method_name} not found.'


# --- Exercise solutions ---
# NOTE: The Trick and PokerHand classes below are the complete solutions to
# Exercises 1-6 — coach with hints, don't paste these in.

class Trick(Deck):
    """Represents a trick in contract bridge.

    Inherits from Deck. A trick is a round where each of four players
    plays one card. The winner is the player who played the highest
    card of the led suit (the suit of the first card).

    >>> cards = [Card(1, 3), Card(1, 10), Card(1, 12), Card(2, 13)]
    >>> trick = Trick(cards)
    >>> trick.find_winner()
    2
    """

    def find_winner(self) -> int:
        """Return the index of the winning card.

        The first card sets the led suit. The highest card in the led
        suit wins. If no other card follows suit, the first card wins.

        >>> t = Trick([Card(1, 3), Card(1, 10), Card(1, 12), Card(2, 13)])
        >>> t.find_winner()
        2
        >>> t2 = Trick([Card(0, 2), Card(1, 14), Card(2, 14), Card(3, 14)])
        >>> t2.find_winner()
        0
        """
        led_suit = self.cards[0].suit
        winning_index = 0
        for i in range(1, len(self.cards)):
            if (self.cards[i].suit == led_suit and
                    self.cards[i].rank > self.cards[winning_index].rank):
                winning_index = i
        return winning_index


class PokerHand(Hand):
    """Represents a poker hand for classification exercises.

    Inherits from Hand (and transitively from Deck).
    Provides helper methods for counting suits and ranks.

    Attributes:
        label: string
        cards: list of Card objects
    """

    def get_suit_counts(self) -> dict[int, int]:
        """Return a dict mapping suit codes to counts.

        >>> ph = PokerHand('test')
        >>> for r in range(2, 7):
        ...     ph.put_card(Card(0, r))
        >>> ph.get_suit_counts()
        {0: 5}
        """
        counter = {}
        for card in self.cards:
            key = card.suit
            counter[key] = counter.get(key, 0) + 1
        return counter

    def get_rank_counts(self) -> dict[int, int]:
        """Return a dict mapping rank codes to counts.

        >>> ph = PokerHand('test')
        >>> ph.put_card(Card(0, 2))
        >>> ph.put_card(Card(1, 2))
        >>> ph.put_card(Card(2, 3))
        >>> sorted(ph.get_rank_counts().items())
        [(2, 2), (3, 1)]
        """
        counter = {}
        for card in self.cards:
            key = card.rank
            counter[key] = counter.get(key, 0) + 1
        return counter

    def has_flush(self) -> bool:
        """Check whether this hand has a flush (5+ cards of the same suit).

        >>> ph = PokerHand('flush')
        >>> for r in range(10, 15):
        ...     ph.put_card(Card(0, r))
        >>> ph.has_flush()
        True
        >>> ph2 = PokerHand('no flush')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     ph2.put_card(card)
        >>> ph2.has_flush()
        False
        """
        suit_counts = self.get_suit_counts()
        for count in suit_counts.values():
            if count >= 5:
                return True
        return False

    def has_straight(self, n: int = 5) -> bool:
        """Check whether this hand has a straight (n consecutive ranks).

        An Ace can be high (10-J-Q-K-A) or low (A-2-3-4-5) but a straight
        cannot wrap around (K-A-2-3-4 is not valid).

        >>> ph = PokerHand('straight')
        >>> for r in range(10, 15):
        ...     ph.put_card(Card(0, r))
        >>> ph.has_straight()
        True
        >>> ph2 = PokerHand('not straight')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     ph2.put_card(card)
        >>> ph2.has_straight()
        False
        """
        counter = self.get_rank_counts()
        # Handle Ace as both rank 1 (low) and rank 14 (high).
        # Ace can be high (10-J-Q-K-A) or low (A-2-3-4-5) but cannot wrap.
        aces = counter.get(1, 0) + counter.get(14, 0)
        if aces:
            # Only set the position that isn't already present
            if 1 not in counter:
                counter[1] = aces
            if 14 not in counter:
                counter[14] = aces

        # Get sorted unique ranks that appear in the hand (non-zero counts)
        ranks = sorted(r for r in counter if counter[r] > 0)

        # Check every window of n consecutive ranks
        for i in range(len(ranks) - n + 1):
            # Check if ranks[i] through ranks[i+n-1] form a consecutive sequence
            is_consecutive = True
            for j in range(1, n):
                if ranks[i + j] != ranks[i] + j:
                    is_consecutive = False
                    break
            if is_consecutive:
                return True
        return False

    def has_straightflush(self) -> bool:
        """Check whether this hand has a straight flush.

        Five+ cards of the same suit with consecutive ranks.
        Note: it's not enough to check has_flush() and has_straight()
        separately, because the flush and straight could use different cards.

        >>> ph = PokerHand('sf')
        >>> for r in range(10, 15):
        ...     ph.put_card(Card(0, r))
        >>> ph.has_straightflush()
        True
        >>> ph2 = PokerHand('no sf')
        >>> for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        ...     ph2.put_card(card)
        >>> ph2.has_straightflush()
        False
        """
        # Group cards by suit
        suits = {}
        for card in self.cards:
            suits.setdefault(card.suit, []).append(card)

        # For each suit, check if its cards form a straight
        for suit_cards in suits.values():
            if len(suit_cards) < 5:
                continue
            # Create a temporary hand with just these cards
            temp_hand = PokerHand('temp')
            for card in suit_cards:
                temp_hand.put_card(card)
            if temp_hand.has_straight():
                return True
        return False

    def check_sets(self, *need_list: int) -> bool:
        """Check if the hand has sets of sizes specified in need_list.

        For example, check_sets(2) checks for at least one pair.
        check_sets(3, 2) checks for three-of-a-kind and a pair (full house).

        The need_list specifies the sizes of sets required, in descending order.

        >>> ph = PokerHand('pair')
        >>> for card in [Card(0, 2), Card(1, 2), Card(2, 3), Card(3, 4), Card(0, 7)]:
        ...     ph.put_card(card)
        >>> ph.check_sets(2)
        True
        >>> ph.check_sets(3)
        False
        >>> ph2 = PokerHand('triples')
        >>> for card in [Card(0, 2), Card(1, 2), Card(2, 2), Card(3, 3), Card(0, 7)]:
        ...     ph2.put_card(card)
        >>> ph2.check_sets(3, 2)
        False
        >>> ph3 = PokerHand('full house')
        >>> for card in [Card(0, 2), Card(1, 2), Card(2, 2), Card(3, 3), Card(0, 3)]:
        ...     ph3.put_card(card)
        >>> ph3.check_sets(3, 2)
        True
        """
        rank_counts = self.get_rank_counts()
        # Get counts of how many cards of each rank, sorted descending
        counts = sorted(rank_counts.values(), reverse=True)

        # Check each needed size in order
        for need in need_list:
            found = False
            for count in counts:
                if count >= need:
                    found = True
                    # Remove this count (mark as used)
                    counts.remove(count)
                    break
            if not found:
                return False
        return True

    def has_pair(self) -> bool:
        """Check whether this hand contains a pair.

        >>> ph = PokerHand('pair')
        >>> for card in [Card(0, 2), Card(1, 2), Card(2, 3), Card(3, 4), Card(0, 7)]:
        ...     ph.put_card(card)
        >>> ph.has_pair()
        True
        >>> ph2 = PokerHand('no pair')
        >>> for r in range(10, 15):
        ...     ph2.put_card(Card(0, r))
        >>> ph2.has_pair()
        False
        """
        return self.check_sets(2)

    def has_full_house(self) -> bool:
        """Check whether this hand has a full house (three-of-a-kind + pair).

        >>> ph = PokerHand('full house')
        >>> for card in [Card(0, 2), Card(1, 2), Card(2, 2), Card(3, 3), Card(0, 3)]:
        ...     ph.put_card(card)
        >>> ph.has_full_house()
        True
        >>> ph2 = PokerHand('pair only')
        >>> for card in [Card(0, 2), Card(1, 2), Card(2, 3), Card(3, 4), Card(0, 7)]:
        ...     ph2.put_card(card)
        >>> ph2.has_full_house()
        False
        """
        return self.check_sets(3, 2)


# --- Cautionary tale: Kangaroo (the fix for Exercise 7's mutable default bug) ---
# NOTE: The Kangaroo class below is the solution to Exercise 7 — the buggy
# version (contents=[] default, shared across instances) is in
# exercises/ex07_kangaroo.py; this one shows the fix.

class Kangaroo:
    """A Kangaroo is a marsupial — the fixed version of Exercise 7's class.

    FIX: Using contents=None as a default argument and creating a new list
    inside __init__ avoids the shared-list bug; the buggy contents=[]
    version is in exercises/ex07_kangaroo.py.
    """

    def __init__(self, name: str, contents: list[object] | None = None) -> None:
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents (default: new empty list)

        FIX: Use None as default and create a new list inside __init__.
        Without this fix, all Kangaroo instances would share the same
        contents list, causing unexpected behavior.
        """
        self.name = name
        if contents is None:
            self.contents = []
        else:
            self.contents = contents

    def __str__(self) -> str:
        """Return a string representation of this Kangaroo."""
        t = [self.name + ' has pouch contents:']
        for obj in self.contents:
            s = '    ' + object.__str__(obj)
            t.append(s)
        return '\n'.join(t)

    def put_in_pouch(self, item: object) -> None:
        """Add a new item to the pouch contents."""
        self.contents.append(item)


# --- Demonstration ---

if __name__ == '__main__':
    print('=== Chapter 18: Inheritance Demo ===')

    # Card basics
    print('\n--- Card class ---')
    queen = Card(1, 12)
    print(f'Card(1, 12) => {queen}')
    print(f'Card.suit_names => {Card.suit_names}')
    print(f'Card.rank_names[11] => {Card.rank_names[11]}')

    # Card comparison
    print('\n--- Card comparison ---')
    queen2 = Card(1, 12)
    six = Card(1, 6)
    print(f'queen == queen2: {queen == queen2}')
    print(f'queen == six: {queen == six}')
    print(f'six < queen: {six < queen}')
    print(f'queen <= queen2: {queen <= queen2}')
    print(f'queen >= six: {queen >= six}')

    # Deck
    print('\n--- Deck class ---')
    cards = Deck.make_cards()
    deck = Deck(cards)
    print(f'Standard deck: {len(deck.cards)} cards')

    # Take and put cards
    card = deck.take_card()
    print(f'take_card() => {card}')
    print(f'Deck now has {len(deck.cards)} cards')
    deck.put_card(card)
    print(f'After put_card: {len(deck.cards)} cards')

    # Shuffle and sort
    random.seed(42)
    deck.shuffle()
    print(f'\nAfter shuffle, first 4:')
    for c in deck.cards[:4]:
        print(f'  {c}')

    deck.sort()
    print(f'\nAfter sort, first 4:')
    for c in deck.cards[:4]:
        print(f'  {c}')

    # Inheritance: Hand
    print('\n--- Hand (inherits from Deck) ---')
    hand = Hand('player 1')
    print(f'hand.label: {hand.label}')
    print(f'hand.cards: {hand.cards}')
    print(f'Hand has put_card: {hasattr(hand, "put_card")}')
    print(f'Hand has take_card: {hasattr(hand, "take_card")}')

    # Deal cards
    cards = Deck.make_cards()
    deck = Deck(cards)
    deck.move_cards(hand, 3)
    print(f'After dealing 3 cards:')
    print(hand)

    # Specialization: BridgeHand
    print('\n--- BridgeHand (inherits from Hand) ---')
    cards = Deck.make_cards()
    deck = Deck(cards)
    random.seed(3)
    deck.shuffle()
    bridge_hand = BridgeHand('North')
    deck.move_cards(bridge_hand, 5)
    print('BridgeHand (5 cards):')
    print(bridge_hand)
    print(f'High card points: {bridge_hand.high_card_point_count()}')

    # Debugging: find_defining_class
    print('\n--- find_defining_class ---')
    print(f"'shuffle' defined in: {find_defining_class(bridge_hand, 'shuffle')}")
    print(f"'high_card_point_count' defined in: {find_defining_class(bridge_hand, 'high_card_point_count')}")
    print(f"'take_card' defined in: {find_defining_class(bridge_hand, 'take_card')}")
    print(f"'__init__' defined in: {find_defining_class(bridge_hand, '__init__')}")
    print(f'MRO: {type(bridge_hand).mro()}')

    # Exercise: Trick
    print('\n--- Exercise: Trick.find_winner ---')
    trick_cards = [Card(1, 3), Card(1, 10), Card(1, 12), Card(2, 13)]
    trick = Trick(trick_cards)
    print('Trick:')
    for i, c in enumerate(trick.cards):
        print(f'  Player {i}: {c}')
    print(f'Winner: Player {trick.find_winner()} (Queen of Diamonds)')

    # Exercise: PokerHand classification
    print('\n--- Exercise: PokerHand classification ---')

    # Flush hand (all Clubs: 10, J, Q, K, A)
    good_hand = PokerHand('good_hand')
    for rank in range(10, 15):
        good_hand.put_card(Card(0, rank))
    print('Good hand (straight flush):')
    print(good_hand)
    print(f'  has_flush: {good_hand.has_flush()}')
    print(f'  has_straight: {good_hand.has_straight()}')
    print(f'  has_straightflush: {good_hand.has_straightflush()}')
    print(f'  has_pair: {good_hand.has_pair()}')
    print(f'  has_full_house: {good_hand.has_full_house()}')

    # Bad hand (mixed)
    bad_hand = PokerHand('bad_hand')
    for card in [Card(0, 2), Card(0, 3), Card(2, 4), Card(3, 5), Card(0, 7)]:
        bad_hand.put_card(card)
    print('\nBad hand (high card):')
    print(bad_hand)
    print(f'  has_flush: {bad_hand.has_flush()}')
    print(f'  has_straight: {bad_hand.has_straight()}')
    print(f'  has_straightflush: {bad_hand.has_straightflush()}')
    print(f'  has_pair: {bad_hand.has_pair()}')
    print(f'  has_full_house: {bad_hand.has_full_house()}')

    # Pair hand
    pair = deepcopy(bad_hand)
    pair.put_card(Card(1, 2))
    print('\nPair hand:')
    print(pair)
    print(f'  has_pair: {pair.has_pair()}')
    print(f'  has_full_house: {pair.has_full_house()}')

    # Full house hand
    boat = deepcopy(pair)
    boat.put_card(Card(2, 2))
    boat.put_card(Card(2, 3))
    print('\nFull house hand:')
    print(boat)
    print(f'  rank_counts: {boat.get_rank_counts()}')
    print(f'  has_full_house: {boat.has_full_house()}')

    # Straight+flush but NOT straight flush
    sf_test = deepcopy(bad_hand)
    sf_test.put_card(Card(0, 6))
    sf_test.put_card(Card(0, 9))
    print('\nStraight+flush (but not straight flush):')
    print(sf_test)
    print(f'  has_straight: {sf_test.has_straight()}')
    print(f'  has_flush: {sf_test.has_flush()}')
    print(f'  has_straightflush: {sf_test.has_straightflush()}')

    # Kangaroo bug demonstration (with fix)
    print('\n--- Exercise: Kangaroo (with fix) ---')
    kanga = Kangaroo('Kanga')
    roo = Kangaroo('Roo')
    kanga.put_in_pouch('wallet')
    kanga.put_in_pouch('car keys')
    kanga.put_in_pouch(roo)
    print('kanga:')
    print(kanga)
    print()
    print('roo (should be empty):')
    print(roo)
    print(f'kanga.contents is roo.contents: {kanga.contents is roo.contents}')

    print('\n=== Demo complete ===')

