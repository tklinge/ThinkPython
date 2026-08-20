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
