"""
Exercise: Finding duplicate files.

In a large collection of files, there may be more than one copy of
the same file, stored in different directories or with different file
names. The goal is to search for duplicates, using image files in the
photos directory as an example.

Write these three functions:

1. is_image: takes a path and a list of file extensions, and returns
   True if the path ends with one of the extensions in the list
   (case-insensitive). Hint: Use os.path.splitext.

2. add_path: takes a path and a shelf. Use md5_digest (from the
   reading's "Checking for equivalent files" section) to compute a
   digest of the file contents. Then update the shelf, either
   creating a new item that maps from the digest to a list containing
   the path, or appending the path to the list if it exists.

3. walk_images: takes a directory and walks through the files in the
   directory and its subdirectories (like the reading's walk
   function). For each file, use is_image to check whether it's an
   image file and add_path to add it to the shelf.

The reading shows the capstone program that creates the shelf, walks
the photos directory, and prints digests that map to multiple files.
"""

import os
import shelve


def is_image(path: str, extensions: list[str]) -> bool:
    """Check if path ends with one of the given extensions.

    Case-insensitive comparison.

    >>> is_image('photos/photo1.jpg', ['jpg'])
    True
    >>> is_image('photos/photo1.JPG', ['jpg'])
    True
    >>> is_image('photos/notes.txt', ['jpg'])
    False
    >>> is_image('photos/photo1.jpeg', ['jpg', 'jpeg'])
    True
    """
    # YOUR CODE HERE
    pass


def add_path(path: str, db: shelve.Shelf) -> None:
    """Compute MD5 digest of path and add it to shelf db.

    Maps digest -> list of paths with that digest.

    Note: like add_word, updating the list alone does not update the
    shelf — write the value back (see the reading's "Storing data
    structures" section).
    """
    # YOUR CODE HERE
    pass


def walk_images(dirname: str, db: shelve.Shelf, extensions: list[str]) -> None:
    """Walk directory tree, adding image file digests to shelf db."""
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
