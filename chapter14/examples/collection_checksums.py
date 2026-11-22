"""Collection checksums: fingerprinting the digitised photograph holdings.

Chapter 14 worked example. The county historical society's photographs
live in a basement and on a disk, and disk is where the trouble is. Twice
a year the archivist walks the whole tree of digitised images and writes
down, for every file, its **digest** -- a fingerprint computed from its
contents by `hashlib`. Two paths with the same fingerprint are the same
image filed twice. A fingerprint that changes between inventories means a
file changed underneath someone.

This is the chapter's "Checking for equivalent files" and "Walking
directories" sections, in one report:

- ``md5_digest`` -- `hashlib` over the file's bytes, read in binary.
- ``find_duplicates`` -- ``os.walk`` over a tree, accumulating
  ``digest -> [path, path, ...]``.
- ``duplicate_groups`` -- the pure half: which digests have more than one
  path, sorted so the report is the same every run.
- f-strings throughout, the chapter's own formatting tool.

Run from the chapter14 folder so the bare directory name resolves:

    python3 examples/collection_checksums.py
"""

import hashlib
import os


def md5_digest(filename: str) -> str:
    """Compute the MD5 digest of a file's contents as a hex string.

    The fingerprint of the *contents*, not the name: rename the file and
    the digest is unchanged, change one byte and it is not. (MD5 is fine
    for spotting an accidental duplicate; it is not a defence against
    someone who is trying to defeat it.)
    """
    data = open(filename, 'rb').read()
    md5_hash = hashlib.md5()
    md5_hash.update(data)
    return md5_hash.hexdigest()


def find_duplicates(dirname: str) -> dict[str, list[str]]:
    """Map each digest to the list of paths that have it, for all files
    under dirname (including subdirectories).

    >>> import tempfile
    >>> tempdir = tempfile.mkdtemp()
    >>> with open(os.path.join(tempdir, 'a.txt'), 'w') as f:
    ...     f.write('same content')
    12
    >>> with open(os.path.join(tempdir, 'b.txt'), 'w') as f:
    ...     f.write('same content')
    12
    >>> with open(os.path.join(tempdir, 'c.txt'), 'w') as f:
    ...     f.write('different')
    9
    >>> duplicates = find_duplicates(tempdir)
    >>> len(duplicates)
    2
    >>> import shutil
    >>> shutil.rmtree(tempdir)
    """
    digests: dict[str, list[str]] = {}

    for dirpath, _dirnames, filenames in os.walk(dirname):
        for name in filenames:
            path = os.path.join(dirpath, name)
            digest = md5_digest(path)
            if digest in digests:
                digests[digest].append(path)
            else:
                digests[digest] = [path]

    return digests


def duplicate_groups(digests: dict[str, list[str]]) -> list[tuple[str, list[str]]]:
    """Return the (digest, paths) pairs where the same content appears twice.

    Pure, and sorted by digest, so two inventories of the same shelf
    produce the same report even though ``os.walk`` does not promise an
    order.

    >>> duplicate_groups({'abc': ['x/y.jpg', 'x/z.jpg'], 'def': ['a.jpg']})
    [('abc', ['x/y.jpg', 'x/z.jpg'])]
    """
    groups = [(digest, paths) for digest, paths in digests.items()
              if len(paths) > 1]
    return sorted(groups)


def report(digests: dict[str, list[str]]) -> None:
    """Print one section per digest that maps to more than one path."""
    groups = duplicate_groups(digests)
    for count, (digest, paths) in enumerate(groups, 1):
        print(f'{count}. {digest[:12]}...')
        for path in paths:
            print(f'   {path}')
    if not groups:
        print('No duplicate files found.')
    else:
        print(f'\n{len(groups)} group(s) of duplicates.')


if __name__ == '__main__':
    photo_dir = 'photos'
    try:
        digests = find_duplicates(photo_dir)
    except FileNotFoundError:
        print(f'Error: {photo_dir!r} not found. Run this from the chapter14 folder.')
    else:
        print(f'Inventory of {photo_dir!r}: {len(digests)} distinct file contents.')
        report(digests)
