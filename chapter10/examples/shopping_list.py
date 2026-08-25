"""Interactive shopping list manager.

Chapter 10 worked example: the list methods `append`, `remove`, `pop`,
`index`, and `count`, plus membership tests with `in`, wrapped in
small functions that mutate the list passed in as a parameter —
the chapter's "lists are mutable, and so are their arguments" idea.

Run:

    python3 examples/shopping_list.py

Type `done` to finish and see the summary.
"""


def add_item(items: list[str], item: str) -> None:
    """Add item to the list, skipping duplicates."""
    if item in items:
        print('"' + item + '" is already on the list.')
    else:
        items.append(item)
        print('Added "' + item + '".')


def remove_item(items: list[str], item: str) -> None:
    """Remove the first occurrence of item from the list."""
    if item in items:
        items.remove(item)
        print('Removed "' + item + '".')
    else:
        print('"' + item + '" is not on the list.')


def find_item(items: list[str], item: str) -> None:
    """Report the 0-based position of item on the list."""
    if item in items:
        print('"' + item + '" is at position ' + str(items.index(item)) + '.')
    else:
        print('"' + item + '" is not on the list.')


def print_summary(items: list[str]) -> None:
    """Print a numbered summary of the list."""
    if len(items) == 0:
        print('Summary: the list is empty.')
        return
    print('Summary: ' + str(len(items)) + ' item(s) on the list')
    for index in range(len(items)):
        print('  ' + str(index + 1) + '. ' + items[index])


def main() -> None:
    """Run the command loop until the user types done."""
    items: list[str] = []
    print('Shopping list manager')
    print('Commands: add, remove, pop, find, count, done')
    while True:
        command = input('> ').strip().lower()
        if command == 'done':
            break
        elif command == 'add':
            item = input('Item: ').strip()
            if item != '':
                add_item(items, item)
            else:
                print('No item entered.')
        elif command == 'remove':
            item = input('Item: ').strip()
            if item != '':
                remove_item(items, item)
            else:
                print('No item entered.')
        elif command == 'pop':
            if len(items) == 0:
                print('The list is empty; nothing to pop.')
            else:
                removed = items.pop()
                print('Popped "' + removed + '" from the end of the list.')
        elif command == 'find':
            item = input('Item: ').strip()
            if item != '':
                find_item(items, item)
            else:
                print('No item entered.')
        elif command == 'count':
            item = input('Item: ').strip()
            if item != '':
                print('"' + item + '" appears ' + str(items.count(item)) + ' time(s).')
            else:
                print('No item entered.')
        else:
            print('Unknown command. Try: add, remove, pop, find, count, done')
    print_summary(items)


if __name__ == '__main__':
    main()
