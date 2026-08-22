# Changelog

## What This Adaptation Changes

*Think Python — Self-Directed Learning Edition* adapts Allen B. Downey's original
*Think Python: How to Think Like a Computer Scientist* (3rd edition) for
AI-assisted, instructor-free learning. Key differences from the upstream
[AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython) repository:

- **Format:** Converted from Jupyter notebooks (`.ipynb`) to standalone markdown
  readings + `.py` demo scripts — no Jupyter required
- **Graphics:** Replaced `jupyturtle` with standard `turtle` module; replaced
  dynamic `thinkpython.diagram` diagrams with Mermaid flowcharts (plus a few
  PNGs for program output and figures Mermaid can't represent)
- **Exercises:** Restructured for AI pair-programming; added demo scripts with
  exercise scaffolds and doctests for self-checking
- **Coaching:** Per-chapter Copilot instructions (`.github/instructions/`) guide
  learners through exercises using a Socratic approach
- **Code style:** Added full type annotations (`list[str]`, `-> None`) throughout
  reading examples and demo scripts
- **Setup:** Added Chapter 1 (Setup) covering VS Code + Python + Copilot configuration
- **Transcripts:** Replaced Jupyter magics (`%%expect`, `%xmode`, `%%add_method_to`)
  with plain-text REPL transcript examples
- **File I/O:** Converted Jupyter shell commands (`!head`, `!tail`) to VS Code
  terminal examples
- **Numbering:** Repository chapter numbers are offset by 1 from book chapter
  numbers (e.g., `chapter02` = book Chapter 1)

## Release History

### 2026-08-22 — Chapter 14: ex02 converted to doctest shape (author decision)

`exercises/ex02_add_word.py` converted from program-style `__main__` stubs
to the house doctest shape (matching `ex01_replace_all.py`): a
tempfile-based doctest spec opens a throwaway shelf, adds words, and
asserts `db['opst']` and a fresh key; `# YOUR CODE HERE` and the
`doctest.testmod` runner added; the words.txt capstone loop kept as the
commented test. Verified 11/11 doctests via throwaway reference solution,
plus the reading's capstone claim (`db['opst'] == ['opts', 'post', 'pots',
'spot', 'stop', 'tops']`) on the full chapter `words.txt`. Also moved the
demo's `replace_all` doctest to a `tempfile` dir (it previously wrote
`photos/new_notes_demo.txt` into the cwd); demo doctests 19/19 on a /tmp
copy.

### 2026-08-22 — Chapter 8: instructions aligned with the reading (author decision)

`.github/instructions/chapter08.instructions.md` contained residue from the
book's while-loop chapter that the adapted reading does not cover (the
reading has zero `while` loops and no recursion): the "write while
loops" and "for vs while" learning outcomes, the recursion prerequisite
(recursion is chapter 6, and ch08 never uses it), the while-loop
vocabulary line, and the "infinite while loops" / "for vs while" pitfall
entries were removed; learning outcomes and vocabulary now track the
reading's actual sections and glossary (`for` loops over strings and
collections, counting/accumulator patterns, the `in` operator, linear
search, doctest).

### 2026-08-22 — Chapter 12: demo/scaffold signature alignment

Aligned `demo_tuples.py`'s `is_reducible` to the scaffold spec in
`exercises/ex07_reducible_words.py`: the demo now takes
`word_set: set[str]` (the scaffold's signature and parameter name) instead
of a `word_dict` mapping to `True`, with memoization kept as an optional
third argument; `find_reducible_words` builds a `set` accordingly. Verified:
demo doctests 40/40, the scaffold's two-argument call shape, and a full
`words.txt` scan (5,541 reducible words of length ≥ 5, longest
`carrousels`).

### 2026-08-21 — Chapter 20 Deep Pass

Final review of `chapter20/` (Final Thoughts) and its Copilot
instructions. The reading contains no code blocks, exercises, scaffolds,
scripts, or data files, so execution and doctest checks are N/A; verified
that all internal and cross-chapter links resolve (Ch. 5, 7, 13, 15, 19),
that the reading carries no numbered exercises, and that the opening and
the trailing Attribution section match the house format (repo Ch. 20 =
book Ch. 19). Fixed the chapter's instructions file, which referenced
"Six R's" debugging strategies although the canonical reading presents
five (reading, running, ruminating, rubber-ducking, resting).

### 2026-08-21 — Chapter 18 Deep Pass

Targeted review of `chapter18/` (inheritance) and its Copilot
instructions. Every reading `python` snippet was executed and every
`text` REPL transcript simulated with exact-output assertions — all
outputs match on Python 3.14, including the seeded (3) deck shuffles
and the Kangaroo pouch prints. All seven scaffolds follow the house
shape (ex01–ex06 doctest shape; ex07 a program-style `main()` block
that reproduces the mutable-default bug), and ex01–ex06 doctests were
verified achievable via throwaway reference solutions in `/tmp`.
Fixed: `exercises/ex05_check_sets.py` had an unused `from copy import
deepcopy` import (removed); `exercises/ex07_kangaroo.py` and
demo_inheritance.py used a bare `list` annotation for the Kangaroo
pouch (now `list[object]`); the instructions described the ex03
scaffold as starting from "the reading's outline", but the adapted
reading contains no such outline (reworded). The reading itself needed
no changes; all exercise solutions in the demo carry `# NOTE:`
markers, the instructions map 1:1 to the reading's exercises (VA 1–3,
Exercises 1–7), and all `File:` refs resolve.

### 2026-08-21 — Chapter 17 Deep Pass

Targeted review of `chapter17/` (classes and objects) and its Copilot
instructions. Every reading `python` snippet was executed (turtle snippets
compiled and reviewed, not executed) and every adjacent REPL transcript was
simulated with exact-output assertions — all outputs match. All five
scaffolds follow the house shape (ex01–ex04 doctest shape, ex05 a visual
`__main__` turtle block), and ex01–ex04 doctests were verified achievable
via throwaway reference solutions in `/tmp`; the ex05 circle-inside-square
geometry was verified numerically (inscribed 30-gon fits within 0.09 units
of the square's sides). Fixed `demo_classes_and_objects.py`: the
polymorphism demo used a bare `list` annotation (now
`list[Line | Rectangle]`). Fixed the instructions' `turtle` coordinate-
system pitfall, which incorrectly claimed the turtle screen has `(0, 0)`
at the upper-left with y down — the turtle screen's origin is at the
window center with y up, so the reading's raw-coordinate calls draw
flipped relative to the diagrams. The reading itself needed no changes;
all exercise solutions in the demo carry `# NOTE:` markers, all `File:`
refs resolve 1:1, and no `data/` or Jupyter references exist.

### 2026-08-21 — Chapter 14 Deep Pass

Targeted review of `chapter14/` (files and databases) and its Copilot
instructions. Resolved the t1 conventions-audit finding:
`exercises/ex01_replace_all.py` was converted from inline comment stubs to
the house doctest shape — a `tempfile`-based doctest is now the spec (no
repo files are touched), with a `# YOUR CODE HERE` stub, the
doctest.testmod runner, and a commented capstone test. Every reading
`python` snippet and `text` REPL transcript was executed and verified
against the chapter-local data (MD5 digests, `walk` output order, the
`db['opst']` lookup and large anagram sets over the full `words.txt`, and
the single duplicate photo pair). Fixed `exercises/ex03_duplicate_files.py`
and `demo_files_and_databases.py`: `add_path` and `walk_images` used bare
or `object` annotations for the shelf (now `shelve.Shelf`). The reading
and instructions needed no changes; all scaffolds' doctests were verified
achievable via throwaway reference solutions in `/tmp`, and the demo runs
cleanly (its 12 doctests pass).

### 2026-08-21 — Chapter 12 Deep Pass

Targeted review of `chapter12/` (tuples) and its Copilot instructions. All
reading `python` snippets were executed, and all `text` REPL transcripts were
re-verified against Python 3.14 (including the two anagram loops, run once
over the full chapter-local `words.txt`). Fixed `reading-12-tuples.md` and
`demo_tuples.py`: the quoted `t.remove('l')` error message was out of date
(`'tuple' has no attribute 'remove'` → `'tuple' object has no attribute
'remove'`). Fixed `demo_tuples.py`: the complete solutions to Exercises 2-7
were missing `# NOTE:` solution markers (added per house style, per the t1
audit finding). All six scaffolds follow the house shape and their doctests
are achievable (verified via throwaway reference solutions in `/tmp`); the
instructions map 1:1 to the reading's exercises and all `File:` refs resolve.

### 2026-08-21 — Chapter 10 Deep Pass

Targeted review of `chapter10/` (lists) and its Copilot instructions. All
reading snippets and quoted counts were executed against the chapter-local
`words.txt` (verified exact: 113,783 words, 1,016,511 characters, total
length 902,728, and the 7+ letter palindrome list). All four scaffolds
follow the house shape and their doctests are achievable (verified via
throwaway reference solutions in `/tmp`). Fixed `demo_lists.py`: the
complete solutions to Exercises 2-5 were missing `# NOTE:` solution markers
(added per house style), and `pop_first`'s parameter used a bare `list`
annotation in the reading's snippet and the demo (now `list[str]`).

### 2026-08-21 — Chapter 9 Deep Pass

Targeted review of `chapter09/` (strings and regular expressions) and its
Copilot instructions. Every reading snippet and REPL transcript was executed
on Python 3.14 against the chapter-local data files (all verified exact:
the `pg345_cleaned.txt` regeneration, line count 15,475, Jonathan counts
199/200, Thomas count 207, and every `find_first`/`count_matches` quoted
output and count). All four scaffolds follow the house shape (ex02 is the
program-style exercise with no doctests by design; ex03–ex05 verified
achievable via throwaway reference solutions in `/tmp`, incl. the 223/226
Monte Cristo counts and the two-word Wordle survivor set). Exercise list
maps 1:1 to the reading's five numbered exercises; all `File:` refs resolve;
Exercise 1 is coding-assistant-only and carries no `File:` ref.

- **Demo bug:** `check_word2` enforced "E not at index 2" — a duplicate of
  `check_word`'s CLERK constraint — instead of TOTEM's actual new constraint
  (E not at index 3), so it wrongly accepted words like `BEGEM`; constraint
  and comments corrected
- **Demo markers:** `head` (complete solution to Exercise 2) was unmarked —
  added a `# NOTE:` marker alongside the existing Exercises 3–4 marker

### 2026-08-21 — Chapter 8 Deep Pass

Targeted review of `chapter08/` (iteration and search) and its Copilot
instructions. Every reading snippet was executed on Python 3.14 against
the chapter-local `words.txt` (word count 113,783, e-count 76,162, and
the doctest-failure transcript all verified against real output). All six
scaffolds follow the house shape and their doctests were verified
achievable via throwaway reference solutions in `/tmp` (ex04 is the
program-style exercise; its two functions are still doctest-specified).
Exercise list maps 1:1 to the reading's seven numbered exercises; all
`File:` refs resolve; Exercise 6 is scaffold-less by design and carries
no `File:` ref. `demo_iteration_search.py` runs end to end and its
doctests pass.

- **Demo markers:** added `# NOTE:` markers on the complete solutions to
  Exercises 1-3 (`uses_none`, `uses_only`, `uses_all`) and Exercise 4
  (`check_word`, `word_score`) — they were unmarked
- **Demo annotations:** `run_doctests` parameter was unannotated; now
  `func: object` to match the reading

### 2026-08-21 — Chapter 6 Deep Pass

Targeted review of `chapter06/` (conditionals and recursion) and its Copilot
instructions. Every reading snippet was executed on Python 3.14 (turtle
demos compiled + reviewed); the `ex02_is_triangle.py` doctests were
verified achievable via a throwaway reference solution in `/tmp`. Scaffolds
follow the house shape (ex05/ex06 are turtle; ex01 is a program exercise
with no doctest by design; ex02 uses a doctest runner). Exercise list maps
1:1 to the reading's six numbered exercises; all `File:` refs resolve.
`countdown.py` and `draw_tree.py` contain no numbered exercise solutions
(demos of reading material / the Exercise 4 script itself) — no NOTE
markers needed.

- **Transcript:** The `math.log10(0)` traceback showed
  `ValueError: math domain error`; Python 3.14 reports
  `ValueError: expected a positive input` — updated to match (prose
  adjusted accordingly)
- **Transcript:** The `IndentationError` transcript showed a `^` caret
  line and an indented `File` line; Python 3.14 prints neither — updated
  to match actual output
- **Text:** The infinite-recursion section claimed "almost 3000 frames"
  on the stack; the default recursion limit is ~1000 frames — updated

### 2026-08-21 — Chapter 4 Deep Pass

Targeted review of `chapter04/` (functions) and its Copilot instructions.
Every reading snippet and REPL transcript was executed on Python 3.14;
all six scaffold doctests were verified achievable via throwaway reference
solutions in `/tmp`. Scaffolds follow the house shape (none are turtle
exercises — all six use doctest runners). Exercise list maps 1:1 to the
reading's 5 VA exercises plus 9 numbered exercises; all six `File:` refs
resolve. `demo_functions.py` runs end-to-end and contains no numbered
exercise solutions (no NOTE markers needed).

- **Transcript:** The `math.sqrt(5)` REPL transcript showed
  `2.2360679774997898` (pre-3.11 17-digit repr); modern Python displays
  `2.23606797749979` — updated to match

### 2026-08-21 — Chapter 3 Deep Pass

Targeted review of `chapter03/` (variables and statements) and its Copilot
instructions. Every reading snippet and REPL transcript was executed on
Python 3.14; all values and error types verified. Exercise list maps 1:1 to
the reading's four numbered exercises; all `File:` refs resolve.

- **Transcript:** The "print function" section claimed that in a code block
  "only the value of the last one is displayed" and showed a REPL
  transcript (`>>> n + 2` with no output). Both REPL and script mode behave
  differently: a REPL prints every bare expression, and a script prints
  none. Replaced with the true script-mode behavior (no output), which is
  also the premise of Exercise 3

### 2026-08-20 — Chapter 19 Deep Pass

Targeted review of `chapter19/` (python extras) and its Copilot
instructions. Every reading snippet was executed against the chapter-local
`words.txt`; all counts, lists, Counter displays, and error messages were
verified on Python 3.14 (set display order varies by run, as the reading
notes).

- **Reference:** The "Packing keyword arguments" section's cross-reference
  to the argument-packing `mean` function pointed to Chapter 13; the
  function is defined in Chapter 12 ("Argument packing") — link corrected
- **Scaffold:** `exercises/ex03_partition.py`'s working `Deck` helper was
  missing the `shuffle` method that the exercise text and the chapter's
  `Deck` class both rely on — added it (plus `import random`)
- **Transcript:** The failing-`unittest` traceback now shows `File
  "<stdin>"` instead of `File "<string>"` (what an interactive REPL
  actually reports)
- **Demo:** Tightened annotations to match the reading (`run_doctests(func
  : object)`, `-> None` on the `TestExample` test methods)

### 2026-08-20 — Chapter 13 Deep Pass

Targeted review of `chapter13/` (text analysis and generation) and its Copilot
instructions. Every reading snippet was executed against the chapter-local
data files; all counts, top-word/bigram/trigram lists, and seeded random
outputs were verified exact.

- **Transcript:** Corrected the `print(punctuation)` output — the local copy
  of the book (`pg43.txt`) contains no straight apostrophes, so the
  punctuation string has one fewer character than the book's original
  transcript
- **Demo:** Tightened the `bigram_counter` and `trigram_counter` global
  annotations to parameterized generics, matching the scaffold files

### 2026-08-20 — Chapter 11 Deep Pass

Targeted review of `chapter11/` (dictionaries) and its Copilot instructions.

- **Demo:** Added the missing `# NOTE:` solution markers on all five
  exercise solutions (`value_counts_get`, `has_duplicates`, `find_repeats`,
  `add_counters`, `is_interlocking`); removed an unused `import os`
- **Transcript:** Updated the list-as-key `TypeError` message in the reading
  to the Python 3.11+ wording (`cannot use 'list' as a dict key (unhashable
  type: 'list')`); matched the instructions' hashability coaching note and
  added a Common Pitfalls note about the version-dependent wording

### 2026-08-18 — Expert Editorial Pass

A full expert-editor pass over all 20 chapters plus front matter
(per-chapter reports and author rulings were kept in `editorial-pass/`
during the pass and removed from the working tree afterward; they
remain in the git history). Highlights:

- **Technical fixes** per chapter: transcript errors corrected and
  re-verified against Python 3.14 (incl. ch19 `mean` keyword output, ch11
  transcript errors, ch09 data-file re-run), wrong cross-chapter references
  (ch19 `subtract` → ch13, ch20 debugging tools → ch15), ch14 shelve
  transcript rebased from the Jupyter `config['data_dir']` idiom to the
  bare-`captions` filename
- **Convention normalization:** all REPL transcripts use single `text`
  fences with `>>>` prompts; state/object/stack/call SVGs converted to
  Mermaid (incl. the ch04 stack diagram); attribution footers standardized
  ("Adapted from Chapter N−1 …") across ch02–20
- **New exercises:** ch15 Exercise 4 (`make_copy`/`add_seconds`) and ch16
  Exercise 2 (`add_time` as a method) — total 75 scaffold files
- **Pedagogy:** named "Virtual assistant exercises" subsections added where
  missing (ch04, ch12, ch14–20), "Code Exploration" sections linking demo
  scripts from the readings, `# NOTE` solution markers in demos that carry
  complete solutions
- **Front matter:** README exercise counts and tips updated, numbering
  offset corrected (repo ch = book ch + 1), `.gitignore` covers learner
  artifacts (`captions`, `anagram_map`, `config.yaml`), stale
  `dr_jekyll.txt` artifacts removed
- **Deferred by author ruling:** next-chapter navigation links (revisit
  after publishing)

### 2026-08-17 — Structural Restructuring

Data localization, exercise scaffold files, and Copilot instruction finalization.

- **Data:** Moved shared data files (`words.txt`, `pg345.txt`, `pg1184.txt`,
  `pg43.txt`, `photos/`) from `data/` into the chapter directories that use
  them; code and readings now reference bare filenames, so scripts run from
  their own chapter folder
- **Exercises:** Extracted code exercises into 73 scaffold files
  (`chapterXX/exercises/exNN_name.py`) with doctests and `# YOUR CODE HERE`
  stubs; reading files now point to the scaffold instead of inlining outlines;
  numbered unnumbered exercises (ch09, ch10, ch12, ch13, ch15, ch16, ch17,
  ch18, ch19)
- **Copilot instructions:** Rebuilt the per-chapter exercise sections that had
  drifted from the readings (several listed chapter topics or original-book
  exercises instead of the actual exercises); every exercise section now maps
  1:1 to the reading with `File:` references
- **Bug fixes found during the pass:** ch13 demo crashed on first run (missing
  `clean_file()` call); ch11 interlocking-words loop called `is_interlocking`
  with one argument; ch18 Kangaroo exercise lost its mutable-default bug in the
  type-annotation adaptation; ch06 exercise headings mislabeled relative to
  their content
- **Docs:** README chapter table now lists exercise files; global Copilot
  instructions document the scaffold convention

### 2026-08-13 — Full Release

All 20 chapters migrated, edited, and polished.

- **Content:** Standardized attribution footers across all chapters; removed
  migration metadata from reading files; numbered exercise headings (32 total)
  to match Copilot instruction exercise numbers
- **Code:** Fixed failing doctest (`uses_any_incorrect` in ch08); added missing
  type annotation (`draw_square` in ch01); added missing docstring (`main()` in
  ch13)
- **Cleanup:** Removed Jupyter notebooks, `thinkpython/` package, empty directories
- **Docs:** Added AGENTS.md tracking document; fixed CHANGELOG placeholder date

### 2026-06–2026-08 — Chapter Migration (Incremental)

All 19 book chapters migrated to markdown plus a new Setup chapter.

- **chapter01 (new):** Setup chapter — VS Code, Python, Copilot configuration
- **chapter02** (Book Ch. 1): Added conceptual intro, REPL examples, `chaos.py`
- **chapter03** (Book Ch. 2): Added `demo_input.py`, `demo_print.py`
- **chapter04** (Book Ch. 3): Added type conversion, fruitful/void functions,
  floor division, modulus operators, additional exercises
- **chapter05** (Book Ch. 4): Converted `jupyturtle` → `turtle`; added
  `draw_square.py`, `draw_shapes.py`, `draw_snail.py`
- **chapter06** (Book Ch. 5): Added `countdown.py`, `draw_tree.py`; replaced
  stack diagrams with text-based diagrams
- **chapter07** (Book Ch. 6): Replaced stack diagram with static SVG
- **chapter08** (Book Ch. 7): Added `demo_iteration_search.py` with doctests;
  replaced state diagram with static SVG
- **chapter09** (Book Ch. 8): Added `demo_strings_re.py`; replaced slice diagram
  with static SVG; converted shell commands to terminal examples
- **chapter10** (Book Ch. 9): Added `demo_lists.py`; replaced state diagrams with
  static SVGs
- **chapter11** (Book Ch. 10): Added `demo_dictionaries.py`; replaced state
  diagrams and call graphs with static SVGs
- **chapter12** (Book Ch. 11): Added `demo_tuples.py`; replaced `structshape`
  with inline descriptions
- **chapter13** (Book Ch. 12): Added `demo_text_analysis.py` with Markov analysis
- **chapter14** (Book Ch. 13): Added `demo_files_and_databases.py`; converted
  shell commands to terminal notes
- **chapter15** (Book Ch. 14): Added `demo_classes_and_functions.py`; replaced
  stack/object diagrams with static SVGs
- **chapter16** (Book Ch. 15): Added `demo_classes_and_methods.py`
- **chapter17** (Book Ch. 16): Added `demo_classes_and_objects.py`,
  `draw_shapes.py`; replaced state/object diagrams with static SVGs
- **chapter18** (Book Ch. 17): Added `demo_inheritance.py` with Card, Deck, Hand
  classes
- **chapter19** (Book Ch. 18): Added `demo_python_extras.py`
- **chapter20** (Book Ch. 19): Converted cross-references to repo chapter numbers

## Attribution

- **Original work:** *Think Python: How to Think Like a Computer Scientist*,
  3rd edition by [Allen B. Downey](https://allendowney.com),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Adaptation:** [Titus Klinge](https://titusklinge.com), 2026
- **Adaptation license:**
  [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Code license:** [MIT](https://mit-license.org/) (per-file)
- **Upstream source:** [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)
