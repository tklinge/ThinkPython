"""Who says so? — the method resolution order, at the table (Chapter 18).

When somebody at the table asks a rule question and the game in front of
you has no rule written down, you ask the game above it: bridge is a
trick game, a trick game is a card game, a card game is a game, and
*somebody* in that chain has an answer -- and if two of them do, the
nearest one wins. That walk is the **method resolution order** (MRO), and
it is where "but I didn't define that method!" bugs are settled.

`find_defining_class` (from the chapter's reading) makes the walk visible:
it iterates `type(obj).mro()` and reports the first class whose `vars()`
dict actually contains the name. Here it is pointed at a small hierarchy
of games -- `Game` -> `CardGame` -> `TrickGame` -- chosen so that the
three cases you need to recognise all show up:

- a method inherited from the **root** (`describe` in `Game`... until
  `TrickGame` overrides it),
- one defined two levels up but **skipping the parent in between**
  (`describe` before the override),
- one overridden in the **middle** of the chain (`opening_lead`).

Run from anywhere:

    python3 examples/who_says_so.py
"""


class Game:
    """A very simple game: it has a name and can be described."""

    def __init__(self, name: str) -> None:
        """Initialize the game with the name it is played under."""
        self.name = name

    def describe(self) -> str:
        """Return a short description of the game."""
        return f'{self.name} is a game.'

    def opening_lead(self) -> str:
        """Return who leads first, in the general case."""
        return f'{self.name}: whoever is dealer leads.'


class CardGame(Game):
    """A game played with a deck of cards, which gets shuffled first."""

    def shuffle_first(self) -> str:
        """Return the shuffling instruction."""
        return f'{self.name} is shuffled before the deal.'

    def opening_lead(self) -> str:
        """Override the general rule: at a card table the youngest leads."""
        return f'{self.name}: youngest hand leads.'


class TrickGame(CardGame):
    """A card game played in tricks, which describes itself properly."""

    def trump(self) -> str:
        """Return which suit wins a trick."""
        return f'{self.name}: the highest card of the led suit wins the trick.'

    def describe(self) -> str:
        """Override the *grandparent's* description, skipping the parent."""
        return f'{self.name} is a trick game.'


def find_defining_class(obj: object, method_name: str) -> str | type:
    """Return the class in obj's MRO that defines method_name,
    or a message if no class in the MRO defines it.

    >>> find_defining_class(TrickGame('Bridge'), 'shuffle_first') is CardGame
    True
    >>> find_defining_class(TrickGame('Bridge'), 'nobody_says')
    'Method nobody_says not found.'
    """
    for typ in type(obj).mro():
        if method_name in vars(typ):
            return typ
    return f'Method {method_name} not found.'


def inspect(obj: object, method_names: list[str]) -> None:
    """Report the MRO and, for each name, where the method is defined."""
    print(f'{obj.name!r} ({type(obj).__name__})')
    mro = ', '.join(cls.__name__ for cls in type(obj).mro())
    print(f'  MRO: {mro}')
    for name in method_names:
        defining = find_defining_class(obj, name)
        where = defining.__name__ if isinstance(defining, type) else defining
        print(f'  {name!r} is defined in: {where}')
    print()


if __name__ == '__main__':
    bridge = TrickGame('Bridge')
    # __init__ and opening_lead come from up the chain, trump from the class
    # itself, describe is overridden here even though CardGame never had one.
    inspect(bridge, ['__init__', 'describe', 'opening_lead', 'shuffle_first',
                     'trump', 'nonexistent'])
    print(bridge.describe())
    print(bridge.opening_lead())
    print(bridge.trump())
    print('\nNearest answer wins -- and object() at the end answers the rest.')
