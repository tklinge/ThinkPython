# Changelog

What this edition changes in Allen B. Downey's *Think Python, 3rd edition*: the
readings, the exercises, and the example programs a learner works through.

The project's own development history — editorial passes, verification sweeps,
renames of files that no longer exist, repo housekeeping — is not recorded here.
It is in the git log: `git log --oneline` for everything, `git log -- CHANGELOG.md`
for the history of this file.

Dates are the dates a change landed. **Chapter numbers are repository numbers**,
which run one ahead of the book (repo `chapter04` = book Ch. 3).

## What This Adaptation Changes

*Think Python — Self-Directed Learning Edition* adapts Allen B. Downey's original
*Think Python: How to Think Like a Computer Scientist* (3rd edition) for
AI-assisted, instructor-free learning. Key differences from the upstream
[AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython) repository:

- **Format:** Converted from Jupyter notebooks (`.ipynb`) to standalone markdown
  readings + per-chapter example programs — no Jupyter required
- **Graphics:** Replaced `jupyturtle` with standard `turtle` module; replaced
  dynamic `thinkpython.diagram` diagrams with Mermaid flowcharts (plus a few
  PNGs for program output and figures Mermaid can't represent)
- **Exercises:** 80 exercise scaffold files (`chapterXX/exercises/exNN_name.py`)
  instead of in-text outlines — each carries the exercise text as its docstring,
  doctests as an executable spec, and a `# YOUR CODE HERE` stub
- **Worked examples:** 47 example programs, 1–3 per content chapter, written for
  this edition as small runnable programs rather than in-text snippets
- **Coaching:** Per-chapter assistant instructions (`.github/instructions/`)
  coach each exercise Socratically, 1:1 with the reading's numbered exercises
- **Anti-spoiler design:** Reference solutions are agent-only (the coach checks
  your work against them and never shows them), and an example may use only
  constructs its own chapter has taught — no f-strings before Chapter 14, no
  `dict` before Chapter 11, no `set` before Chapter 19
- **Code style:** Added full type annotations (`list[str]`, `-> None`) throughout
  reading examples and example programs
- **Setup:** Added Chapter 1 (Setup) covering VS Code + Python + Copilot configuration
- **Transcripts:** Replaced Jupyter magics (`%%expect`, `%xmode`, `%%add_method_to`)
  with plain-text REPL transcript examples, re-verified against Python 3.14
- **File I/O:** Converted Jupyter shell commands (`!head`, `!tail`) to VS Code
  terminal examples
- **Data:** Each chapter holds the data files it uses (`words.txt`, the
  Gutenberg texts, the `photos/` set), so a chapter's code runs from that
  chapter's folder with bare filenames
- **Numbering:** Repository chapter numbers are offset by 1 from book chapter
  numbers (e.g., `chapter02` = book Chapter 1)

## Release History

### 2026-11-21 — Chapter 4's elapsed-time exercise returns seconds, not a tuple

`compute_elapsed` used to return `tuple[int, int]` — eight chapters before
tuples are taught. It was never an upstream constraint: Downey's book Ch. 3 has
four exercises (`print_right`, `triangle`, `rectangle`, `bottle_verse`) and no
elapsed-time exercise at all, so the pair was this edition's own design choice.
This edition already handles time arithmetic where Downey does —
`chapter15/exercises/ex01_subtract_time.py` returns the interval in seconds.

The exercise's actual lesson is "seconds must land in 0–59, so convert to
seconds, subtract, convert back with `//` and `%`". Two graded functions now
carry it, with 6 doctests instead of 2:

- `compute_elapsed(start_min, start_sec, end_min, end_sec) -> int` — the
  convert-and-subtract half.
- `minutes_and_seconds(total_seconds) -> str` — the convert-back half, so the
  `//` / `%` step stays inside the graded spec instead of in optional
  interactive code.
- Wording stays plural ("1 minutes", "0 seconds") deliberately: picking
  "minute" vs "minutes" needs `if`, which is Chapter 6 — the same convention
  Exercise 6 already sets with "Here are 1 dimes."
- The reading's Exercise 9 note no longer instructs `return (minutes, seconds)`
  and no longer points ahead to Chapter 12; it links to Exercise 6's
  take-and-keep pattern instead. **No `tuple` appears anywhere in Chapter 4 now.**

### 2026-11-21 — Chapter 4's exercises gain reference solutions; `arcade_screen.py` self-checks

- **Chapter 4 was the one chapter with doctested scaffolds and no agent-only
  `## Reference Solutions`** — its coach could only eyeball a learner's
  `bottle_verse` instead of checking it. All six solutions (Exercises 1–4, 6, 9)
  are now written to the scaffold doctests as the spec, and the coaching flow
  points at them.
- **Exercise 4's `n = 1` doctest needs a conditional, which is Chapter 6.** With
  Chapter 4 tools alone, the plural-only version passes `n = 3` and fails
  `n = 1` — `1 bottle` and `No more bottles` are unreachable without `if`. Said
  plainly in the scaffold's docstring and in the coach's sequence (get `n = 3`
  green now, revisit after Chapter 6), so a learner staring at a red doctest
  knows why rather than assuming they are wrong.
- **`chapter17/examples/arcade_screen.py`** had no method docstrings and no
  doctests, while its sibling `world_builder.py` has both. Its pure surface
  (`Point.__eq__`, `translate`, `translated`, `Rectangle.make_points`,
  `make_lines`) now carries docstrings and 21 doctests; the drawing code is
  unchanged.

### 2026-11-21 — Example programs now run from a fresh clone

- **`chapter03/examples/pizza_party_planner.py`** called `input()` at module
  level with no `if __name__ == "__main__":` guard, so importing it (or running
  its doctests) stopped the program mid-import. The work now lives in `main()`
  behind the guard, as in every other example. Output is unchanged.
- **Four examples read generated data files that are not in the repository** —
  `chapter09/examples/dracula_report.py` and the three `chapter13/examples/`
  programs — so they raised `FileNotFoundError` for anyone who had just cloned
  the repo. Each now performs the reading's own cleaning step (`is_special_line`
  + `clean_file`) before the report and prints one line saying so; the
  regenerated files are byte-identical to the ones the reading's REPL steps
  produce, and the generated files stay out of git.

### 2026-09-12 — Example programs re-themed as small missions (Chapters 3–8)

Concept coverage is unchanged in every case; what changed is the framing, so the
programs read as things you might want to run rather than as demonstrations of
syntax. The readings' `## Code Exploration` bullets describe the new programs.

- **Ch. 3:** `unit_conversion_desk.py` → `pizza_party_planner.py` — plan the
  shopping list for a party from a headcount. Still a flat script in Chapter 3
  vocabulary: named constants, `input()` with one `int()` conversion, arithmetic
  including a commented round-up `//` idiom, concatenation, multi-argument `print`.
- **Ch. 4:** the trio re-themed as a band on tour — `tour_poster.py`
  (`print_rule`, `print_centered` with `len` + floor-division padding and a
  doctest, `print_poster` composing both), `merch_stand.py` (a crowd-scaled
  supply order from named per-100 constants), `showtime_countdown.py` (void
  functions calling each other).
- **Ch. 5:** `shapes_kit.py` keeps the generalization chain exactly as the
  reading develops it (`square` → `polyline` → `polygon` → `arc` → `circle`,
  plus `hop`); only the drawing in `main()` changed, composing that toolkit into
  a small space scene (star, planet and moon, satellite, comet) placed with
  `hop`. `snail.py` keeps its drawing and gains a docstring contrasting
  hop-between-parts with one continuous line. The Chapter 5 figures
  (`images/pie-chart.png`, `images/flower.png`) are exercise figures, not
  outputs of these programs, so they are unaffected.
- **Ch. 6:** docstrings only, code deliberately frozen — `rocket_launch.py`
  mirrors the reading's `countdown`/`print_n_times`, `guess_the_number.py` keeps
  a fixed `TARGET` because `random` is not taught until Chapter 13, and
  `fractal_tree.py`'s `draw` must stay identical to Exercise 4's inline code.
- **Ch. 7:** `geometry_helpers.py` → `hero_map.py` — the same pure functions from
  the reading's incremental-development walk (`distance`, an `is_same_spot` that
  reuses `distance`'s return value, `circle_area`, `radius_for_area`), now with
  doctests on all four. `leap_year.py` and `recursive_math.py` unchanged.
- **Ch. 8:** the three programs reframed as a detective's case — a census of the
  case file, the clue-letter hunt (linear search with the `-1` sentinel), and
  Collatz as the real unsolved-problem angle. Names, code, and doctests unchanged.

### 2026-09-12 — Pilot: Chapters 2, 10, and 17 re-themed

The three chapters that established the style the rest were brought up to.

- **Ch. 2:** removed `chaos.py` (inherited from another textbook, and built on a
  `for` loop the chapter has not taught yet) and wrote `mission_control.py` for
  this edition — a small space launch that previews each of the chapter's listed
  ingredients once, in context: values, operations, variables, conditionals,
  repetition, functions, input and output. Exercise 3 ("Explore a complete
  program") was rewritten around it, and the Attribution no longer credits the
  Zelle adaptation.
- **Ch. 10:** the treasure hunt — `backpack.py` (`take`/`toss`/`grab`/`where`/
  `gems`/`have` mapped onto `append`/`remove`/`pop`/`index`/`count`/`in` through
  a list passed to a function), `word_vault.py` (`words.txt`, 113,783 words,
  hunted for rare letters; `len`, `in`, `append` in a loop), `map_sections.py`
  (slice a map; a slice copies, an alias shares).
- **Ch. 17:** the arcade world — `world_builder.py` keeps the reading's `Point`,
  `Line`, and `Rectangle` (so the exercises still align) and demonstrates
  composition, equivalence vs. identity, the shallow-copy shared-object bug,
  deep-copy save/load, and polymorphic `render_world`, with all 23 doctests
  preserved; `arcade_screen.py` is the visual `turtle` version.

### 2026-08-24 — Concept boundaries enforced; stale claims in the readings fixed

- **Examples now use only what their chapter has taught.** Example programs in
  pre-Chapter-14 chapters were rewritten to drop f-strings in favour of
  concatenation, `str()`, and `round()`; Chapter 13's examples swapped
  `set`/`frozenset` (first taught in Chapter 19) for list and dict-key
  equivalents. Every rewritten program's output was diffed byte-identical
  against the original.
- **Chapter 16, "Comparing Time objects":** the section displays the Chapter 15
  Exercise 2 solution (`is_after`) as book-inherited continuity; a sentence now
  tells learners who already solved it to skip ahead, and invites the others to
  try the exercise before reading on — explicit instead of a silent spoiler.
- **Errors in the readings fixed:** Chapter 16's "Complete Time class" now calls
  `Time(...)` rather than an undefined `make_time`; Chapter 17's opening no
  longer cites a nonexistent "day of the year" class; Chapter 20's debugging
  strategies now list the three R's Chapter 13 actually teaches (reading,
  running, ruminating); Chapter 13's `KeyError` parenthetical corrected;
  Chapters 9 and 10 cross-chapter references corrected.
- **Chapter 11 Exercise 1** had its solution printed inline; it is now a hint.
- **Coaching coverage:** Chapters 5, 6, and 7 gained agent-only
  `## Reference Solutions`; Chapters 9–12 gained the `## Code Exploration`
  sections pointing at their example programs. Chapter 19's notes now distinguish
  `word_extras.uses_none` (the `any()` version the reading teaches) from
  Exercise 1's set-based answer.

### 2026-08-22 — Every chapter gains worked example programs

Each content chapter now has its own `examples/` folder of small, runnable,
production-style programs, and exercise solutions no longer sit in files a
learner opens — that code moved into the agent-only `## Reference Solutions`
sections of the chapter instruction files.

- **Ch. 2** `mission_control.py` · **Ch. 3** `pizza_party_planner.py` (new — the
  chapter had no worked example) · **Ch. 4** `tour_poster.py`, `merch_stand.py`,
  `showtime_countdown.py` · **Ch. 5** `shapes_kit.py`, `snail.py` · **Ch. 6**
  `rocket_launch.py`, `fractal_tree.py`, `guess_the_number.py` (new) · **Ch. 7**
  `hero_map.py`, `recursive_math.py`, `leap_year.py` (new) · **Ch. 8**
  `word_list_report.py`, `collatz_counter.py`, `letter_counter.py` · **Ch. 9**
  `dracula_report.py`, `regex_report.py` · **Ch. 10** `backpack.py`,
  `word_vault.py`, `map_sections.py` · **Ch. 11** `word_frequency_report.py`,
  `inverted_index.py`, `fibonacci_memo.py` · **Ch. 12** `stats_summary.py`,
  `top_letter_report.py`, `packing_and_zip.py` · **Ch. 13** `top_words_report.py`,
  `vocabulary_stats.py`, `markov_pipeline.py` · **Ch. 14** `find_duplicates.py`,
  `load_config.py`, `word_counter_shelf.py` · **Ch. 15** `time_library.py`,
  `copy_semantics.py`, `pure_vs_impure.py` · **Ch. 16** `time_methods.py`,
  `money_arithmetic.py` (a new `Money` class applying operator overloading to a
  fresh domain) · **Ch. 17** `world_builder.py`, `arcade_screen.py` · **Ch. 18**
  `deck_report.py`, `bridge_hand_deal.py`, `mro_report.py` · **Ch. 19**
  `word_extras.py`, `invoice_builder.py`, `poker_card_stats.py`, plus the
  chapter's classic `unittest` suite `test_word_extras.py` (18 tests).
- **Chapter 3 went from no exercise scaffolds at all to five** (`ex03`–`ex07`, covering its
  seven numbered exercises): the two bug-hunt scripts
  became `ex03_script_print.py` and `ex04_input_types.py` (intentional bugs
  preserved), and three new practice scaffolds were written — `ex05_bill_total.py`,
  `ex06_greeting.py`, `ex07_celsius_to_fahrenheit.py`.
- **Scaffold and spec alignment:** Chapter 12's `is_reducible` follows the
  scaffold's `word_set: set[str]` signature; Chapter 14's `ex02_add_word.py` was
  converted from `__main__` stubs to the house doctest shape (a `tempfile`-based
  spec, so nothing in the repo is touched by running it), verified against the
  reading's `db['opst']` capstone claim.
- **Chapter 8's coaching now tracks the reading it belongs to:** the outcomes,
  vocabulary, and pitfalls inherited from the book's `while`-loop chapter (which
  this reading does not cover) were removed, so the learning outcomes are the
  reading's actual sections — `for` loops over strings and collections,
  counting/accumulator patterns, the `in` operator, linear search, doctest.

### 2026-08-20 – 2026-08-21 — Every transcript re-verified against Python 3.14

Each reading's code snippets and REPL transcripts were executed and the quoted
output compared with what modern Python actually prints. The corrections:

- **Ch. 3:** the claim that in a script "only the value of the last expression is
  displayed" (with a REPL transcript as evidence) was wrong in both modes — a
  REPL prints every bare expression, a script prints none. Replaced with the true
  script-mode behavior, which is also the premise of Exercise 3.
- **Ch. 4:** `math.sqrt(5)` displayed the pre-3.11 17-digit repr
  (`2.2360679774997898`); current Python shows `2.23606797749979`.
- **Ch. 6:** `math.log10(0)` now reports `ValueError: expected a positive input`;
  the `IndentationError` transcript no longer shows a `^` caret line or an
  indented `File` line; and the infinite-recursion section's "almost 3000 frames"
  became the default limit of ~1000.
- **Ch. 9:** `check_word2` enforced the wrong constraint — it duplicated
  `check_word`'s "E not at index 2" instead of TOTEM's actual new rule ("E not at
  index 3"), so it wrongly accepted words like `BEGEM`. Constraint and comments
  corrected.
- **Ch. 11:** the list-as-key `TypeError` updated to the Python 3.11+ wording
  (`cannot use 'list' as a dict key (unhashable type: 'list')`), with a note that
  the message is version-dependent.
- **Ch. 12:** the quoted `t.remove('l')` error message brought up to date.
- **Ch. 13:** `print(punctuation)` corrected — this edition's local copy of the
  book (`pg43.txt`) contains no straight apostrophes, so the punctuation string
  is one character shorter than the original transcript.
- **Ch. 19:** the failing-`unittest` traceback now shows `File "<stdin>"`, which
  is what an interactive REPL reports; and the argument-packing `mean`
  cross-reference points at Chapter 12, where it is defined.
- **Annotations and coaching fixes:** `pop_first` and several shelf/pouch
  parameters gained real annotations (`list[str]`, `shelve.Shelf`,
  `list[object]`); Chapter 17's coaching note about the turtle coordinate system
  was wrong (the origin is the window center with y up, not the upper-left with y
  down); Chapter 18's unused `deepcopy` import removed; Chapter 20's instruction
  file and reading now agree on the three R's.
- Verified-exact data claims were left alone: 113,783 words in `words.txt`, the
  `pg345_cleaned.txt` regeneration and its 15,475 lines, the Jonathan 199/200 and
  Thomas 207 mention counts, the seeded deck shuffles, and the reducible-word and
  anagram capstones.

### 2026-08-18 — Transcript style unified, diagrams converted, two new exercises

- All REPL transcripts moved to a single `text` fence style with `>>>` prompts,
  and the state/object/stack diagrams that came across as SVG were converted to
  Mermaid (including the Chapter 4 stack diagram).
- Attribution footers standardized as "Adapted from Chapter N−1 of *Think Python
  …*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)" across Chapters 2–20.
- **New exercises:** Chapter 15 Exercise 4 (`make_copy` / `add_seconds`) and
  Chapter 16 Exercise 2 (`add_time` as a method).
- `## Virtual assistant exercises` subsections added where they were missing
  (Ch. 4, 12, 14–20), and `## Code Exploration` sections added to link each
  chapter's example programs from the reading.
- Stale references corrected: Chapter 19's `subtract` cross-reference → Ch. 13,
  Chapter 20's debugging-tools reference → Ch. 15, and Chapter 14's `shelve`
  transcript rebased from the Jupyter `config['data_dir']` idiom to the bare
  `captions` filename used here.

### 2026-08-17 — Exercises became scaffold files; data localized per chapter

- **Data:** the shared `data/` folder is gone. `words.txt`, `pg345.txt`,
  `pg1184.txt`, `pg43.txt`, and `photos/` moved into the chapters that use them,
  and code references bare filenames, so a chapter's scripts run from its own folder.
- **Exercises:** 73 code exercises extracted into `chapterXX/exercises/exNN_name.py`
  scaffolds with doctests and `# YOUR CODE HERE` stubs; the readings point at the
  scaffold instead of inlining an outline. Exercises that the book left unnumbered
  were numbered (Ch. 9, 10, 12, 13, 15, 16, 17, 18, 19).
- **Coaching:** the per-chapter instruction files' exercise sections were rebuilt
  to map 1:1 onto the readings with `File:` references (several had drifted to
  listing chapter topics or original-book exercises instead).
- **Fidelity restored where the adaptation had broken the exercise:** Chapter 18's
  Kangaroo exercise had lost the mutable-default bug it exists to teach (an
  casualty of adding type annotations), and Chapter 6's exercise headings were
  mislabeled relative to their content.

### 2026-06 → 2026-08-13 — All 19 book chapters migrated, plus a new Setup chapter

Every book chapter became a markdown reading, and a Setup chapter was written for
this edition. The per-chapter deltas from the notebooks:

- **chapter01 (new):** Setup — VS Code, Python, and assistant configuration.
  Written for this edition; no book counterpart.
- **chapter02** (book Ch. 1): conceptual intro and REPL examples added.
- **chapter03** (book Ch. 2): worked examples added; bug-hunt scripts added.
- **chapter04** (book Ch. 3): type conversion, fruitful/void functions, floor
  division, and modulus added, with additional exercises.
- **chapter05** (book Ch. 4): `jupyturtle` → standard `turtle`; worked drawing
  examples added.
- **chapter06** (book Ch. 5): stack diagrams replaced with text diagrams;
  recursion worked examples added.
- **chapter07** (book Ch. 6): stack diagram converted.
- **chapter08** (book Ch. 7): state diagram converted; doctested worked example added.
- **chapter09** (book Ch. 8): slice diagram converted; shell commands converted to
  terminal examples; regular-expression worked examples added.
- **chapter10** (book Ch. 9): state diagrams converted; list worked examples added.
- **chapter11** (book Ch. 10): state diagrams and call graphs converted;
  dictionary worked examples added.
- **chapter12** (book Ch. 11): `structshape` replaced with inline descriptions.
- **chapter13** (book Ch. 12): Markov-analysis worked examples added.
- **chapter14** (book Ch. 13): files/databases worked examples added; shell
  commands converted to terminal notes.
- **chapter15** (book Ch. 14): stack and object diagrams converted; class worked
  examples added.
- **chapter16** (book Ch. 15): methods worked examples added, including a second
  class to show special methods in a new domain.
- **chapter17** (book Ch. 16): state/object diagrams converted; class and `turtle`
  worked examples added.
- **chapter18** (book Ch. 17): inheritance worked examples (Card, Deck, Hand).
- **chapter19** (book Ch. 18): Python-extras worked examples and the `unittest` suite.
- **chapter20** (book Ch. 19): cross-references converted to repository numbering.
- **Release:** Jupyter notebooks, the `thinkpython/` package, and migration
  metadata removed; attribution footers and numbered exercise headings
  standardized across all 20 chapters.

## Attribution

- **Original work:** *Think Python: How to Think Like a Computer Scientist*,
  3rd edition by [Allen B. Downey](https://allendowney.com),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Adaptation:** [Titus Klinge](https://titusklinge.com), 2026
- **Adaptation license:**
  [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Code license:** [MIT](https://mit-license.org/) — see [LICENSE.md](LICENSE.md)
- **Upstream source:** [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)
