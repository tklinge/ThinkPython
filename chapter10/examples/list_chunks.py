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
    print(f'numbers = {numbers}')

    print('\n--- Chunks of 5 ---')
    pieces = chunk(numbers, 5)
    for piece in pieces:
        print(f'  chunk: {piece}')
    print(f'chunk_count(numbers, 5) = {chunk_count(numbers, 5)}')
    print(f'chunk_count(numbers, 7) = {chunk_count(numbers, 7)}')
    print(f'chunk_count(numbers, 21) = {chunk_count(numbers, 21)}')

    print('\n--- Slices make copies ---')
    first = pieces[0]
    first[0] = -1
    print(f'After first[0] = -1:')
    print(f'  first = {first}')
    print(f'  numbers[0] = {numbers[0]}  (the original is unchanged)')

    print('\n--- Aliasing is different ---')
    alias = numbers
    alias[0] = 999
    print(f'alias = numbers, then alias[0] = 999')
    print(f'  numbers is alias: {numbers is alias}')
    print(f'  numbers[0] = {numbers[0]}  (the original changed!)')
    copy = numbers[:]
    copy[1] = -1
    print(f'copy = numbers[:], then copy[1] = -1')
    print(f'  copy[1] = {copy[1]}, numbers[1] = {numbers[1]}  (copy is independent)')
