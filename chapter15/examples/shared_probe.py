"""Shared probe: aliasing, shallow copy, and deep copy at the depot.

Chapter 15 worked example. Everything in this file follows from one
sentence: **assigning an object does not copy it.** Two names can refer to
one object, and then a change made through either one is visible through
the other. The depot has a concrete version of this -- a bay temperature
probe with a list of readings. A second clerk who is given "a copy" and
appends a reading can change the first clerk's probe, which is exactly the
bug the chapter is teaching you to see coming.

Three kinds of "the same", shown in the order the chapter introduces them:

- ``alias = original`` -- not a copy at all: one object, two names.
- ``copy(original)`` -- a new object whose *attributes* are still the same
  objects. Fine for plain values; a trap when an attribute is a list.
- ``deepcopy(original)`` -- a new object with new copies all the way down.

``is`` is how you ask which case you have: it is True when two names point
at one object. The nested-list case is the one the reading defers to
Chapter 17, so it is spelled out here.

Run from anywhere:

    python3 examples/shared_probe.py
"""

from copy import copy, deepcopy


class Probe:
    """Represents a temperature probe clipped to a bay at the depot.

    Attributes:
        name: str — bay label
        readings: list[float] — temperatures recorded so far
    """


def make_probe(name: str, readings: list[float]) -> Probe:
    """Create and return a Probe with the given bay label and readings.

    >>> p = make_probe('bay 4', [21.5, 22.0])
    >>> p.name, p.readings
    ('bay 4', [21.5, 22.0])
    """
    probe = Probe()
    probe.name = name
    probe.readings = readings
    return probe


def average_reading(probe: Probe) -> float:
    """Return the mean of a probe's readings, or 0.0 if it has none.

    Pure: it reads the probe and returns a number, changing nothing.
    Anything that *does* change the probe is the interesting case.

    >>> average_reading(make_probe('bay 4', [20.0, 22.0]))
    21.0
    >>> average_reading(make_probe('cold bay', []))
    0.0
    """
    if len(probe.readings) == 0:
        return 0.0
    return sum(probe.readings) / len(probe.readings)


if __name__ == '__main__':
    original = make_probe('bay 4', [21.5, 22.0])
    print(f'original: {original.name}, readings={original.readings}\n')

    # Aliasing: alias = original is the SAME object
    alias = original
    print(f'alias is original: {alias is original}')
    alias.readings.append(22.5)
    print(f'after alias.readings.append(22.5), original.readings = '
          f'{original.readings}   <-- the other clerk sees it too')

    # Shallow copy: new object, but the nested list is still shared
    original.readings = [21.5, 22.0]
    shallow = copy(original)
    print(f'\nshallow is original: {shallow is original}')
    print(f'shallow.readings is original.readings: '
          f'{shallow.readings is original.readings}   <-- still one list!')
    shallow.readings.append(23.0)
    print(f'after shallow.readings.append(23.0), original.readings = '
          f'{original.readings}')

    # Deep copy: nested objects are duplicated
    original.readings = [21.5, 22.0]
    deep = deepcopy(original)
    print(f'\ndeep.readings is original.readings: '
          f'{deep.readings is original.readings}')
    deep.readings.append(23.0)
    print(f'after deep.readings.append(23.0), original.readings = '
          f'{original.readings}   (unchanged)')
    print(f'deep: {deep.readings}')

    print('\naverages now: original ' + f'{average_reading(original):.1f}'
          + ' vs deep copy ' + f'{average_reading(deep):.1f}'
          + ' -- they have diverged, which is the point of a deep copy.')
