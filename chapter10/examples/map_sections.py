"""Treasure map sections: slice a long map and learn copy vs. alias.

Chapter 10 worked example. A treasure map is a long list of waypoint
markers. The example uses *slices* to split the map into sections, and
shows the difference the chapter draws between a slice (a copy — safe to
redraw) and an alias (the same object — changes are shared):

- ``map_sections`` splits the map into sections of at most ``size``
  markers (each section is a slice, so it is a brand-new list).
- ``section_count`` reports how many sections a map has at a size.
- The ``__main__`` block redraws one section (a copy) and shows the
  original map is untouched, then aliases the map and shows that a
  change through the alias changes the original too.

Run:

    python3 examples/map_sections.py
"""


def map_sections(map_data: list[int], size: int) -> list[list[int]]:
    """Split map_data into sections of at most ``size`` markers.

    Each section is made with a slice, so it is a new list: changing a
    section never changes map_data.

    >>> map_sections([1, 2, 3, 4, 5, 6, 7], 3)
    [[1, 2, 3], [4, 5, 6], [7]]
    >>> map_sections([1, 2, 3, 4], 10)
    [[1, 2, 3, 4]]
    """
    sections: list[list[int]] = []
    for start in range(0, len(map_data), size):
        sections.append(map_data[start:start + size])
    return sections


def section_count(map_data: list[int], size: int) -> int:
    """Return how many sections map_data splits into at the given size.

    >>> section_count([1, 2, 3, 4, 5, 6, 7], 3)
    3
    >>> section_count([1, 2, 3, 4], 10)
    1
    """
    return len(map_sections(map_data, size))


if __name__ == '__main__':
    map_data = list(range(1, 21))
    print('Your treasure map (' + str(len(map_data)) + ' waypoint markers):')
    print('  ' + str(map_data))

    print('\n--- Sections of 5 markers ---')
    sections = map_sections(map_data, 5)
    for section in sections:
        print('  section: ' + str(section))
    print('section_count(map_data, 5) = ' + str(section_count(map_data, 5)))
    print('section_count(map_data, 7) = ' + str(section_count(map_data, 7)))
    print('section_count(map_data, 21) = ' + str(section_count(map_data, 21)))

    print('\n--- A slice is a copy: redraw one section safely ---')
    first_section = sections[0]
    first_section[0] = 0  # cross out a marker on the copy
    print('After first_section[0] = 0:')
    print('  first_section = ' + str(first_section))
    print('  map_data[0] = ' + str(map_data[0]) + '   (the original map is untouched)')

    print('\n--- An alias is the same map: a change is shared ---')
    alias = map_data
    alias[0] = 999  # a smuggler marks the real map
    print('alias = map_data, then alias[0] = 999')
    print('  map_data is alias: ' + str(map_data is alias))
    print('  map_data[0] = ' + str(map_data[0]) + '   (the original map changed!)')
    copy = map_data[:]
    copy[1] = 0
    print('copy = map_data[:], then copy[1] = 0')
    print('  copy[1] = ' + str(copy[1]) + ', map_data[1] = ' + str(map_data[1])
          + '   (the copy is independent)')
