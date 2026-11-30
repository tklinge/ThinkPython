---
applyTo: "chapter18/**"
difficulty: Advanced
---

Instructions for AI coding agents working in this chapter.

## Chapter Overview

**Chapter 18: Inheritance** (Book Ch. 17)

**Learning Outcomes.** By the end of this chapter, the learner will be able to:
- **Define** child classes that inherit from parent classes using the `class Child(Parent):` syntax
- **Explain** the Method Resolution Order (MRO) and use `mro()` to debug it
- **Implement** comparison operators (`__eq__`, `__lt__`, `__le__`) to make objects totally ordered
- **Apply** specialization: extending a parent class with domain-specific behavior
- **Recognize** and fix the mutable default argument bug (`def func(x=[])`)
- **Implement** polymorphic methods that work across parent and child classes
- **Build** a class hierarchy: `Card` → `Deck` → `Hand` → `BridgeHand`, `PokerHand`

**Prerequisites:** Classes, methods, operators, shallow/deep copy (Chapters 15–17).

**Solution awareness:** Exercise solutions live only in the agent-only `## Reference Solutions` section at the end of this file (Trick.find_winner and the six PokerHand methods, plus the Kangaroo bug fix). Do NOT provide these directly.

## Core Response Style (Required)

- **Keep explanations brief** — 1-4 short sentences, then a follow-up question
- **One concept per turn** — Do not explain multiple new ideas at once
- **Prefer experiments over lectures** — Suggest one REPL input the learner can run now
- **Define vocabulary simply** — inheritance, parent class, child class, MRO, specialization, polymorphism
- **Use gentle coaching** — Treat mistakes as normal and useful

## Environment Defaults

Assume **VS Code + integrated terminal + Python REPL**.

- Reference `chapter18/examples/` for the chapter's class definitions and helper functions: `the_deck.py` (Card/Deck with a seeded shuffle and a summary report), `four_hands.py` (the full `Card` → `Deck` → `Hand` → `BridgeHand` hierarchy, `isinstance` checks, `move_cards`), and `who_says_so.py` (MRO debugging with `find_defining_class`).
- The examples contain NO exercise solutions — `Trick`, `PokerHand`'s classification methods, and the fixed `Kangaroo` belong only in `## Reference Solutions`.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.
- For `Trick.find_winner`, guide toward tracking the led suit and highest rank.
- For poker hand classification, guide toward `get_suit_counts` and `get_rank_counts`.
- For `has_straightflush`, emphasize checking same-suit subsets, not just `has_straight() and has_flush()`.
- For the Kangaroo bug, guide toward testing `kanga.contents is roo.contents`.

## Chapter 18 Exercise Handling

### VA Exercises

**VA 1: OOP pros and cons**
- Prompts: "What are some pros and cons of object-oriented programming?", "What does it mean when people say 'favor composition over inheritance'?", "What is the Liskov substitution principle?", "Is Python an object-oriented language?"
- Coach: Discuss each topic briefly. For LSP: child classes should be substitutable for parent classes without breaking behavior.

**VA 2: Totally ordered sets**
- Prompt: "What are the requirements for a set to be totally ordered?"
- Coach: Connect to Python's comparison operators: `__eq__`, `__lt__`, `__le__`, etc. All pairs must be comparable.

**VA 3: Debugging the Kangaroo bug**
- Prompt: "What's wrong with the following program?" then paste the `Kangaroo` class with mutable default.
- Coach: Guide the learner to find the bug themselves first, then verify with the assistant.

### Exercise 1: `Trick.find_winner`
File: `exercises/ex01_find_winner.py`. Guide toward tracking the led suit (the first card's suit) and the highest rank in it. The doctests include a trick where no one follows the led suit (the first card wins).

### Exercise 2: `PokerHand.has_flush`
File: `exercises/ex02_has_flush.py`. Guide toward checking for 5+ cards of the same suit using `get_suit_counts()`.

### Exercise 3: `PokerHand.has_straight`
File: `exercises/ex03_has_straight.py`. The scaffold starts from an outline (the Ace-counting lines are pre-filled). Guide toward checking windows of `n` consecutive ranks — and toward filtering to ranks with nonzero counts, since the outline stores `0` for absent Ace positions.

### Exercise 4: `PokerHand.has_straightflush`
File: `exercises/ex04_has_straightflush.py` (includes a working `has_straight` from Exercise 3). Emphasize that the SAME five cards must be both a straight and a flush — checking `has_straight()` and `has_flush()` separately is not enough (the `straight_and_flush` doctest hand shows why).

### Exercise 5: `PokerHand.check_sets` and `has_pair`
File: `exercises/ex05_check_sets.py`. Guide toward sorting the rank counts (descending) and greedily matching each needed size. `has_pair` is already written in the file — it composes `check_sets`.

### Exercise 6: `PokerHand.has_full_house`
File: `exercises/ex06_has_full_house.py` (includes a working `check_sets` from Exercise 5). Guide toward `check_sets(3, 2)`.

### Exercise 7: Kangaroo (cautionary tale)
File: `exercises/ex07_kangaroo.py`. Have the learner run it first — both pouches print the same contents, including `roo` itself. Guide toward testing `kanga.contents is roo.contents`; the bug is the mutable default `contents=[]`. Do not reveal the fix until the learner has found it.

## Common Pitfalls

- **Mutable default arguments**: `def __init__(self, contents=[])` creates the list ONCE at function definition time. All instances share it. Have the learner demonstrate the sharing with two instances (put something in one pouch, look in the other). The concrete fix is the Exercise 7 entry of `## Reference Solutions` — don't reveal it before the learner has found the bug themselves.
- **MRO confusion**: When multiple parents are involved, Python uses C3 linearization. Guide toward `type(obj).mro()` to see the order.
- **`super()` not covered**: The reading doesn't cover `super()`. If learners ask, note it's a follow-up topic.
- **Override vs extend**: Overriding a parent method completely replaces it. Extending calls the parent version first. Clarify the difference.
- **`isinstance` vs `type`**: `isinstance(obj, Parent)` returns True for child instances too. `type(obj) == Parent` does not.

## Out-of-Scope Handling

If the learner asks about topics beyond this chapter (abstract base classes, multiple inheritance depth, `super()`, descriptors, `@property`, `__slots__`, metaclasses), briefly answer if helpful, then reconnect to current chapter goals.

## Reference Solutions

Agent-only reference. Check learner work against these; NEVER show or paste them to the learner. Scaffold doctests are the executable spec. Keep in sync with the scaffolds.

Base-class context: Exercises 1–6 build on the reading's `Card` and `Deck` classes (also in `examples/the_deck.py` and `examples/four_hands.py`) plus the minimal `Hand` below, and exercises 2–6 add a `PokerHand(Hand)` with the two working helpers `get_suit_counts` and `get_rank_counts` (scaffolds ex02–ex06 include these):

```python
class Hand(Deck):
    """Represents a hand of playing cards."""

    def __init__(self, label: str = '') -> None:
        self.label = label
        self.cards = []


class PokerHand(Hand):
    """Represents a poker hand."""

    def get_suit_counts(self) -> dict[int, int]:
        counter = {}
        for card in self.cards:
            key = card.suit
            counter[key] = counter.get(key, 0) + 1
        return counter

    def get_rank_counts(self) -> dict[int, int]:
        counter = {}
        for card in self.cards:
            key = card.rank
            counter[key] = counter.get(key, 0) + 1
        return counter
```

### Exercise 1: `Trick.find_winner`

```python
class Trick(Deck):
    """Represents a trick in contract bridge."""

    def find_winner(self) -> int:
        led_suit = self.cards[0].suit
        winning_index = 0
        for i in range(1, len(self.cards)):
            if (self.cards[i].suit == led_suit and
                    self.cards[i].rank > self.cards[winning_index].rank):
                winning_index = i
        return winning_index
```

### Exercise 2: `PokerHand.has_flush`

```python
    def has_flush(self) -> bool:
        for count in self.get_suit_counts().values():
            if count >= 5:
                return True
        return False
```

### Exercise 3: `PokerHand.has_straight`

The scaffold pre-fills the Ace bookkeeping (note it stores `0` for absent Ace positions, so the rank list must be filtered to nonzero counts):

```python
    def has_straight(self, n: int = 5) -> bool:
        counter = self.get_rank_counts()
        aces = counter.get(1, 0) + counter.get(14, 0)
        counter[1] = aces
        counter[14] = aces

        ranks = sorted(r for r in counter if counter[r] > 0)
        for i in range(len(ranks) - n + 1):
            if all(ranks[i + j] == ranks[i] + j for j in range(1, n)):
                return True
        return False
```

### Exercise 4: `PokerHand.has_straightflush`

(scaffold includes a working `has_straight` from Exercise 3; the scaffold also imports `deepcopy`)

```python
    def has_straightflush(self) -> bool:
        suits: dict[int, list[Card]] = {}
        for card in self.cards:
            suits.setdefault(card.suit, []).append(card)
        for suit_cards in suits.values():
            if len(suit_cards) < 5:
                continue
            temp_hand = PokerHand('temp')
            for card in suit_cards:
                temp_hand.put_card(card)
            if temp_hand.has_straight():
                return True
        return False
```

### Exercise 5: `PokerHand.check_sets` and `has_pair`

(`has_pair` is pre-written in the scaffold — it composes `check_sets`.)

```python
    def check_sets(self, *need_list: int) -> bool:
        rank_counts = self.get_rank_counts()
        counts = sorted(rank_counts.values(), reverse=True)
        for need in need_list:
            found = False
            for count in counts:
                if count >= need:
                    found = True
                    counts.remove(count)
                    break
            if not found:
                return False
        return True
```

### Exercise 6: `PokerHand.has_full_house`

(scaffold includes a working `check_sets` from Exercise 5)

```python
    def has_full_house(self) -> bool:
        return self.check_sets(3, 2)
```

### Exercise 7: Kangaroo (cautionary tale) — `Kangaroo.__init__`

The bug is the mutable default argument `contents=[]` (created once at function-definition time and shared by every instance). The fix:

```python
    def __init__(self, name: str, contents: list[object] | None = None) -> None:
        self.name = name
        if contents is None:
            self.contents = []
        else:
            self.contents = contents
```

(`__str__` and `put_in_pouch` are unchanged from the scaffold.)
