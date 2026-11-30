# Chapter 14: Files and Databases

**In this chapter:** [Filenames and paths](#filenames-and-paths) · [f-strings](#f-strings)
· [YAML](#yaml) · [Shelve](#shelve) · [Storing data structures](#storing-data-structures)
· [Checking for equivalent files](#checking-for-equivalent-files)
· [Walking directories](#walking-directories) · [Debugging](#debugging)
· [Glossary](#glossary) · [Code Exploration](#code-exploration) · [Exercises](#exercises)
· [Attribution](#attribution)

Most of the programs we have seen so far are **ephemeral** in the sense that they run for a short time and produce output, but when they end, their data disappears.
Each time you run an ephemeral program, it starts with a clean slate.

Other programs are **persistent**: they run for a long time (or all the time); they keep at least some of their data in long-term storage; and if they shut down and restart, they pick up where they left off.

A simple way for programs to maintain their data is by reading and writing text files.
A more versatile alternative is to store data in a database.
Databases are specialized files that can be read and written more efficiently than text files, and they provide additional capabilities.

In this chapter, we'll write programs that read and write text files and databases, and as an exercise you'll write a program that searches a collection of photos for duplicates.
But before you can work with a file, you have to find it, so we'll start with file names, paths, and directories.

## Filenames and paths

Files are organized into **directories**, also called "folders".
Every running program has a **current working directory**, which is the default directory for most operations.
For example, when you open a file, Python looks for it in the current working directory.

The `os` module provides functions for working with files and directories ("os" stands for "operating system").
It provides a function called `getcwd` that gets the name of the current working directory.

```text
>>> import os
>>> os.getcwd()
'/home/dinsdale'
```

The result in this example is the home directory of a user named `dinsdale`.
A string like `'/home/dinsdale'` that identifies a file or directory is called a **path**.

A simple filename like `'memo.txt'` is also considered a path, but it is a **relative path** because it specifies a file name relative to the current directory.
In this example, the current directory is `/home/dinsdale`, so `'memo.txt'` is equivalent to the complete path `'/home/dinsdale/memo.txt'`.

A path that begins with `/` does not depend on the current directory — it is called an **absolute path**.
To find the absolute path to a file, you can use `abspath`.

```text
>>> os.path.abspath('memo.txt')
'/home/dinsdale/memo.txt'
```

The `os` module provides other functions for working with filenames and paths.
`listdir` returns a list of the contents of the given directory, including files and other directories.
Here's an example that lists the contents of a directory named `photos`.

```text
>>> os.listdir('photos')
['notes.txt', 'feb-2023', 'mar-2023', 'jan-2023']
```

The order of the results depends on details of the operating system, so your list may be in a different order.

This directory contains a text file named `notes.txt` and three directories.
The directories contain image files in the JPEG format.

```text
>>> os.listdir('photos/jan-2023')
['photo3.jpg', 'photo1.jpg', 'photo2.jpg']
```

To check whether a file or directory exists, we can use `os.path.exists`.

```text
>>> os.path.exists('photos')
True
>>> os.path.exists('photos/apr-2023')
False
```

To check whether a path refers to a file or directory, we can use `isdir`, which returns `True` if a path refers to a directory.

```text
>>> os.path.isdir('photos')
True
```

And `isfile`, which returns `True` if a path refers to a file.

```text
>>> os.path.isfile('photos/notes.txt')
True
```

One challenge of working with paths is that they look different on different operating systems.
On macOS and UNIX systems like Linux, the directory and file names in a path are separated by a forward slash, `/`.
Windows uses a backward slash, `\`.
So, if you run these examples on Windows, you will see backward slashes in the paths, and you'll have to replace the forward slashes in the examples.

Or, to write code that works on both systems, you can use `os.path.join`, which joins directory and filenames into a path using a forward or backward slash, depending on which operating system you are using.

```text
>>> os.path.join('photos', 'jan-2023', 'photo1.jpg')
'photos/jan-2023/photo1.jpg'
```

> **Note:** On Windows, the result would use backward slashes: `'photos\\jan-2023\\photo1.jpg'`.

Later in this chapter we'll use these functions to search a set of directories and find all of the image files.

## f-strings

One way for programs to store data is to write it to a text file.
For example, suppose you are a camel spotter, and you want to record the number of camels you have seen during a period of observation.
And suppose that in one and a half years, you have spotted `23` camels.
The data in your camel-spotting book might look like this.

```text
>>> num_years = 1.5
>>> num_camels = 23
```

To write this data to a file, you can use the `write` method, which we saw in [Chapter 9](../chapter09/reading-09-strings-and-regular-expressions.md).
The argument of `write` has to be a string, so if we want to put other values in a file, we have to convert them to strings.
The easiest way to do that is with the built-in function `str`.

Here's what that looks like:

```text
>>> writer = open('camel-spotting-book.txt', 'w')
>>> writer.write(str(num_years))
3
>>> writer.write(str(num_camels))
2
>>> writer.close()
```

That works, but `write` doesn't add a space or newline unless you include it explicitly.
If we read back the file, we see that the two numbers are run together.

```text
>>> open('camel-spotting-book.txt').read()
'1.523'
```

At the very least, we should add whitespace between the numbers.
And while we're at it, let's add some explanatory text.

To write a combination of strings and other values, we can use an **f-string**, which is a string that has the letter `f` before the opening quotation mark, and contains one or more Python expressions in curly braces.
The following f-string contains one expression, which is a variable name.

```text
>>> f'I have spotted {num_camels} camels'
'I have spotted 23 camels'
```

The result is a string where the expression has been evaluated and replaced with the result.
There can be more than one expression.

```text
>>> f'In {num_years} years I have spotted {num_camels} camels'
'In 1.5 years I have spotted 23 camels'
```

And the expressions can contain operators and function calls.

```text
>>> line = f'In {round(num_years * 12)} months I have spotted {num_camels} camels'
>>> line
'In 18 months I have spotted 23 camels'
```

So we could write the data to a text file like this.

```text
>>> writer = open('camel-spotting-book.txt', 'w')
>>> writer.write(f'Years of observation: {num_years}\n')
26
>>> writer.write(f'Camels spotted: {num_camels}\n')
19
>>> writer.close()
```

Both f-strings end with the sequence `\n`, which adds a newline character.

We can read the file back like this:

```text
>>> data = open('camel-spotting-book.txt').read()
>>> print(data)
Years of observation: 1.5
Camels spotted: 23
```

In an f-string, an expression in curly braces is converted to a string, so you can include lists, dictionaries, and other types.

```text
>>> t = [1, 2, 3]
>>> d = {'one': 1}
>>> f'Here is a list {t} and a dictionary {d}'
"Here is a list [1, 2, 3] and a dictionary {'one': 1}"
```

The expressions can be any valid Python expressions, and you can even add a format specification after a colon to control how a value is converted.

```text
>>> f'{3.14159:.2f}'
'3.14'
```

The format specification `:.2f` means "a fixed-point number with two digits after the decimal point".

If a f-string contains an invalid expression, the result is an error.

```text
>>> f'This is not a valid expression {t + 2}'
TypeError: can only concatenate list (not "int") to list
```

## YAML

One of the reasons programs read and write files is to store **configuration data**, which is information that specifies what the program should do and how.

For example, in a program that searches for duplicate photos, we might have a dictionary called `config` that contains the name of the directory to search, the name of another directory where it should store the results, and a list of file extensions it should use to identify image files.

Here's what it might look like:

```python
config = {
    'photo_dir': 'photos',
    'data_dir': 'photo_info',
    'extensions': ['jpg', 'jpeg'],
}
```

To write this data in a text file, we could use f-strings, as in the previous section. But it is easier to use a module called `yaml` that is designed for just this sort of thing.

The `yaml` module provides functions to work with YAML files, which are text files formatted to be easy for humans *and* programs to read and write.

> **Note:** The `yaml` module comes from the `pyyaml` package. Install it with `pip install pyyaml` if you don't have it already.

Here's an example that uses the `dump` function to write the `config` dictionary to a YAML file.

```text
>>> import yaml
>>> config_filename = 'config.yaml'
>>> writer = open(config_filename, 'w')
>>> yaml.dump(config, writer)
>>> writer.close()
```

If we read back the contents of the file, we can see what the YAML format looks like.

```text
>>> readback = open(config_filename).read()
>>> print(readback)
data_dir: photo_info
extensions:
- jpg
- jpeg
photo_dir: photos
```

Now, we can use `safe_load` to read back the YAML file.

```text
>>> reader = open(config_filename)
>>> config_readback = yaml.safe_load(reader)
>>> config_readback
{'data_dir': 'photo_info', 'extensions': ['jpg', 'jpeg'], 'photo_dir': 'photos'}
```

The result is a new dictionary that contains the same information as the original, but it is not the same dictionary.

```text
>>> config is config_readback
False
```

Converting an object like a dictionary to a string is called **serialization**.
Converting the string back to an object is called **deserialization**.
If you serialize and then deserialize an object, the result should be equivalent to the original.

## Shelve

So far we've been reading and writing text files — now let's consider databases.
A **database** is a file that is organized for storing data.
Some databases are organized like a table with rows and columns of information.
Others are organized like a dictionary that maps from keys to values; they are sometimes called **key-value stores**.

The `shelve` module provides functions for creating and updating a key-value store called a "shelf".
As an example, we'll create a shelf to contain captions for the figures in the `photos` directory.
To keep things simple, we'll store the shelf in the current directory — your chapter folder — under the name `captions`.

```text
>>> db_file = 'captions'
```

Now we can use `shelve.open` to open the shelf file.
The argument `c` indicates that the file should be created if necessary.

```text
>>> import shelve
>>> db = shelve.open(db_file, 'c')
>>> db
<shelve.DbfilenameShelf object at 0x...>
```

> **Note:** If you get an error like `db type could not be determined`, the most likely cause is that a file with the same name already exists but is not a valid shelve database (for example, it may be corrupted or created by something else). In that case, the simplest solution is to delete the existing file and run the code again so that `shelve.open` can create a new database.

The return value is officially a `DbfilenameShelf` object, more casually called a shelf object.

The shelf object behaves in many ways like a dictionary.
For example, we can use the bracket operator to add an item, which is a mapping from a key to a value.

```text
>>> key = 'jan-2023/photo1.jpg'
>>> db[key] = 'Cat nose'
```

In this example, the key is the path to an image file and the value is a string that describes the image.

We also use the bracket operator to look up a key and get the corresponding value.

```text
>>> value = db[key]
>>> value
'Cat nose'
```

If you make another assignment to an existing key, `shelve` replaces the old value.

```text
>>> db[key] = 'Close up view of a cat nose'
>>> db[key]
'Close up view of a cat nose'
```

Some dictionary methods, like `keys`, `values` and `items`, also work with shelf objects.

```text
>>> list(db.keys())
['jan-2023/photo1.jpg']
>>> list(db.values())
['Close up view of a cat nose']
```

We can use the `in` operator to check whether a key appears in the shelf.

```text
>>> key in db
True
```

And we can use a `for` statement to loop through the keys.

```text
>>> for key in db:
...     print(key, ':', db[key])
jan-2023/photo1.jpg : Close up view of a cat nose
```

As with other files, you should close the database when you are done.

```text
>>> db.close()
```

Now we can check that the shelf file was created.

```text
>>> os.path.exists(db_file)
True
```

The file contains the data we just stored, along with the information about the organization of the database that makes it more efficient to access.

> **Note:** The physical layout of a shelve file depends on the dbm backend your system uses. The default backend on current versions of Python (`dbm.sqlite3`) creates a single file named after the shelf, like the `captions` file above. The book showed an older backend (`gdbm` or `ndbm`), which creates two files: `captions.dat` contains the data, and `captions.dir` contains the organization information. The suffix `dir` stands for "directory", but it has nothing to do with the directories we've been working with that contain files.

Under the hood, `shelve` uses a module called `pickle` to convert values into a storable form and back.
If you ever use `pickle` directly, keep one rule in mind: never unpickle data from an untrusted source, because unpickling can run arbitrary code.

One last note about closing files.
In this chapter we opened and closed files (and shelves) explicitly, to keep the mechanics visible.
In your own code, the preferred idiom is the `with` statement, which closes the file automatically when the block ends — even if an error occurs.

```text
>>> with open('camel-spotting-book.txt') as reader:
...     data = reader.read()
```

## Storing data structures

In the previous example, the keys and values in the shelf are strings.
But we can also use a shelf to contain data structures like lists and dictionaries.

As an example, let's revisit the anagram example from an exercise in [Chapter 12](../chapter12/reading-12-tuples.md).
Recall that we made a dictionary that maps from a sorted string of letters to the list of words that can be spelled with those letters.
For example, the key `'opst'` maps to the list `['opts', 'post', 'pots', 'spot', 'stop', 'tops']`.

We'll use the following function to sort the letters in a word.

```python
def sort_word(word: str) -> str:
    return ''.join(sorted(word))
```

And here's an example.

```text
>>> word = 'pots'
>>> key = sort_word(word)
>>> key
'opst'
```

Now let's open a shelf called `anagram_map`.
The argument `'n'` means we should always create a new, empty shelf, even if one already exists.

```text
>>> db = shelve.open('anagram_map', 'n')
```

Now we can add an item to the shelf like this.

```text
>>> db[key] = [word]
>>> db[key]
['pots']
```

In this item, the key is a string and the value is a list of strings.

Now suppose we find another word that contains the same letters, like `tops`.

```text
>>> word = 'tops'
>>> key = sort_word(word)
>>> key
'opst'
```

The key is the same as in the previous example, so we want to append a second word to the same list of strings.
Here's how we would do it if `db` were a dictionary.

```text
>>> db[key].append(word)          # INCORRECT
```

But if we run that and then look up the key in the shelf, it looks like it has not been updated.

```text
>>> db[key]
['pots']
```

Here's the problem: when we look up the key, we get a list of strings, but if we modify the list of strings, it does not affect the shelf.
If we want to update the shelf, we have to read the old value, update it, and then write the new value back to the shelf.

```text
>>> anagram_list = db[key]
>>> anagram_list.append(word)
>>> db[key] = anagram_list
```

Now the value in the shelf is updated.

```text
>>> db[key]
['pots', 'tops']
```

As an exercise, you can finish this example by reading the word list and storing all of the anagrams in a shelf.

```text
>>> db.close()
```

## Checking for equivalent files

Now let's get back to the goal of this chapter: searching for different files that contain the same data.
One way to check is to read the contents of both files and compare.

If the files contain images, we have to open them with mode `'rb'`, where `'r'` means we want to read the contents and `'b'` indicates **binary mode**.
In binary mode, the contents are not interpreted as text — they are treated as a sequence of bytes.

Here's an example that opens and reads an image file.

```text
>>> path1 = 'photos/jan-2023/photo1.jpg'
>>> data1 = open(path1, 'rb').read()
>>> type(data1)
<class 'bytes'>
```

The result from `read` is a `bytes` object — as the name suggests, it contains a sequence of bytes.

In general the contents of an image file are not human-readable.
But if we read the contents from a second file, we can use the `==` operator to compare.

```text
>>> path2 = 'photos/jan-2023/photo2.jpg'
>>> data2 = open(path2, 'rb').read()
>>> data1 == data2
False
```

These two files are not equivalent.

Let's encapsulate what we have so far in a function.

```python
def same_contents(path1: str, path2: str) -> bool:
    data1 = open(path1, 'rb').read()
    data2 = open(path2, 'rb').read()
    return data1 == data2
```

If we have only two files, this function is a good option.
But suppose we have a large number of files and we want to know whether any two of them contain the same data.
It would be inefficient to compare every pair of files.

An alternative is to use a [**hash function**](../chapter11/reading-11-dictionaries.md), which takes the contents of a file and computes a **digest**, which is usually a large integer.
If two files contain the same data, they will have the same digest.
If two files differ, they will *almost always* have different digests.

The `hashlib` module provides several hash functions — the one we'll use is called `md5`.
MD5 is not cryptographically secure, but for detecting duplicate files it is more than good enough.
We'll start by using `hashlib.md5` to create a `HASH` object.

```text
>>> import hashlib
>>> md5_hash = hashlib.md5()
>>> type(md5_hash)
<class '_hashlib.HASH'>
```

The `HASH` object provides an `update` method that takes the contents of the file as an argument.

```text
>>> md5_hash.update(data1)
```

Now we can use `hexdigest` to get the digest as a string of hexadecimal digits that represent an integer in base 16.

```text
>>> digest = md5_hash.hexdigest()
>>> digest
'aa1d2fc25b7ae247b2931f5a0882fa37'
```

The following function encapsulates these steps.

```python
def md5_digest(filename: str) -> str:
    data = open(filename, 'rb').read()
    md5_hash = hashlib.md5()
    md5_hash.update(data)
    digest = md5_hash.hexdigest()
    return digest
```

If we hash the contents of a different file, we can confirm that we get a different digest.

```text
>>> filename2 = 'photos/feb-2023/photo2.jpg'
>>> md5_digest(filename2)
'6a501b11b01f89af9c3f6591d7f02c49'
```

Now we have almost everything we need to find equivalent files.
The last step is to search a directory and find all of the image files.

## Walking directories

The following function takes as an argument the directory we want to search.
It uses `listdir` to loop through the contents of the directory.
When it finds a file, it prints its complete path.
When it finds a directory, it calls itself recursively to search the subdirectory.

```python
def walk(dirname: str) -> None:
    for name in os.listdir(dirname):
        path = os.path.join(dirname, name)

        if os.path.isfile(path):
            print(path)
        elif os.path.isdir(path):
            walk(path)
```

We can use it like this:

```text
>>> walk('photos')
photos/notes.txt
photos/feb-2023/photo1.jpg
photos/feb-2023/photo2.jpg
photos/mar-2023/photo1.jpg
photos/mar-2023/photo2.jpg
photos/jan-2023/photo3.jpg
photos/jan-2023/photo1.jpg
photos/jan-2023/photo2.jpg
```

The order of the results depends on details of the operating system.

## Debugging

When you are reading and writing files, you might run into problems with whitespace.
These errors can be hard to debug because whitespace characters are normally invisible.
For example, here's a string that contains spaces, a tab represented by the sequence `\t`, and a newline represented by the sequence `\n`.
When we print it, we don't see the whitespace characters.

```text
>>> s = '1 2\t 3\n 4'
>>> print(s)
1 2	 3
 4
```

The built-in function `repr` can help. It takes any object as an argument and returns a string representation of the object.
For strings, it represents whitespace characters with backslash sequences.

```text
>>> print(repr(s))
'1 2\t 3\n 4'
```

This can be helpful for debugging.

One other problem you might run into is that different systems use different characters to indicate the end of a line. Some systems use a newline, represented by `\n`. Others use a return character, represented by `\r`.
Some use both. If you move files between different systems, these inconsistencies can cause problems.

File name capitalization is another issue you might encounter if you work with different operating systems.
In macOS and UNIX, file names can contain lowercase and uppercase letters, digits, and most symbols.
But many Windows applications ignore the difference between lowercase and uppercase letters, and several symbols that are allowed in macOS and UNIX are not allowed in Windows.

## Glossary

**ephemeral:**
An ephemeral program typically runs for a short time and, when it ends, its data are lost.

**persistent:**
A persistent program runs indefinitely and keeps at least some of its data in permanent storage.

**directory:**
A collection of files and other directories.

**current working directory:**
The default directory used by a program unless another directory is specified.

**path:**
A string that specifies a sequence of directories, often leading to a file.

**relative path:**
A path that starts from the current working directory, or some other specified directory.

**absolute path:**
A path that does not depend on the current directory.

**f-string:**
A string that has the letter `f` before the opening quotation mark, and contains one or more expressions in curly braces.

**configuration data:**
Data, often stored in a file, that specifies what a program should do and how.

**serialization:**
Converting an object to a string.

**deserialization:**
Converting a string to an object.

**database:**
A file whose contents are organized to perform certain operations efficiently.

**key-value stores:**
A database whose contents are organized like a dictionary with keys that correspond to values.

**binary mode:**
A way of opening a file so the contents are interpreted as a sequence of bytes rather than a sequence of characters.

**hash function:**
A function that takes an object and computes an integer, which is sometimes called a digest. (first introduced in [Chapter 11](../chapter11/reading-11-dictionaries.md))

**digest:**
The result of a hash function, especially when it is used to check whether two objects are the same.

## Code Exploration

If you want to see the chapter's concepts as runnable programs, try the three programs in the [`examples/`](examples/) folder, framed as the county historical society's archive basement — the half of archiving that is files rather than paper: [`collection_checksums.py`](examples/collection_checksums.py) (walking the `photos` directory with `os.walk`, MD5 digests with `hashlib`, and a digest -> paths dictionary to report the same image filed twice), [`holdings_config.py`](examples/holdings_config.py) (loading a YAML config file with `yaml.safe_load`, checking for missing keys against documented defaults, and a `try/except` for a missing file), and [`index_shelf.py`](examples/index_shelf.py) (a persistent word counter in a `shelve` store using the read-modify-write pattern, because the index has to outlive the run). These are worked examples, not exercise solutions — work through the exercises below in their scaffold files.

## Exercises

### Virtual assistant exercises

These short exercises are best done by talking to your coding assistant. Ask each question, then push back until the answer makes sense — the goal is to practice describing and reasoning about the topics in this chapter precisely.

1. **Ephemeral vs persistent programs.** Ask: "What is the difference between an ephemeral program and a persistent program?" Follow up until you can explain where each kind keeps its data.
2. **Examples of persistent programs.** Ask your assistant to name some persistent programs and explain how each one keeps its data. See if you can think of one it missed.
3. **Relative vs absolute paths.** Ask: "What's the difference between a relative path and an absolute path?" Then run `os.getcwd()` and `os.path.abspath` on a file in this chapter and connect the answer to the output.
4. **`load` vs `safe_load`.** Ask: "Why does the `yaml` module have both `load` and `safe_load`?" Push until you can explain the security difference.
5. **Shelf file layout.** Ask: "How does `shelve` store its data on disk?" Compare the answer with what `os.listdir` shows in this chapter, and ask what the legacy `.dat` and `.dir` suffixes meant.
6. **Other database types.** Ask: "What kinds of databases are there besides key-value stores?" Follow up on one that interests you.
7. **Binary vs text mode.** Ask: "When should you open a file in binary mode instead of text mode?" Connect the answer to the way this chapter reads image files.
8. **Bytes objects vs strings.** Ask: "What is the difference between a `bytes` object and a string?" Try converting between them in the REPL.
9. **Hash functions.** Ask: "How can a hash function be used to check whether two files are the same?" Push back until the explanation covers what happens when two files differ.
10. **MD5 digests.** Ask: "What is an MD5 digest, and why is MD5 good enough for finding duplicate files even though it is not cryptographically secure?"

Full interactive prompts are in your Copilot instructions for this chapter.

### Exercise 1: Replace all

Open [`exercises/ex01_replace_all.py`](exercises/ex01_replace_all.py) and complete the function.

To test your function, read the file `photos/notes.txt`, replace `'photos'` with `'images'`, and write the result to the file `photos/new_notes.txt`.

```text
>>> source_path = 'photos/notes.txt'
>>> dest_path = 'photos/new_notes.txt'
>>> old = 'photos'
>>> new = 'images'
>>> replace_all(old, new, source_path, dest_path)
```

Verify the result by reading the output file:

```text
>>> open(dest_path).read()
'These images are from Lorem Picsum at https://picsum.images\n'
```

Note that `replace_all` replaces **all** occurrences of the pattern string, including in the URL.

### Exercise 2: Add word

In [a previous section](#storing-data-structures), we used the `shelve` module to make a key-value store that maps from a sorted string of letters to a list of anagrams.

Open [`exercises/ex02_add_word.py`](exercises/ex02_add_word.py) and complete the function.

You can use this loop to test your function.

```text
>>> word_list = open('words.txt').read().split()
>>> db = shelve.open('anagram_map', 'n')
>>> for word in word_list:
...     add_word(word, db)
```

If everything is working, you should be able to look up a key like `'opst'` and get a list of words that can be spelled with those letters.

```text
>>> db['opst']
['opts', 'post', 'pots', 'spot', 'stop', 'tops']
```

Here's a loop that finds large anagram sets (more than 8 words):

```text
>>> for key, value in db.items():
...     if len(value) > 8:
...         print(value)
['capers', 'crapes', 'escarp', 'pacers', 'parsec', 'recaps', 'scrape', 'secpar', 'spacer']
['alerts', 'alters', 'artels', 'estral', 'laster', 'ratels', 'salter', 'slater', 'staler', 'stelar', 'talers']
['least', 'setal', 'slate', 'stale', 'steal', 'stela', 'taels', 'tales', 'teals', 'tesla']
...
```

```text
>>> db.close()
```

### Exercise 3: Finding duplicate files

In a large collection of files, there may be more than one copy of the same file, stored in different directories or with different file names.
The goal of this exercise is to search for duplicates.
As an example, we'll work with image files in the `photos` directory.

Here's how it will work:

* We'll use the `walk` function from [Walking directories](#walking-directories) to search this directory for files that end with `.jpg` or `.jpeg`.
* For each file, we'll use `md5_digest` from [Checking for equivalent files](#checking-for-equivalent-files) to compute a digest of the contents.
* Using a shelf, we'll make a mapping from each digest to a list of paths with that digest.
* Finally, we'll search the shelf for any digests that map to multiple files.
* If we find any, we'll use `same_contents` to confirm that the files contain the same data.

Open [`exercises/ex03_duplicate_files.py`](exercises/ex03_duplicate_files.py) and complete the three functions (`is_image` has doctests; the file docstring describes the other two).

When everything is working, you can use the following program to create the shelf, search the `photos` directory and add paths to the shelf, and then check whether there are multiple files with the same digest.

```text
>>> db = shelve.open('photos/digests', 'n')
>>> walk_images('photos', db, ['jpg', 'jpeg'])
>>> for digest, paths in db.items():
...     if len(paths) > 1:
...         print(paths)
```

You should find one pair of files that have the same digest.
Take the `paths` list that the loop just printed and use `same_contents` to check whether the two files contain the same data.

```text
>>> same_contents(paths[0], paths[1])
True
```

---

← [Chapter 13: Text Analysis and Generation](../chapter13/reading-13-text-analysis-and-generation.md) · [This chapter's exercises](exercises/) · [Examples](examples/) · [Chapter guide](../README.md#chapter-guide) · [Next: Chapter 15: Classes and Functions →](../chapter15/reading-15-classes-and-functions.md)

## Attribution

Adapted from Chapter 13 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com) ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)

Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
