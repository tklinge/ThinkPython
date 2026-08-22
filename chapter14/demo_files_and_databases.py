"""Demonstrate key concepts from Chapter 14: Files and Databases.

Run this script in VS Code to see examples of file paths, f-strings,
YAML serialization, shelve databases, MD5 hashing, and directory walking.

Uses the pyyaml package for the YAML section (that section is skipped if it
is not installed).
"""
import os
import hashlib
import shelve

# Try to import yaml; provide a note if missing
try:
    import yaml
except ImportError:
    print("Note: pyyaml not installed. Install with: pip install pyyaml")
    print("YAML examples will be skipped.")


def same_contents(path1: str, path2: str) -> bool:
    """Check if two files contain the same data (binary comparison).

    >>> same_contents('photos/jan-2023/photo1.jpg', 'photos/mar-2023/photo2.jpg')
    True
    >>> same_contents('photos/jan-2023/photo1.jpg', 'photos/jan-2023/photo2.jpg')
    False
    """
    data1 = open(path1, 'rb').read()
    data2 = open(path2, 'rb').read()
    return data1 == data2


def md5_digest(filename: str) -> str:
    """Compute the MD5 digest of a file's contents.

    >>> md5_digest('photos/jan-2023/photo1.jpg')[:8]
    'aa1d2fc2'
    >>> len(md5_digest('photos/jan-2023/photo1.jpg'))
    32
    """
    data = open(filename, 'rb').read()
    md5_hash = hashlib.md5()
    md5_hash.update(data)
    return md5_hash.hexdigest()


def walk(dirname: str) -> None:
    """Walk a directory tree, printing the path of each file.

    Recursively visits subdirectories. Order depends on the OS.
    """
    for name in os.listdir(dirname):
        path = os.path.join(dirname, name)

        if os.path.isfile(path):
            print(path)
        elif os.path.isdir(path):
            walk(path)


def sort_word(word: str) -> str:
    """Return the letters of a word sorted alphabetically.

    >>> sort_word('pots')
    'opst'
    >>> sort_word('stop')
    'opst'
    """
    return ''.join(sorted(word))


# NOTE: add_word, replace_all, is_image, add_path, and walk_images below
# are complete solutions to Exercises 1–3 — coach with hints, don't paste
# these in.


def add_word(word: str, db: shelve.Shelf) -> None:
    """Add a word to a shelve database that maps sorted letters to anagram lists.

    If the key (sorted letters) already exists, appends to the existing list.
    Otherwise creates a new list with the word.

    Usage:
        db = shelve.open('anagram_map', 'n')
        add_word('pots', db)
        add_word('tops', db)
        db['opst']  # -> ['pots', 'tops']
    """
    key = sort_word(word)
    if key in db:
        anagram_list = db[key]
        anagram_list.append(word)
        db[key] = anagram_list
    else:
        db[key] = [word]


def replace_all(old: str, new: str, source_path: str, dest_path: str) -> None:
    """Read source_path, replace all occurrences of `old` with `new`, write to dest_path.

    >>> import tempfile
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
    reader = open(source_path)
    contents = reader.read()
    reader.close()
    contents = contents.replace(old, new)
    writer = open(dest_path, 'w')
    writer.write(contents)
    writer.close()


def is_image(path: str, extensions: list[str]) -> bool:
    """Check if path ends with one of the given file extensions.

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
    ext = os.path.splitext(path)[1].lstrip('.').lower()
    return ext in extensions


def add_path(path: str, db: shelve.Shelf) -> None:
    """Compute MD5 digest of path and add it to shelf db.

    Maps digest -> list of paths with that digest.
    If digest already exists in shelf, appends the path to the existing list.
    """
    digest = md5_digest(path)
    if digest in db:
        paths = db[digest]
        paths.append(path)
        db[digest] = paths
    else:
        db[digest] = [path]


def walk_images(dirname: str, db: shelve.Shelf, extensions: list[str]) -> None:
    """Walk directory tree, adding image file digests to shelf db.

    Uses is_image to filter files and add_path to store digests.
    """
    for name in os.listdir(dirname):
        path = os.path.join(dirname, name)
        if os.path.isfile(path):
            if is_image(path, extensions):
                add_path(path, db)
        elif os.path.isdir(path):
            walk_images(path, db, extensions)


if __name__ == '__main__':
    print('=== Chapter 14: Files and Databases Demo ===')
    print()

    # --- File paths ---
    print('--- Filenames and paths ---')
    print(f'Current directory: {os.getcwd()}')
    print(f'Absolute path of memo.txt: {os.path.abspath("memo.txt")}')
    print(f'photos/ exists: {os.path.exists("photos")}')
    print(f'photos is dir: {os.path.isdir("photos")}')
    print(f'photos/notes.txt is file: {os.path.isfile("photos/notes.txt")}')
    print(f'Joined path: {os.path.join("photos", "jan-2023", "photo1.jpg")}')
    print()

    # --- f-strings ---
    print('--- f-strings ---')
    num_years = 1.5
    num_camels = 23
    print(f'In {num_years} years I have spotted {num_camels} camels')
    print(f'In {round(num_years * 12)} months I have spotted {num_camels} camels')
    t = [1, 2, 3]
    d = {'one': 1}
    print(f'Here is a list {t} and a dictionary {d}')
    print()

    # --- f-string with invalid expression ---
    print('--- f-string error ---')
    print('f"Invalid: {t + 2}" raises TypeError')
    try:
        print(f'Invalid: {t + 2}')
    except TypeError as e:
        print(f'  {type(e).__name__}: {e}')
    print()

    # --- YAML ---
    print('--- YAML ---')
    if 'yaml' in dir():
        config: dict = {
            'photo_dir': 'photos',
            'data_dir': 'photo_info',
            'extensions': ['jpg', 'jpeg'],
        }
        config_filename = 'config_demo.yaml'
        writer = open(config_filename, 'w')
        yaml.dump(config, writer)
        writer.close()

        print('YAML file contents:')
        print(open(config_filename).read())

        reader = open(config_filename)
        config_readback = yaml.safe_load(reader)
        print(f'Loaded back: {config_readback}')
        print(f'Same object? config is config_readback: {config is config_readback}')
        os.remove(config_filename)
    else:
        print('(Skipped — install pyyaml)')
    print()

    # --- Shelve ---
    print('--- Shelve (key-value store) ---')
    db = shelve.open('demo_captions', 'n')
    db['jan-2023/photo1.jpg'] = 'Cat nose'
    print(f'Captions: {list(db.keys())}')
    print(f'Value: {db["jan-2023/photo1.jpg"]}')
    db.close()
    # Cleanup
    for f in os.listdir('.'):
        if f.startswith('demo_captions'):
            os.remove(f)
    print()

    # --- Storing data structures ---
    print('--- Storing data structures in shelve ---')
    db = shelve.open('demo_anagram', 'n')
    add_word('pots', db)
    add_word('tops', db)
    add_word('spot', db)
    print(f"Anagrams of 'opst': {db['opst']}")
    db.close()
    for f in os.listdir('.'):
        if f.startswith('demo_anagram'):
            os.remove(f)
    print()

    # --- File comparison ---
    print('--- File comparison ---')
    print(f'photo1.jpg == photo2.jpg (same dir)? {same_contents("photos/jan-2023/photo1.jpg", "photos/jan-2023/photo2.jpg")}')
    print(f'photo1.jpg == photo2.jpg (diff dir)? {same_contents("photos/jan-2023/photo1.jpg", "photos/mar-2023/photo2.jpg")}')
    print()

    # --- MD5 digest ---
    print('--- MD5 digest ---')
    for f in ['photos/jan-2023/photo1.jpg', 'photos/feb-2023/photo2.jpg']:
        print(f'  {f}: {md5_digest(f)}')
    print()

    # --- Walking directories ---
    print('--- Walking directories ---')
    print('walk("photos") output:')
    walk('photos')
    print()

    # --- Duplicate finder ---
    print('--- Duplicate finder ---')
    extensions = ['jpg', 'jpeg']
    db = shelve.open('demo_digests', 'n')
    walk_images('photos', db, extensions)
    for digest, paths in db.items():
        if len(paths) > 1:
            print(f'Duplicate found:')
            for p in paths:
                print(f'  {p}')
            print(f'  Same contents: {same_contents(paths[0], paths[1])}')
            print(f'  Digest: {digest}')
    db.close()
    for f in os.listdir('.'):
        if f.startswith('demo_digests'):
            os.remove(f)
    print()

    # --- Debugging with repr ---
    print('--- Debugging with repr ---')
    s = '1 2\t 3\n 4'
    print(f'print(s): {s}')
    print(f'print(repr(s)): {repr(s)}')
    print()

    # --- replace_all exercise ---
    print('--- replace_all exercise ---')
    replace_all('photos', 'images', 'photos/notes.txt', 'photos/new_notes_demo.txt')
    print(f'Result: {open("photos/new_notes_demo.txt").read()!r}')
    os.remove('photos/new_notes_demo.txt')
    print()

    print('=== Demo complete ===')
