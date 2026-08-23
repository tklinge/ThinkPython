"""Find duplicate files: the same content stored under different paths.

Chapter 14 worked example: walk a directory tree with `os.walk`,
compute an MD5 digest of each file's contents (`hashlib`), and collect
them in a dictionary mapping digest -> list of paths. Any digest that
maps to more than one path is a duplicate. This is the chapter's
"Checking for equivalent files" and "Walking directories" sections
combined into a small reusable report.

Run from the chapter14 folder so the bare directory name resolves:

    python3 examples/find_duplicates.py
"""

import hashlib
import os


def md5_digest(filename: str) -> str:
    """Compute the MD5 digest of a file's contents as a hex string."""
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


def report(digests: dict[str, list[str]]) -> None:
    """Print one section per digest that maps to more than one path."""
    count = 0
    for digest, paths in digests.items():
        if len(paths) > 1:
            count += 1
            print(f'{count}. {digest[:12]}...')
            for path in paths:
                print(f'   {path}')
    if count == 0:
        print('No duplicate files found.')
    else:
        print(f'\n{count} group(s) of duplicates.')


if __name__ == '__main__':
    photo_dir = 'photos'
    try:
        digests = find_duplicates(photo_dir)
    except FileNotFoundError:
        print(f'Error: {photo_dir!r} not found. Run this from the chapter14 folder.')
    else:
        print(f'Scanning {photo_dir!r} for duplicate files...')
        report(digests)
