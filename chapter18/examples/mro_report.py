"""MRO inspector — find out where a method is defined (Chapter 18).

When an instance calls a method, Python searches the class and then its
parents in the *method resolution order* (MRO). If a method comes from a
parent, that can be surprising; this little tool makes it visible.

`find_defining_class` (from the chapter's reading) walks `type(obj).mro()`
and reports the first class whose `vars()` dict contains the method name.
Here it is applied to a small vehicle hierarchy so you can compare what
you expected with what Python actually does.
"""


class Vehicle:
    """A very simple vehicle: it has a name and can describe itself."""

    def __init__(self, name: str) -> None:
        self.name = name

    def describe(self) -> str:
        """Return a short description of the vehicle."""
        return f'{self.name} is a vehicle.'

    def drive(self) -> str:
        """Return how the vehicle moves."""
        return f'{self.name} rolls along.'


class Car(Vehicle):
    """A car, which adds the ability to open its doors."""

    def open_door(self) -> str:
        """Return a message about opening the door."""
        return f'{self.name} swings its door open.'


class ElectricCar(Car):
    """An electric car, which overrides the drive method."""

    def drive(self) -> str:
        """Return how an electric vehicle moves."""
        return f'{self.name} glides along, silent.'


def find_defining_class(obj: object, method_name: str) -> str | type:
    """Return the class in obj's MRO that defines method_name,
    or a message if no class in the MRO defines it."""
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
    car = ElectricCar('Ferry')
    # __init__ lives in Vehicle (not Car or ElectricCar), describe in Vehicle,
    # open_door in Car, and drive is overridden — so ElectricCar defines it.
    inspect(car, ['__init__', 'describe', 'open_door', 'drive', 'nonexistent'])
    print(car.drive())
