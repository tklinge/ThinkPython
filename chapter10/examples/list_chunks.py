"""Split a list into chunks with slices.

Chapter 10 worked example: list slices with a start and a stop,
slicing to make independent copies of a list, and the aliasing
difference between `b = a` (same object) and `b = a[:]` (copy).
"""


def chunk(seq: list[int], size: int) -> list[list[int]]:
    """Split seq into chunks of at most size elements.

    Each chunk is made with a slice, so it is a new list:
    modifying a chunk never changes seq.
    """
    chunks: list[list[int]] = []
    for start in range(0, len(seq), size):
        chunks.append(seq[start:start + size])
    return chunks


def chunk_count(seq: list[int], size: int) -> int:
    """Return how many chunks seq splits into with the given size."""
    return len(chunk(seq, size))


if __name__ == '__main__':
    numbers = list(range(1, 21))
    print('numbers = ' + str(numbers))

    print('\n--- Chunks of 5 ---')
    pieces = chunk(numbers, 5)
    for piece in pieces:
        print('  chunk: ' + str(piece))
    print('chunk_count(numbers, 5) = ' + str(chunk_count(numbers, 5)))
    print('chunk_count(numbers, 7) = ' + str(chunk_count(numbers, 7)))
    print('chunk_count(numbers, 21) = ' + str(chunk_count(numbers, 21)))

    print('\n--- Slices make copies ---')
    first = pieces[0]
    first[0] = -1
    print('After first[0] = -1:')
    print('  first = ' + str(first))
    print('  numbers[0] = ' + str(numbers[0]) + '  (the original is unchanged)')

    print('\n--- Aliasing is different ---')
    alias = numbers
    alias[0] = 999
    print('alias = numbers, then alias[0] = 999')
    print('  numbers is alias: ' + str(numbers is alias))
    print('  numbers[0] = ' + str(numbers[0]) + '  (the original changed!)')
    copy = numbers[:]
    copy[1] = -1
    print('copy = numbers[:], then copy[1] = -1')
    print('  copy[1] = ' + str(copy[1]) + ', numbers[1] = ' + str(numbers[1]) + '  (copy is independent)')
