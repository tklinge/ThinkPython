"""Copy semantics for objects with nested attributes.

Chapter 15 worked example: a small `Sensor` class whose `readings`
attribute is a *list* (a nested object). Shows why aliasing and
`copy.copy` (a shallow copy) leave the nested list shared between the
original and the copy, and how `copy.deepcopy` duplicates the nested
objects too — the case the reading defers to Chapter 17.

Run from anywhere:

    python3 examples/copy_semantics.py
"""

from copy import copy, deepcopy


class Sensor:
    """Represents a temperature sensor.

    Attributes:
        name: str — sensor label
        readings: list[float] — recorded temperatures
    """


def make_sensor(name: str, readings: list[float]) -> Sensor:
    """Create and return a Sensor with the given label and readings.

    >>> s = make_sensor('kitchen', [21.5, 22.0])
    >>> s.name, s.readings
    ('kitchen', [21.5, 22.0])
    """
    sensor = Sensor()
    sensor.name = name
    sensor.readings = readings
    return sensor


if __name__ == '__main__':
    original = make_sensor('kitchen', [21.5, 22.0])
    print(f'original: {original.name}, readings={original.readings}\n')

    # Aliasing: b = a is the SAME object
    alias = original
    alias.readings.append(22.5)
    print(f'alias.readings.append(22.5)  -> original: {original.readings}')

    # Shallow copy: new object, but the nested list is still shared
    original.readings = [21.5, 22.0]
    shallow = copy(original)
    print(f'\nshallow is original: {shallow is original}')
    shallow.readings.append(23.0)
    print(f'shallow.readings.append(23.0) -> original: {original.readings}'
          '  (shared list!)')

    # Deep copy: nested objects are duplicated
    original.readings = [21.5, 22.0]
    deep = deepcopy(original)
    deep.readings.append(23.0)
    print(f'\ndeep.readings.append(23.0)   -> original: {original.readings}'
          '  (unchanged)')
    print(f'deep:                         -> {deep.readings}')
