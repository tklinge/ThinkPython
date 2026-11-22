"""Fare desk: a pure function and an impure one over the same object.

Chapter 15 worked example. Two functions over one small class, doing the
same arithmetic, differing in exactly one thing -- and that one thing is
the difference between a program you can reason about and one you cannot.

- ``discounted_pass`` is **pure**: it builds a new pass, returns it, and
  never touches the pass it was given. Ask it the same question twice and
  you get the same answer; the caller's object is as it was.
- ``add_surcharge`` is **impure** (a *modifier*): it changes the pass that
  was handed to it and returns None. Sometimes that is what you want -- the
  depot's own machine really does amend the pass in the slot -- but the
  change is visible to every other name pointing at that object, which is
  what ``shared_probe.py`` is for.

The chapter's rule of thumb: write pure functions unless you have a reason,
and when a function is impure, say so in the first line of its docstring.

Run from anywhere:

    python3 examples/fare_desk.py
"""


class NightPass:
    """Represents a stored-value pass for one route at the depot.

    Attributes:
        route: str — route label
        fare: float — value carried on the pass
    """


def make_pass(route: str, fare: float) -> NightPass:
    """Create and return a NightPass with the given route and value.

    >>> p = make_pass('Route 9', 42.5)
    >>> p.route, p.fare
    ('Route 9', 42.5)
    """
    permit = NightPass()
    permit.route = route
    permit.fare = fare
    return permit


def discounted_pass(permit: NightPass, factor: float) -> NightPass:
    """Return a new pass worth `factor` times as much (pure).

    >>> permit = make_pass('Route 9', 42.5)
    >>> off_peak = discounted_pass(permit, 0.8)
    >>> off_peak.fare
    34.0
    >>> permit.fare
    42.5
    """
    result = make_pass(permit.route, permit.fare * factor)
    return result


def add_surcharge(permit: NightPass, surcharge: float) -> None:
    """Add a surcharge to this pass, in place (impure: it modifies its argument).

    Returns None on purpose. A caller who writes
    ``permit = add_surcharge(permit, 5.0)`` gets None in `permit`, and the
    traceback will say so loudly rather than quietly keeping the old value.

    >>> permit = make_pass('Route 9', 42.5)
    >>> add_surcharge(permit, 5.0)
    >>> permit.fare
    47.5
    """
    permit.fare += surcharge


def describe(permit: NightPass) -> str:
    """Return a one-line description of a pass, for the demo prints.

    >>> describe(make_pass('Route 9', 42.5))
    'Route 9 carries 42.5'
    """
    return f'{permit.route} carries {permit.fare}'


if __name__ == '__main__':
    permit = make_pass('Route 9', 42.5)
    print(f'the pass in the slot: {describe(permit)}\n')

    print('--- Pure: discounted_pass(0.8) ---')
    off_peak = discounted_pass(permit, 0.8)
    print(f'new pass:  {describe(off_peak)}')
    print(f'the old one, untouched: {describe(permit)}')
    print(f'same object? {off_peak is permit}')

    print('\n--- Impure: add_surcharge(5.00) ---')
    returned = add_surcharge(permit, 5.0)
    print(f'the pass in the slot, amended: {describe(permit)}')
    print(f'what the function returned: {returned!r}')

    print('\n--- Why the difference matters ---')
    twin = permit          # an alias, not a copy
    add_surcharge(twin, 2.0)
    print(f'after amending through the alias: {describe(permit)}')
