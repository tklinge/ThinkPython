"""
Exercise: Write a function called replace_all that takes as arguments
a pattern string, a replacement string, and two filenames. It should
read the first file and write the contents into the second file
(creating it if necessary). If the pattern string appears anywhere in
the contents, it should be replaced with the replacement string.

To test your function, read the file photos/notes.txt, replace
'photos' with 'images', and write the result to the file
photos/new_notes.txt. The reading shows the test code and the
expected result — verify by reading the output file.

Note that replace_all replaces ALL occurrences of the pattern string,
including in the URL.
"""

import os
import tempfile


def replace_all(old: str, new: str, source_path: str, dest_path: str) -> None:
    """Replace all occurrences of old with new and write the result
    from source_path into dest_path.

    >>> tempdir = tempfile.mkdtemp()
    >>> source_path = os.path.join(tempdir, 'notes.txt')
    >>> dest_path = os.path.join(tempdir, 'new_notes.txt')
    >>> with open(source_path, 'w') as writer:
    ...     writer.write('These photos are from Lorem Picsum at https://picsum.photos\\n')
    60
    >>> replace_all('photos', 'images', source_path, dest_path)
    >>> open(dest_path).read()
    'These images are from Lorem Picsum at https://picsum.images\\n'
    >>> import shutil
    >>> shutil.rmtree(tempdir)
    """
    # read the contents of the source file

    # replace the old string with the new

    # write the result into the destination file
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)

    # Capstone test from the reading (run from the chapter14 folder):
    # replace_all('photos', 'images', 'photos/notes.txt', 'photos/new_notes.txt')
    # verify by reading photos/new_notes.txt
