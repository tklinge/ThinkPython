# License

This repository is an **adaptation** of *Think Python: How to Think Like a
Computer Scientist*, 3rd edition, by [Allen B. Downey](https://allendowney.com),
published by Green Tea Press at <https://greenteapress.com/thinkpython3/> and
available from the upstream repository
[AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython).

This adaptation does not imply endorsement by Allen Downey or Green Tea Press.

## Two licenses, as upstream

| What | License |
|---|---|
| Chapter readings and other prose (including the adaptation of the book's text) | [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/) |
| Code: example programs, exercise scaffolds, the `unittest` suite, and the coaching-instruction files | [MIT License](#mit-license-for-code-added-by-this-adaptation) |

Every adapted chapter reading ends with an `## Attribution` section naming the
book chapter it comes from; that wording is part of the attribution required by
CC BY-NC-SA and should be preserved in any derivative.

## MIT License for code added by this adaptation

MIT License

Copyright (c) 2026 Titus H. Klinge

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## Third-party data files

The `*.txt` files inside chapter folders are copies of works used for the
chapter's exercises, not original content of this adaptation:

- `pg43.txt` (*The Strange Case of Dr. Jekyll and Mr. Hyde*), `pg345.txt`
  (*Dracula*), and `pg1184.txt` (*The Count of Monte Cristo*) are copies of
  books distributed by [Project Gutenberg](https://www.gutenberg.org/), which
  are in the public domain in the United States. Files named
  `*_cleaned.txt` are not committed: the readings generate them from these.
- `words.txt` is the word list used by the upstream repository's examples.
- `chapter05/images/*.png` and `chapter14/photos/*` are figures and sample
  files used by the book's exercises.

Generated artifacts (`__pycache__/`, cleaned book files, SQLite shelves the
readings create) are excluded by `.gitignore`.
