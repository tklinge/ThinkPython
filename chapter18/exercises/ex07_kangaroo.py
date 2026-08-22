"""
Exercise: Kangaroo (cautionary tale).

This exercise is a cautionary tale about a common error that can be
difficult to debug. Consider the Kangaroo class below — a class whose
pouch contains other objects.

__init__ takes two parameters: name is required, but contents is
optional — if it's not provided, the default value is an empty list.

__str__ returns a string representation of the object that includes
the name and the contents of the pouch.

put_in_pouch takes any object and appends it to contents.

Run this file, then study the output: why does roo's pouch contain
the same contents as kanga's — including a reference to roo itself?
See if you can figure out what went wrong.

Then ask your coding assistant, "What's wrong with the following
program?" and paste in the definition of Kangaroo.
"""


class Kangaroo:
    """A Kangaroo is a marsupial."""

    def __init__(self, name: str, contents: list[object] = []) -> None:
        """Initialize the pouch contents.

        name: string
        contents: initial pouch contents.
        """
        self.name = name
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


def main() -> None:
    """Reproduce the surprise from the reading."""
    kanga = Kangaroo('Kanga')
    roo = Kangaroo('Roo')

    kanga.put_in_pouch('wallet')
    kanga.put_in_pouch('car keys')
    kanga.put_in_pouch(roo)

    print(kanga)
    print()
    print(roo)


if __name__ == '__main__':
    main()
