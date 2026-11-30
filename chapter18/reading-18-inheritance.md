# Chapter 18: Inheritance

**In this chapter:** [Representing cards](#representing-cards)
· [Card attributes](#card-attributes) · [Printing cards](#printing-cards)
· [Comparing cards](#comparing-cards) · [Decks](#decks)
· [Printing the deck](#printing-the-deck)
· [Add, remove, shuffle and sort](#add-remove-shuffle-and-sort)
· [Parents and children](#parents-and-children) · [Specialization](#specialization)
· [Debugging](#debugging) · [Glossary](#glossary) · [Code Exploration](#code-exploration)
· [Exercises](#exercises) · [Attribution](#attribution)

Building on the classes we defined in [Chapter 17](../chapter17/reading-17-classes-and-objects.md), let's look at the language feature most often associated with [object-oriented programming](../chapter15/reading-15-classes-and-functions.md): **inheritance**. Inheritance is the ability to define a new class that is a modified version of an existing class. In this chapter we demonstrate inheritance using classes that represent playing cards, decks of cards, and poker hands. If you don't play poker, don't worry — we'll tell you what you need to know.

## Representing cards

There are 52 playing cards in a standard deck — each of them belongs to one of four suits and one of thirteen ranks. The suits are Spades, Hearts, Diamonds, and Clubs. The ranks are Ace, 2, 3, 4, 5, 6, 7, 8, 9, 10, Jack, Queen, and King. Depending on which game you are playing, an Ace can be higher than King or lower than 2.

If we want to define a new object to represent a playing card, it is obvious what the attributes should be: `rank` and `suit`. It is less obvious what type the attributes should be. One possibility is to use strings like `'Spade'` for suits and `'Queen'` for ranks. A problem with this implementation is that it would not be easy to compare cards to see which had a higher rank or suit.

An alternative is to use integers to **encode** the ranks and suits. In this context, "encode" means that we are going to define a mapping between numbers and suits, or between numbers and ranks. This kind of encoding is not meant to be a secret (that would be "encryption").

For example, this table shows the suits and the corresponding integer codes:

| Suit | Code |
| --- | --- |
| Spades | 3 |
| Hearts | 2 |
| Diamonds | 1 |
| Clubs | 0 |

With this encoding, we can compare suits by comparing their codes.

To encode the ranks, we'll use the integer `2` to represent the rank `2`, `3` to represent `3`, and so on up to `10`. The following table shows the codes for the face cards.

| Rank | Code |
| --- | --- |
| Jack | 11 |
| Queen | 12 |
| King | 13 |

And we can use either `1` or `14` to represent an Ace, depending on whether we want it to be considered lower or higher than the other ranks.

To represent these encodings, we will use two lists of strings, one with the names of the suits and the other with the names of the ranks. Here's a definition for a class that represents a playing card, with these lists of strings as **class variables**, which are variables defined inside a class definition, but not inside a method.

```python
class Card:
    """Represents a standard playing card."""

    suit_names = ['Clubs', 'Diamonds', 'Hearts', 'Spades']
    rank_names = [None, 'Ace', '2', '3', '4', '5', '6', '7',
                  '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
```

The first element of `rank_names` is `None` because there is no card with rank zero. By including `None` as a place-keeper, we get a list with the nice property that the index `2` maps to the string `'2'`, and so on.

Class variables are associated with the class, rather than an instance of the class, so we can access them like this.

```text
>>> Card.suit_names
['Clubs', 'Diamonds', 'Hearts', 'Spades']
```

We can use `suit_names` to look up a suit and get the corresponding string.

```text
>>> Card.suit_names[0]
'Clubs'
```

And `rank_names` to look up a rank.

```text
>>> Card.rank_names[11]
'Jack'
```

## Card attributes

Here's an `__init__` method for the `Card` class — it takes `suit` and `rank` as parameters and assigns them to attributes with the same names.

```python
class Card:
    # ... the class docstring and class variables shown above ...

    def __init__(self, suit: int, rank: int) -> None:
        self.suit = suit
        self.rank = rank
```

As in [Chapter 16](../chapter16/reading-16-classes-and-methods.md), the comment stands for the code you already have: add the new method to your own copy of the class and run the file, rather than typing the shortened class into the REPL.

Now we can create a `Card` object like this.

```text
>>> queen = Card(1, 12)
```

We can use the new instance to access the attributes.

```text
>>> queen.suit, queen.rank
(1, 12)
```

It is also legal to use the instance to access the class variables.

```text
>>> queen.suit_names
['Clubs', 'Diamonds', 'Hearts', 'Spades']
```

But if you use the class name, it is clearer that they are class variables, not attributes.

## Printing cards

Here's a `__str__` method for `Card` objects.

```python
class Card:
    # ... __init__ from earlier in this chapter ...

    def __str__(self) -> str:
        rank_name = Card.rank_names[self.rank]
        suit_name = Card.suit_names[self.suit]
        return f'{rank_name} of {suit_name}'
```

When we print a `Card`, Python calls the `__str__` method to get a human-readable representation of the card.

```text
>>> print(queen)
Queen of Diamonds
```

Every `Card` instance has its own `suit` and `rank` attributes, but there is only one `Card` class object, and only one copy of the class variables `suit_names` and `rank_names`.

## Comparing cards

Suppose we create a second `Card` object with the same suit and rank.

```text
>>> queen2 = Card(1, 12)
>>> print(queen2)
Queen of Diamonds
```

If we use the `==` operator to compare them, it checks whether `queen` and `queen2` refer to the same object.

```text
>>> queen == queen2
False
```

They don't, so it returns `False`. We can change this behavior by defining the special method `__eq__`.

```python
class Card:
    # ... __init__ and __str__ from earlier in this chapter ...

    def __eq__(self, other: object) -> bool:
        return self.suit == other.suit and self.rank == other.rank
```

`__eq__` takes two `Card` objects as parameters and returns `True` if they have the same suit and rank, even if they are not the same object. In other words, it checks whether they are equivalent, even if they are not identical.

When we use the `==` operator with `Card` objects, Python calls the `__eq__` method.

```text
>>> queen == queen2
True
```

As a second test, let's create a card with the same suit and a different rank.

```text
>>> six = Card(1, 6)
>>> print(six)
6 of Diamonds
```

We can confirm that `queen` and `six` are not equivalent.

```text
>>> queen == six
False
```

If we use the `!=` operator, Python invokes a special method called `__ne__`, if it exists. Otherwise it invokes `__eq__` and inverts the result — so if `__eq__` returns `True`, the result of the `!=` operator is `False`.

```text
>>> queen != queen2
False

>>> queen != six
True
```

Now suppose we want to compare two cards to see which is bigger. If we use one of the relational operators without defining `__lt__`, we get a `TypeError`.

```text
>>> queen < queen2
TypeError: '<' not supported between instances of 'Card' and 'Card'
```

To change the behavior of the `<` operator, we can define a special method called `__lt__`, which is short for "less than". For the sake of this example, let's assume that suit is more important than rank — so all Spades outrank all Hearts, which outrank all Diamonds, and so on. If two cards have the same suit, the one with the higher rank wins.

To implement this logic, we'll use the following method, which returns a tuple containing a card's suit and rank, in that order.

```python
class Card:
    # ... __init__, __str__, and __eq__ from earlier in this chapter ...

    def to_tuple(self) -> tuple[int, int]:
        return (self.suit, self.rank)
```

We can use this method to write `__lt__`.

```python
class Card:
    # ... __init__, __str__, __eq__, and to_tuple from earlier in this chapter ...

    def __lt__(self, other: object) -> bool:
        return self.to_tuple() < other.to_tuple()
```

Tuple comparison compares the first elements from each tuple, which represent the suits. If they are the same, it compares the second elements, which represent the ranks.

Now if we use the `<` operator, it invokes the `__lt__` method.

```text
>>> six < queen
True
```

If we use the `>` operator, it invokes a special method called `__gt__`, if it exists. Otherwise it invokes `__lt__` with the arguments in the opposite order.

```text
>>> queen < queen2
False

>>> queen > queen2
False
```

Finally, if we use the `<=` operator, it invokes a special method called `__le__`.

```python
class Card:
    # ... __lt__ and the other methods from earlier in this chapter ...

    def __le__(self, other: object) -> bool:
        return self.to_tuple() <= other.to_tuple()
```

So we can check whether one card is less than or equal to another.

```text
>>> queen <= queen2
True

>>> queen <= six
False
```

If we use the `>=` operator, it uses `__ge__` if it exists. Otherwise, it invokes `__le__` with the arguments in the opposite order.

```text
>>> queen >= six
True
```

As we have defined them, these methods are complete in the sense that we can compare any two `Card` objects, and consistent in the sense that results from different operators don't contradict each other. With these two properties, we can say that `Card` objects are **totally ordered**. And that means, as we'll see soon, that they can be sorted.

## Decks

Now that we have objects that represent cards, let's define objects that represent decks. The following is a class definition for `Deck` with an `__init__` method that takes a list of `Card` objects as a parameter and assigns it to an attribute called `cards`.

```python
class Deck:
    def __init__(self, cards: list["Card"]) -> None:
        self.cards = cards
```

To create a list that contains the 52 cards in a standard deck, we'll use the following static method.

```python
@staticmethod
def make_cards() -> list["Card"]:
    """Create a list of all 52 playing cards."""
    cards = []
    for suit in range(4):
        for rank in range(2, 15):
            card = Card(suit, rank)
            cards.append(card)
    return cards
```

The `@staticmethod` decorator tells Python that `make_cards` doesn't need `self` — it works like a regular function, but lives inside the class for organizational clarity. We call it via the class name, `Deck.make_cards()`.

In `make_cards`, the outer loop enumerates the suits from `0` to `3`. The inner loop enumerates the ranks from `2` to `14` — where `14` represents an Ace that outranks a King. Each iteration creates a new `Card` with the current suit and rank, and appends it to `cards`.

Here's how we make a list of cards and a `Deck` object that contains it.

```text
>>> cards = Deck.make_cards()
>>> deck = Deck(cards)
>>> len(deck.cards)
52
```

It contains 52 cards, as intended.

## Printing the deck

Here is a `__str__` method for `Deck`.

```python
class Deck:
    # ... __init__ and make_cards from earlier in this chapter ...

    def __str__(self) -> str:
        res = []
        for card in self.cards:
            res.append(str(card))
        return '\n'.join(res)
```

This method demonstrates an efficient way to accumulate a large string — building a list of strings and then using the string method `join`.

We'll test this method with a deck that only contains two cards.

```text
>>> small_deck = Deck([queen, six])
```

If we call `str`, it invokes `__str__`.

```text
>>> str(small_deck)
'Queen of Diamonds\n6 of Diamonds'
```

When we display a string, it shows the "representational" form of the string, which represents a newline with the sequence `\n`. However, if we print the result, the newline is rendered as whitespace.

```text
>>> print(small_deck)
Queen of Diamonds
6 of Diamonds
```

So the cards appear on separate lines.

## Add, remove, shuffle and sort

To deal cards, we would like a method that removes a card from the deck and returns it. The list method `pop` provides a convenient way to do that.

```python
class Deck:
    # ... __init__, make_cards, and __str__ from earlier in this chapter ...

    def take_card(self) -> "Card":
        return self.cards.pop()
```

Here's how we use it.

```text
>>> card = deck.take_card()
>>> print(card)
Ace of Spades
```

We can confirm that there are 51 cards left in the deck.

```text
>>> len(deck.cards)
51
```

To add a card, we can use the list method `append`.

```python
class Deck:
    # ... __init__, __str__, and take_card from earlier in this chapter ...

    def put_card(self, card: "Card") -> None:
        self.cards.append(card)
```

As an example, we can put back the card we just popped.

```text
>>> deck.put_card(card)
>>> len(deck.cards)
52
```

To shuffle the deck, we can use the `shuffle` function from the `random` module.

```python
import random

class Deck:
    # ... __init__, __str__, take_card, and put_card from earlier in this chapter ...

    def shuffle(self) -> None:
        random.shuffle(self.cards)
```

If we shuffle the deck and print the first few cards, we can see that they are in no apparent order.

```text
>>> random.seed(3)
>>> deck.shuffle()
>>> for card in deck.cards[:4]:
...     print(card)
2 of Diamonds
4 of Hearts
5 of Clubs
8 of Diamonds
```

Note that the seed makes the shuffle order repeatable, not universal — the exact order depends on your Python version.

To sort the cards, we can use the list method `sort`, which sorts the elements "in place" — that is, it modifies the list rather than creating a new list.

```python
class Deck:
    # ... shuffle and the other methods from earlier in this chapter ...

    def sort(self) -> None:
        self.cards.sort()
```

When we invoke `sort`, it uses the `__lt__` method to compare cards.

```text
>>> deck.sort()
>>> for card in deck.cards[:4]:
...     print(card)
2 of Clubs
3 of Clubs
4 of Clubs
5 of Clubs
```

In this example, `Deck.sort` doesn't do anything other than invoke `list.sort`. Passing along responsibility like this is called **delegation**.

## Parents and children

Inheritance is the ability to define a new class that is a modified version of an existing class. As an example, let's say we want a class to represent a "hand", that is, the cards held by one player.

- A hand is similar to a deck — both are made up of a collection of cards, and both require operations like adding and removing cards.
- A hand is also different from a deck — there are operations we want for hands that don't make sense for a deck. For example, in poker we might compare two hands to see which one wins. In bridge, we might compute a score for a hand in order to make a bid.

This relationship between classes — where one is a specialized version of another — lends itself to inheritance.

To define a new class that is based on an existing class, we put the name of the existing class in parentheses.

```python
class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards = []
```

This definition indicates that `Hand` inherits from `Deck`, which means that `Hand` objects can access methods defined in `Deck`, like `take_card` and `put_card`.

`Hand` also inherits `__init__` from `Deck`, but if we define `__init__` in the `Hand` class, it overrides the one in the `Deck` class. This version of `__init__` takes an optional string as a parameter, and always starts with an empty list of cards.

When we create a `Hand`, Python invokes this method, not the one in `Deck` — which we can confirm by checking that the result has a `label` attribute.

```text
>>> hand = Hand('player 1')
>>> hand.label
'player 1'
```

To deal a card, we can use `take_card` to remove a card from a `Deck`, and `put_card` to add the card to a `Hand`.

```text
>>> deck = Deck(cards)
>>> card = deck.take_card()
>>> hand.put_card(card)
>>> print(hand)
Ace of Spades
```

Let's encapsulate this code in a `Deck` method called `move_cards`.

```python
class Deck:
    # ... the other methods from earlier in this chapter ...

    def move_cards(self, other: Deck, num: int) -> None:
        """Move num cards from this deck to another deck or hand."""
        for i in range(num):
            card = self.take_card()
            other.put_card(card)
```

This method is polymorphic — that is, it works with more than one type: `self` and `other` can be either a `Hand` or a `Deck`. So we can use this method to deal cards from a `Deck` to a `Hand`, from one `Hand` to another, or from a `Hand` back to a `Deck`.

When a new class inherits from an existing one, the existing one is called the **parent** and the new class is called the **child**. In general:

- Instances of the child class should have all of the attributes of the parent class, but they can have additional attributes.
- The child class should have all of the methods of the parent class, but it can have additional methods.
- If a child class overrides a method from the parent class, the new method should take the same parameters and return a compatible result.

This set of rules is called the "Liskov substitution principle" after computer scientist Barbara Liskov.

If you follow these rules, any function or method designed to work with an instance of a parent class, like a `Deck`, will also work with instances of a child class, like `Hand`. If you violate these rules, your code will collapse like a house of cards (sorry).

## Specialization

Let's make a class called `BridgeHand` that represents a hand in bridge — a widely played card game. We'll inherit from `Hand` and add a new method called `high_card_point_count` that evaluates a hand using a "high card point" method, which adds up points for the high cards in the hand.

Here's a class definition that contains as a class variable a dictionary that maps from card names to their point values.

```python
class BridgeHand(Hand):
    """Represents a bridge hand."""

    hcp_dict = {
        'Ace': 4,
        'King': 3,
        'Queen': 2,
        'Jack': 1,
    }

    def high_card_point_count(self) -> int:
        count = 0
        for card in self.cards:
            rank_name = Card.rank_names[card.rank]
            count += BridgeHand.hcp_dict.get(rank_name, 0)
        return count
```

Given the rank of a card, like `12`, we can use `Card.rank_names` to get the string representation of the rank, and then use `hcp_dict` to get its score.

```text
>>> rank = 12
>>> rank_name = Card.rank_names[rank]
>>> score = BridgeHand.hcp_dict.get(rank_name, 0)
>>> rank_name, score
('Queen', 2)
```

The following method loops through the cards in a `BridgeHand` and adds up their scores. To test it, we'll deal a hand with five cards — a bridge hand usually has thirteen, but it's easier to test code with small examples.

```text
>>> cards = Deck.make_cards()
>>> deck = Deck(cards)
>>> random.seed(3)
>>> hand = BridgeHand('player 2')
>>> deck.shuffle()
>>> deck.move_cards(hand, 5)
>>> print(hand)
4 of Diamonds
King of Hearts
10 of Hearts
10 of Clubs
Queen of Diamonds
```

And here is the total score for the King and Queen.

```text
>>> hand.high_card_point_count()
5
```

`BridgeHand` inherits the variables and methods of `Hand` and adds a class variable and a method that are specific to bridge. This way of using inheritance is called **specialization** because it defines a new class that is specialized for a particular use, like playing bridge.

## Debugging

Inheritance is a useful feature. Some programs that would be repetitive without inheritance can be written more concisely with it. Also, inheritance can facilitate code reuse, since you can customize the behavior of a parent class without having to modify it. In some cases, the inheritance structure reflects the natural structure of the problem, which makes the design easier to understand.

On the other hand, inheritance can make programs difficult to read. When a method is invoked, it is sometimes not clear where to find its definition — the relevant code may be spread across several modules.

Any time you are unsure about the flow of execution through your program, the simplest solution is to add print statements at the beginning of the relevant methods. If `Deck.shuffle` prints a message that says something like `Running Deck.shuffle`, then as the program runs it traces the flow of execution.

As an alternative, you could use the following function, which takes an object and a method name (as a string) and returns the class that provides the definition of the method.

```python
def find_defining_class(obj: object, method_name: str) -> str | type:
    """Find the class where the given method is defined."""
    for typ in type(obj).mro():
        if method_name in vars(typ):
            return typ
    return f'Method {method_name} not found.'
```

`find_defining_class` uses the `mro` method to get the list of class objects (types) that will be searched for methods. "MRO" stands for "method resolution order", which is the sequence of classes Python searches to "resolve" a method name — that is, to find the function object the name refers to.

As an example, let's instantiate a `BridgeHand` and then find the defining class of `shuffle`.

```text
>>> hand = BridgeHand('player 3')
>>> find_defining_class(hand, 'shuffle')
<class '__main__.Deck'>
```

The `shuffle` method for the `BridgeHand` object is the one in `Deck`. The `high_card_point_count` method is defined in `BridgeHand` itself.

```text
>>> find_defining_class(hand, 'high_card_point_count')
<class '__main__.BridgeHand'>
```

And here is the full method resolution order for a `BridgeHand`:

```text
>>> type(hand).mro()
[<class '__main__.BridgeHand'>, <class '__main__.Hand'>,
 <class '__main__.Deck'>, <class 'object'>]
```

## Glossary

**inheritance:**
The ability to define a new class that is a modified version of a previously defined class.

**encode:**
To represent one set of values using another set of values by constructing a mapping between them.

**class variable:**
A variable defined inside a class definition, but not inside any method.

**totally ordered:**
A set of objects is totally ordered if we can compare any two elements and the results are consistent.

**delegation:**
When one method passes responsibility to another method to do most or all of the work.

**parent class:**
A class that is inherited from.

**child class:**
A class that inherits from another class.

**specialization:**
A way of using inheritance to create a new class that is a specialized version of an existing class.

## Code Exploration

If you want to see all the concepts from this chapter in action, run the example programs in the [`examples/`](examples/) folder, framed as the weekly card table: [`the_deck.py`](examples/the_deck.py) shows the `Card` and `Deck` classes with the comparison operators, a seeded shuffle, and a summary report; [`four_hands.py`](examples/four_hands.py) shows the class hierarchy `Deck` → `Hand` → `BridgeHand`, `isinstance` checks, and polymorphic card dealing; and [`who_says_so.py`](examples/who_says_so.py) shows MRO-based debugging with `find_defining_class` — which class in the chain answers when the one in front of you has no rule for it. The examples do not contain the exercise solutions — work through the exercises below on your own first.

## Exercises

### Virtual assistant exercises

These short exercises are best done by talking to your coding assistant. Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about the concepts in this chapter precisely.

1. **OOP pros and cons.** Ask about the pros and cons of object-oriented programming, what "favor composition over inheritance" means, the Liskov substitution principle, and whether Python is truly object-oriented.
2. **Totally ordered sets.** Ask "What are the requirements for a set to be totally ordered?" and connect the answer to the comparison methods you defined on `Card` (`__eq__`, `__lt__`, `__le__`, …).
3. **Debugging the Kangaroo bug.** Ask "What's wrong with the following program?" and paste in the `Kangaroo` class with the mutable default argument.

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: `Trick.find_winner`

In contract bridge, a "trick" is a round of play in which each of four players plays one card. To represent those cards, we'll define a class that inherits from `Deck`.

```python
class Trick(Deck):
    """Represents a trick in contract bridge."""
```

As an example, consider this trick, where the first player leads with the 3 of Diamonds, which means that Diamonds are the "led suit". The second and third players "follow suit", which means they play a card with the led suit. The fourth player plays a card of a different suit, which means they cannot win the trick. So the winner of this trick is the third player, because they played the highest card in the led suit.

```text
>>> cards = [Card(1, 3),
...          Card(1, 10),
...          Card(1, 12),
...          Card(2, 13)]
>>> trick = Trick(cards)
>>> print(trick)
3 of Diamonds
10 of Diamonds
Queen of Diamonds
King of Hearts
```

Write a `Trick` method called `find_winner` that loops through the cards in the `Trick` and returns the index of the card that wins.

Open [`exercises/ex01_find_winner.py`](exercises/ex01_find_winner.py) and complete the method. Its doctests include the example above — the index of the winning card is `2` — plus a trick where no one follows the led suit.

### Exercise 2: `PokerHand.has_flush`

The next few exercises ask you to write methods that classify poker hands. We'll use a `PokerHand` class to represent poker hands. It provides two methods that will help with the exercises. `get_suit_counts` loops through the cards in the `PokerHand`, counts the number of cards in each suit, and returns a dictionary that maps from each suit code to the number of times it appears. `get_rank_counts` does the same thing with the ranks of the cards.

Write a method called `has_flush` that checks whether a hand has a "flush" — that is, whether it contains at least five cards of the same suit.

Open [`exercises/ex02_has_flush.py`](exercises/ex02_has_flush.py) and complete the method. The file includes the `PokerHand` class with the two helpers, and its doctests use a hand of five Clubs (which contains a flush) and a hand with three Clubs and two other suits (which doesn't).

### Exercise 3: `PokerHand.has_straight`

Write a method called `has_straight` that checks whether a hand contains a straight, which is a set of five cards with consecutive ranks. For example, if a hand contains ranks `5`, `6`, `7`, `8`, and `9`, it contains a straight.

An Ace can come before a two or after a King, so `Ace`, `2`, `3`, `4`, `5` is a straight and so is `10`, `Jack`, `Queen`, `King`, `Ace`. But a straight cannot "wrap around", so `King`, `Ace`, `2`, `3`, `4` is not a straight.

Open [`exercises/ex03_has_straight.py`](exercises/ex03_has_straight.py) and complete the method. The file starts from an outline with the Ace-counting lines already in place, and its doctests use a 10-to-Ace hand (a straight) and the mixed hand from the previous exercise (not a straight).

### Exercise 4: `PokerHand.has_straightflush`

A hand has a straight flush if it contains a set of five cards that are both a straight and a flush — that is, five cards of the same suit with consecutive ranks. Write a `PokerHand` method that checks whether a hand has a straight flush.

Open [`exercises/ex04_has_straightflush.py`](exercises/ex04_has_straightflush.py) and complete the method (the file includes a working `has_straight` from Exercise 3).

Note that it is not enough to check whether a hand has a straight and a flush. To see why, consider a hand containing `2 of Clubs`, `3 of Clubs`, `4 of Hearts`, `5 of Spades`, `7 of Clubs`, `6 of Clubs`, and `9 of Clubs`: it contains a straight and a flush, but they are not the same five cards. The file's doctests include this hand, along with the 10-to-Ace Clubs hand (a straight flush) and the mixed hand.

### Exercise 5: `PokerHand.check_sets` and `has_pair`

A poker hand has a pair if it contains two or more cards with the same rank. We'll start by writing a general-purpose method called `check_sets` that checks whether a hand contains sets of cards with specific sizes. Then we'll use it to write `has_pair`.

`check_sets` takes a variable number of arguments (using `*need_list`) that specify the sizes of sets to look for: `check_sets(2)` checks for at least one pair; `check_sets(3, 2)` checks for three-of-a-kind and a pair. You'll need to figure out how to use `get_rank_counts` to implement this.

Open [`exercises/ex05_check_sets.py`](exercises/ex05_check_sets.py) and complete the method. `has_pair` is already written in the file — it composes `check_sets`. Its doctests use a hand with a pair of 2s, the mixed hand, and the 10-to-Ace hand.

### Exercise 6: `PokerHand.has_full_house`

A hand has a full house if it contains three cards of one rank and two cards of another rank. Write a `PokerHand` method that checks whether a hand has a full house.

Open [`exercises/ex06_has_full_house.py`](exercises/ex06_has_full_house.py) and complete the method (the file includes a working `check_sets` from Exercise 5 — a full house is a set of three and a set of two). Its doctests build on the previous exercises' hands: the mixed hand, the hand with a pair of 2s, and a "boat" that adds two more cards to make three 2s and two 3s.

### Exercise 7: Kangaroo (cautionary tale)

This exercise is a cautionary tale about a common error that can be difficult to debug.

Open [`exercises/ex07_kangaroo.py`](exercises/ex07_kangaroo.py) and run it. It contains a `Kangaroo` class — a marsupial whose pouch holds other objects — and a `main` block that creates two `Kangaroo` objects with the names `'Kanga'` and `'Roo'`:

```python
kanga = Kangaroo('Kanga')
roo = Kangaroo('Roo')

kanga.put_in_pouch('wallet')
kanga.put_in_pouch('car keys')
kanga.put_in_pouch(roo)
```

If we print `kanga`, it seems like everything worked.

```text
Kanga has pouch contents:
    'wallet'
    'car keys'
    <__main__.Kangaroo object at 0x...>
```

But what happens if we print `roo`?

```text
Roo has pouch contents:
    'wallet'
    'car keys'
    <__main__.Kangaroo object at 0x...>
```

Roo's pouch contains the same contents as Kanga's, including a reference to `roo`!

See if you can figure out what went wrong. Then ask your coding assistant, "What's wrong with the following program?" and paste in the definition of `Kangaroo`.

---

← [Chapter 17: Classes and Objects](../chapter17/reading-17-classes-and-objects.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 19: Python Extras →](../chapter19/reading-19-python-extras.md)

## Attribution

Adapted from Chapter 17 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
