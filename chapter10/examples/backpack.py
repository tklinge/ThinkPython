"""Dungeon backpack: manage the loot you carry on a treasure hunt.

Chapter 10 worked example. Your backpack is a *list*, and each command
shows off a list method you just learned, applied to the list passed in
as a function argument (the chapter's "lists are mutable, and so are
their arguments" idea):

- ``take``  -> ``append``  (pick up a piece of loot)
- ``toss``  -> ``remove``  (drop the first copy of an item)
- ``grab``  -> ``pop``     (take the piece you found most recently)
- ``where`` -> ``index``   (find where an item is)
- ``gems``  -> ``count``   (how many copies do you have?)
- ``have``  -> ``in``      (do you have an item at all?)

Run:

    python3 examples/backpack.py

Type ``done`` to finish and see your loot summary. (``Ctrl-D`` also stops the
prompt, but it does so by ending the input stream, which Python reports as an
``EOFError`` — ``done`` is the tidy exit. Catching that neatly takes
``try``/``except``, which this book doesn't teach; the Chapter 14 example
``holdings_config.py`` is the first place you'll see it used.)
"""


def take_item(backpack: list[str], item: str) -> None:
    """Add item to the backpack, skipping duplicates."""
    if item in backpack:
        print('You already have "' + item + '".')
    else:
        backpack.append(item)
        print('Picked up "' + item + '".')


def toss_item(backpack: list[str], item: str) -> None:
    """Drop the first copy of item from the backpack."""
    if item in backpack:
        backpack.remove(item)
        print('Tossed "' + item + '".')
    else:
        print('You do not have "' + item + '".')


def where_is(backpack: list[str], item: str) -> None:
    """Report the 0-based position of item in the backpack."""
    if item in backpack:
        print('"' + item + '" is at position ' + str(backpack.index(item)) + '.')
    else:
        print('You do not have "' + item + '".')


def print_summary(backpack: list[str]) -> None:
    """Print a numbered summary of the loot in the backpack."""
    if len(backpack) == 0:
        print('Summary: your backpack is empty.')
        return
    print('Summary: ' + str(len(backpack)) + ' piece(s) of loot')
    for index in range(len(backpack)):
        print('  ' + str(index + 1) + '. ' + backpack[index])


def main() -> None:
    """Run the command loop until the user types done."""
    backpack: list[str] = []
    print('Dungeon backpack — treasure hunt inventory')
    print('Commands: take, toss, grab, where, gems, have, done')
    while True:
        command = input('> ').strip().lower()
        if command == 'done':
            break
        elif command == 'take':
            item = input('Loot: ').strip()
            if item != '':
                take_item(backpack, item)
            else:
                print('No item entered.')
        elif command == 'toss':
            item = input('Loot: ').strip()
            if item != '':
                toss_item(backpack, item)
            else:
                print('No item entered.')
        elif command == 'grab':
            if len(backpack) == 0:
                print('Your backpack is empty; nothing to grab.')
            else:
                grabbed = backpack.pop()
                print('Grabbed "' + grabbed + '" (the last thing you found).')
        elif command == 'where':
            item = input('Loot: ').strip()
            if item != '':
                where_is(backpack, item)
            else:
                print('No item entered.')
        elif command == 'gems':
            item = input('Loot: ').strip()
            if item != '':
                print('You have ' + str(backpack.count(item))
                      + ' copy(ies) of "' + item + '".')
            else:
                print('No item entered.')
        elif command == 'have':
            item = input('Loot: ').strip()
            if item != '':
                print('Do you have "' + item + '"? ' + str(item in backpack))
            else:
                print('No item entered.')
        else:
            print('Unknown command. Try: take, toss, grab, where, gems, have, done')
    print_summary(backpack)


if __name__ == '__main__':
    main()
