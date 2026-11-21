# Changelog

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
- **Exercises:** Restructured for AI pair-programming; added per-chapter example
  programs, exercise scaffolds, and doctests for self-checking
- **Coaching:** Per-chapter Copilot instructions (`.github/instructions/`) guide
  learners through exercises using a Socratic approach
- **Code style:** Added full type annotations (`list[str]`, `-> None`) throughout
  reading examples and example programs
- **Setup:** Added Chapter 1 (Setup) covering VS Code + Python + Copilot configuration
- **Transcripts:** Replaced Jupyter magics (`%%expect`, `%xmode`, `%%add_method_to`)
  with plain-text REPL transcript examples
- **File I/O:** Converted Jupyter shell commands (`!head`, `!tail`) to VS Code
  terminal examples
- **Numbering:** Repository chapter numbers are offset by 1 from book chapter
  numbers (e.g., `chapter02` = book Chapter 1)

## Release History

### 2026-11-21 — Chapter 4 Exercise 9 returns seconds, not a tuple

`compute_elapsed` used to return `tuple[int, int]` — eight chapters before
tuples are taught. Checked against the upstream 3rd-edition notebooks (unpacked
from this fork's own history, `3bd5072:chap03.ipynb`): Downey's book Ch. 3 has
four exercises (`print_right`, `triangle`, `rectangle`, `bottle_verse`) and
**no elapsed-time exercise at all**, so the tuple was never an upstream
constraint. And this repo already handles time arithmetic where Downey does —
`chapter15/exercises/ex01_subtract_time.py` returns **the interval in seconds**.

The exercise's actual lesson is "seconds must land in 0–59, so convert to
seconds, subtract, convert back with `//` and `%`". The pair was decoration on
that lesson. Now:

- `compute_elapsed(start_min, start_sec, end_min, end_sec) -> int` — the
  convert-and-subtract half.
- `minutes_and_seconds(total_seconds) -> str` — the convert-back half, so the
  `//` / `%` step stays inside the **graded** spec instead of being optional
  interactive code. Two graded functions instead of one; 6 doctests instead
  of 2, all verified against the chapter's `## Reference Solutions`.
- Wording stays plural ("1 minutes", "0 seconds") deliberately: picking
  "minute" vs "minutes" needs `if`, which is Chapter 6 — the same convention
  Exercise 6 already sets with "Here are 1 dimes."
- Reading note for Exercise 9 rewritten (no more `return (minutes, seconds)`
  instruction, no forward reference to Chapter 12; instead a link to Exercise
  6's take-and-keep pattern), and the instructions file's flow line and
  reference solution rewritten to match. **No `tuple` appears anywhere in
  chapter 4 now** (`grep -rn tuple chapter04/` is empty).

### 2026-11-21 — Long lines, and the verification checklist made honest

- **15 lines over 88 characters wrapped** across the examples in ch05, ch10,
  ch11, ch12, ch13, ch14, ch15, ch16 and ch17 — all of them `print` calls, two
  long signatures, one assignment and one docstring; none of them behavior. Every affected example
  was re-run and every doctest re-checked afterwards.
  One line stays long on purpose: `chapter14/exercises/ex01_replace_all.py:29`
  sits *inside* a doctest, and scaffold doctests are the spec the reference
  solutions are kept in sync with, so they stay byte-stable.
- **`AGENTS.md` verification checklist**: added the correct `unittest`
  invocation (`cd chapter19/examples && python3 -m unittest test_word_extras`,
  18 tests). The previous habit of running it from `chapter19/` discovers
  **zero** tests and exits 0 — a pass that tests nothing. Also wrote down the
  scaffold/reference verification method the repo had been asserting but not
  describing, including the trap that a method body from
  `### Exercise 1: Line.__eq__` must be bound onto `Line`, not onto the
  `Point` that also defines an `__eq__`.

### 2026-11-21 — README front door, and a `LICENSE.md`

- **`LICENSE.md` added.** The README said "MIT License (per-file)" but no
  per-file headers existed and the repo had no license file at all, so the
  claim was unenforceable. Now: MIT for the code and coaching files added by
  this adaptation, CC BY-NC-SA 4.0 for the adapted prose, plus a plain
  statement of what the chapter `*.txt` files are (Project Gutenberg copies,
  upstream's `words.txt`, the book's figures). The README's license lines
  point here.
- **Design note high on the README** ("Why the Tutor Won't Give You the
  Answer"): agent-only `## Reference Solutions`, doctests as the executable
  spec, per-exercise Socratic flows, concept boundaries, examples that never
  contain solutions — and the caveat in the same breath: these are
  prompt-level guardrails, not enforced sandboxing.
- **"Try It in 5 Minutes"**: four commands, each run from a clean clone
  before being written down. Step 4 deliberately shows a *failing* scaffold
  doctest, because that red is the learner's spec.
- **Status line**: what is finished, which nine chapters still have examples
  in their original framing (ch09, ch11–16, ch18–19), and the verified counts
  (44/47 example files pass doctests; 3 are turtle drawing programs).
- **Attribution audit**: all 20 chapter readings carry `## Attribution`, and
  each book-derived one cites the correct offset chapter (repo N = book N−1),
  the CC BY-NC-SA link, and the code-license line. No changes needed.

### 2026-11-21 — Chapter 4 gains reference solutions; `arcade_screen.py` gains doctests

- **`chapter04` had no `## Reference Solutions` section** — the only chapter
  with doctest scaffolds whose coach had no solution awareness, so the
  chapter's Socratic flow could only vibe-check a learner's `bottle_verse`.
  Added all six (Exercises 1–4, 6, 9), written to the scaffold doctests as
  the spec and **verified against them** (65 of the repo's 80 scaffold
  exercises now verify against their reference solutions with zero failures;
  the remaining 15 are turtle/REPL/print-style exercises whose scaffolds have
  no doctests, plus 2 prose-only references and 1 paste-target meta-exercise). The `## Solution awareness` line now points
  at the section instead of saying solutions live "only in the learner's
  scaffold doctests".
- **Exercise 4's `n = 1` doctest needs a conditional, which is Chapter 6.**
  With Chapter 4 tools alone the plural-only version passes the `n = 3`
  example and fails the `n = 1` one (verified) — `1 bottle` and `No more
  bottles` are unreachable without `if`. Recorded honestly in the
  agent-only file (coach: get `n = 3` green now, revisit after Chapter 6)
  and in one line of the scaffold's docstring, so a learner staring at a
  red doctest knows why.
- **`chapter17/examples/arcade_screen.py`** was the repo's only example with
  no method docstrings and no doctests, while its sibling `world_builder.py`
  is the gold standard. Added docstrings plus doctests for the pure surface
  (`Point.__eq__`, `translate`, `translated`, `Rectangle.make_points`,
  `make_lines`) — 21 passing tests, verified with `python3 -m doctest -v`
  from the chapter folder. Drawing methods keep their y-flip comment; no
  drawing code changed.

### 2026-11-21 — Verification sweep: every example now runs from a fresh clone

Ran the full check set on a clean clone: `py_compile` (128 files), doctests
(47 example files), end-to-end runs, relative links, `File:` refs, and the
concept-boundary greps. Two defects found, both fixed:

- **`chapter03/examples/pizza_party_planner.py`** was the only example that
  called `input()` at module level, with no `if __name__ == "__main__":` guard.
  Importing it (or running `python3 -m doctest` on it) stopped the program
  mid-import. The headcount work now lives in `main()` behind the guard, the
  same shape as `chapter02/examples/mission_control.py`. Output is unchanged.
- **Four examples read generated data files that are not committed** —
  `chapter09/examples/dracula_report.py` (`pg345_cleaned.txt`) and
  `chapter13/examples/{top_words_report,vocabulary_stats,markov_pipeline}.py`
  (`dr_jekyll.txt`) — so they raised `FileNotFoundError` on a fresh clone
  while the committed `pg345.txt` / `pg43.txt` sources sat beside them. Each
  example now performs the reading's own cleaning step (`is_special_line` +
  `clean_file`) before the report and prints one line saying so. Verified:
  the regenerated files are **byte-identical** to the ones the reading's REPL
  steps produce. Generated files stay out of git (`.gitignore` unchanged).

Verified clean, no changes needed: concept boundaries (no f-strings before
ch14, no `dict` before ch11, no `set` before ch19, no `turtle` before ch05),
relative links, and `File:` refs in the instructions files. See
`PUBREPORT.md` for the full command-by-command ledger.

### 2026-09-12 — Chapter 8: examples reframed as a detective's case

The three `chapter08/examples/` programs keep their names, code, and
doctests; module docstrings and the `main()` framing were sharpened
around one cohesive mystery theme: `word_list_report.py` is now "a
census of the case file" (counter, running max/min, `in` operator),
`letter_counter.py` is the "clue-letter hunt" (counter + linear search
with the `-1` sentinel), and `collatz_counter.py` leans into the real
unsolved-problem angle (``while`` + accumulator + hardest-number scan).
Reading `## Code Exploration` bullets updated to match.

### 2026-09-12 — Chapter 7: `geometry_helpers.py` rethemed as `hero_map.py`

`chapter07/examples/geometry_helpers.py` -> `hero_map.py`: the same
pure functions with return values from the reading's
incremental-development walk, now as a quest map — `distance` (the
Pythagorean theorem), a boolean `is_same_spot` that *reuses*
`distance`'s return value (composition), `circle_area`, and its inverse
`radius_for_area`. Doctests added to all four functions. `leap_year.py`
and `recursive_math.py` are unchanged (canonical boolean-function and
recursion-with-returns examples). Reading `## Code Exploration` bullet,
`.github/instructions/chapter07.instructions.md`, and the README
chapter-guide row updated to the new name.

### 2026-09-12 — Chapter 6: example docstrings sharpened (code frozen)

`chapter06/examples/` code is intentionally frozen: `rocket_launch.py`
mirrors the reading's `countdown`/`print_n_times` recursion,
`guess_the_number.py` uses a fixed `TARGET` (the `random` module is
first taught in Chapter 13), and `fractal_tree.py`'s `draw` function
must stay identical to Exercise 4's inline code. Module docstrings for
all three were rewritten to frame the "oh, that's cool" moments
(base case / recursive case, out-guessing the computer, the
fractal's one tiny rule).

### 2026-09-12 — Chapter 5: `shapes_kit.py` final drawing rethemed as a space scene

The generalization chain in `chapter05/examples/shapes_kit.py`
(`square` -> `polyline` -> `polygon` -> `arc` -> `circle`, plus `hop`)
stays exactly as the reading develops it; only the composed drawing in
`main()` changed: instead of an abstract row of square/heptagon/circle/
arc, it now composes the toolkit into a tiny space scene — a 5-point
star (a `polyline` with 144-degree turns), a planet with its moon
(two `circle` calls), a satellite (`polygon`), and a comet (`circle` +
`arc`), each part placed with `hop` (penup/pendown). Module docstring
updated to frame the reuse payoff. `snail.py` keeps its drawing and
gains a docstring that contrasts the two composition styles (`hop`
between parts vs. one continuous line). The exercise figures
(`images/pie-chart.png`, `images/flower.png`) are untouched; reading's
`## Code Exploration` bullet for `shapes_kit.py` updated.

### 2026-09-12 — Chapter 4: examples rethemed as a "band on tour"

Re-themed the three `chapter04/examples/` programs under one cohesive
theme — a rock band on tour (same concept coverage: function
definitions, parameters, void functions, `for`/`range`, function
composition, string repetition, `input()`/`int()`, arithmetic, named
constants):

- `examples/greeting_card.py` -> `examples/tour_poster.py`: a tiny
  poster-printing *library* — `print_rule` (string repetition),
  `print_centered` (`len` + floor-division padding, with a doctest),
  and `print_poster` composing both; the show details come from
  `input()`.
- `examples/recipe_scaler.py` -> `examples/merch_stand.py`: reads the
  expected crowd, then one small function plus three named per-100
  constants print a supply order scaled to the crowd.
- `examples/countdown_timer.py` -> `examples/showtime_countdown.py`:
  the pre-show countdown as separate void functions that call each
  other (countdown, lights out, band on stage).
- Reading's `## Code Exploration` bullets and the README chapter-guide
  row updated to the new names.

### 2026-09-12 — Chapter 3: `unit_conversion_desk.py` rethemed as `pizza_party_planner.py`

Re-themed the chapter's single worked example around a relatable "plan a
pizza party from a headcount" theme (same concept coverage as the old
"unit conversion desk", no constructs beyond Chapter 3 — still a flat
script: named upper-snake_case constants, `input()` with a string and an
`int()` conversion, arithmetic with `*` and a round-up `//` idiom, string
concatenation, and multi-argument `print`):

- `examples/unit_conversion_desk.py` -> `examples/pizza_party_planner.py`:
  reads a party name and a guest count, names every reusable number as a
  constant, evaluates the shopping-list expressions (the remainder-still-
  gets-a-pizza round-up trick is commented), and prints a formatted
  shopping-list report.
- Reading's `## Code Exploration` bullet reworded to describe the new
  program; `.github/instructions/chapter03.instructions.md` solution-
  awareness line and the README chapter-guide row now point at
  `pizza_party_planner.py`.

### 2026-02-14 — Chapter 17: rethemed examples as an "arcade world"

Rethemed the two `chapter17/examples/` programs around an engaging
tiny-arcade-world narrative (same `Point`/`Line`/`Rectangle` classes and
concepts — composition, equivalence vs. identity, shallow vs. deep copy,
polymorphism — kept intact so the chapter's exercises still align):

- `shape_library.py` -> `world_builder.py`: "build a tiny 2-D arcade world"
  — spawn a position, a laser beam, and a power-up box; demo identity vs.
  equality, the shallow-copy shared-Pit bug, a deep-copy "save game", and a
  polymorphic `render_world`. All 23 doctests preserved.
- `axes_and_rectangle.py` -> `arcade_screen.py`: the visual `turtle` version,
  now framed as the arcade's coordinate grid + power-up box.

Reading Code Exploration, the `chapter17.instructions.md` example notes,
and the `README.md` chapter row updated to the new names.

### 2026-02-14 — Chapter 10: rethemed examples as a "treasure hunt"

Rethemed the three `chapter10/examples/` programs under a cohesive
treasure-hunt / dungeon theme (same list concepts, more vivid framing):

- `shopping_list.py` -> `backpack.py`: an interactive "dungeon backpack"
  whose `take`/`toss`/`grab`/`where`/`gems`/`have` commands map to
  `append`/`remove`/`pop`/`index`/`count`/`in`, applied to the list passed
  in as a function argument.
- `word_filter.py` -> `word_vault.py`: "crack open the Word Vault" — reads
  `words.txt` (113,783 words) into a list once and hunts rare letters
  (`len`, `in`, `append` in a loop). Doctests added to the pure helpers.
- `list_chunks.py` -> `map_sections.py`: slice a long treasure map into
  sections and contrast a slice (copy) with an alias (shared object).
  Doctests added to `map_sections` / `section_count`.

Reading Code Exploration bullets, the `chapter10.instructions.md` example
list, and the `README.md` chapter row updated to the new names.

### 2026-02-14 — Chapter 2: replaced `chaos.py` with `mission_control.py`

Removed `chapter02/examples/chaos.py` (inherited from another textbook and
built on constructs the chapter has not taught yet) and replaced it with
`chapter02/examples/mission_control.py`, a very small "space launch" program
written for this edition. It previews each of the chapter's listed
ingredients once, in context: basic values (`int`/`float`), basic operations
(arithmetic, comparison, `str()`), variables, conditionals, repetition (a
`countdown` loop), functions, and inputs/outputs.

- Reading: Exercise 3 ("Explore a complete program") rewritten for
  `mission_control.py`; Attribution no longer credits the Zelle adaptation.
- `.github/instructions/chapter02.instructions.md`: solution-awareness note
  and the Exercise 3 coaching flow updated to the new program.
- `README.md` chapter table row updated to the new example.

### 2026-08-24 — Chapter 16: `is_after` section framed against the anti-spoiler policy

The "Comparing Time objects" section displays the Chapter 15 Exercise 2
solution (`is_after`) as book-inherited continuity; a sentence now tells
learners who already solved the exercise to skip ahead and invites others
to try the exercise before reading on, making the reference explicit
instead of a silent spoiler.

### 2026-08-24 — Editorial pass across all 20 chapters + cross-cutting files (M7 t14–t20)

Repo-wide editorial audit of all 20 chapters (quality, flow, pedagogy,
consistency), applied in per-chapter batches: t14 ch01–04, t15/t16 ch05–08,
t17 ch09–12, t18 ch13–14, t19 ch15–18, t20 ch19–20 + cross-cutting.

- **Concept-boundary enforcement:** example programs in pre-ch14 chapters
  rewritten to use only constructs taught by their chapter — f-strings (first
  taught in `chapter14`) replaced with concatenation/`str()`/`round()`, and in
  `chapter13` set/frozenset (first taught in `chapter19`) replaced with
  list/dict-key equivalents. Every rewritten program's output was re-captured
  and diffed byte-identical against the original (single exception:
  `chapter09/examples/regex_report.py`, 2 lines, from the phone-mask bug fix).
- **Reference Solutions:** added the missing agent-only `## Reference
  Solutions` sections to `.github/instructions/chapter05.instructions.md`,
  `chapter06.instructions.md`, and `chapter07.instructions.md`, each verified
  against its scaffold's doctests.
- **Stale references/claims fixed:** ch16 "Complete Time class" now calls
  `Time(...)` instead of the undefined `make_time`; ch17's opening no longer
  cites a nonexistent "day of the year" class; ch20's "five R's" corrected to
  the three R's Chapter 13 actually teaches (reading, running, ruminating), in
  both the reading and `chapter20.instructions.md`; ch10 and ch09
  cross-chapter references; ch11 Exercise 1's inline solution reworded to a
  hint (anti-spoiler); ch13's KeyError parenthetical corrected; ch19's
  solution-awareness line updated from the demo-era `uses_none_set` to
  `uses_none`, and its Code Exploration notes that `word_extras.uses_none`
  is the `any()`-based reading version, not Exercise 1's set-based answer.
- **Code Exploration:** added `## Code Exploration` sections to the ch09–12
  readings (pattern established in ch03/ch08).
- **Learner artifacts:** `.gitignore` extended to cover all ch14 learner
  artifacts (`camel-spotting-book.txt`, `word_counter`, `photos/new_notes.txt`).
- **Convention corrections (t20):** `AGENTS.md`'s Attribution bullet now
  points at the trailing `## Attribution` section — where the "Adapted from
  Chapter N−1 …" notice actually lives, uniformly, in all 19 book-derived
  readings — instead of claiming the readings open with it; media-dir
  convention unified across `AGENTS.md`, `README.md`, and
  `.github/copilot-instructions.md` to match reality (`chapter05/images/`
  figures, `chapter14/photos/` exercise data, present only where a chapter
  uses them); the "1–3 example programs" wording now acknowledges a chapter's
  `unittest` suite as a possible additional file (ch19); README's "Exercises"
  column relabeled "Exercise files" (it counts scaffold files) and
  `chapterNN`/`NN` placeholders unified to `chapterXX`/`XX`.

### 2026-08-22 — Chapter 3: added missing worked example (M7 t24)

New `chapter03/examples/unit_conversion_desk.py`: a flat, production-style
script (no functions, no f-strings) that reads one value with `input()` and
`float()`, evaluates three conversion expressions (km→miles, kg→pounds,
liters→gallons) against named constants, and prints a report using string
concatenation and multi-argument `print`. The reading gains a short
`## Code Exploration` pointer to the script, `chapter03.instructions.md`
states the examples/ folder holds the chapter's worked example (no exercise
solutions), and the README chapter-guide row for ch3 now links it.

### 2026-08-22 — Chapter 19: demo script replaced by examples/ (M7 t21)

`chapter19/demo_python_extras.py` deleted; three new production-style worked
examples added under `chapter19/examples/`: `word_extras.py` (set operations,
`Counter`, `defaultdict`, comprehensions, conditional expressions, and
`any`/`all` re-homed from the reading and applied to the chapter-local
`words.txt`), `invoice_builder.py` (`Product`/`Invoice` namedtuples with a
`**kwargs`-packing builder, a validating factory, and a summary renderer),
and `poker_card_stats.py` (the reading's `Card` and `Deck` classes — keeping
the loop-based `Deck.__str__`, since the comprehension version is the
Exercise 6 solution — with a seeded deal and rank/suit statistics via
`Counter` and set operations). Also shipped `test_word_extras.py`, the
chapter's classic `unittest` suite: `unittest.TestCase` classes over
`word_extras` with happy-path and error-path tests, run from the chapter19
folder with `python3 -m unittest discover -s examples -v` (all 18 tests pass);
the reading's unittest section and the chapter instructions now point at it.
The demo's exercise-solution code — `uses_none_set` (Exercise 1), `can_spell`
(Exercise 2), `PokerHand.partition` (Exercise 3), `fibonacci` (Exercise 4),
`binomial_coeff` (Exercise 5), and `Deck.__str__` (Exercise 6) — was extracted
into a new agent-only `## Reference Solutions` section in
`chapter19.instructions.md` (each verified against its scaffold's doctests);
the reading's Code Exploration section, the chapter instructions'
solution-awareness lines, and the README Chapter Guide row now point at
`examples/` instead of the demo.

### 2026-08-22 — Chapter 18: demo script replaced by examples/ (M7 t20)

`chapter18/demo_inheritance.py` deleted; three new production-style worked
examples added under `chapter18/examples/`: `deck_report.py` (the
reading's `Card` and `Deck` classes re-homed as a self-contained card
library — class variables, the comparison methods that make sorting work,
a seeded shuffle for deterministic output, and a suit/rank summary
report built from loops and a dict counter), `bridge_hand_deal.py`
(inheritance in action — the full `Deck` → `Hand` → `BridgeHand`
hierarchy, `isinstance` vs. `type` checks, polymorphic `move_cards`
dealing 13-card bridge hands, and high card point counting), and
`mro_report.py` (a small MRO inspector applying the reading's
`find_defining_class` to a `Vehicle` → `Car` → `ElectricCar` hierarchy,
including an overridden method and a missing-method case). The demo's
exercise-solution code — `Trick.find_winner` (Exercise 1), the six
`PokerHand` classification methods (Exercises 2–6), and the fixed
`Kangaroo` class (Exercise 7) — was extracted into a new agent-only
`## Reference Solutions` section in `chapter18.instructions.md` (each
verified against its scaffold's doctests); the reading's Code Exploration
section, the chapter instructions' solution-awareness lines, and the
README Chapter Guide row now point at `examples/` instead of the demo.

### 2026-08-22 — Chapter 17: demo scripts replaced by examples/ (M7 t19)

`chapter17/demo_classes_and_objects.py` and `chapter17/draw_shapes.py`
deleted; two new production-style worked examples added under
`chapter17/examples/`: `shape_library.py` (the reading's `Point`, `Line`,
and `Rectangle` classes re-homed as a self-contained geometry library —
`__init__`/`__str__`/`__eq__` from Chapters 15–16, an `assert`-checked
invariant in `Rectangle`, impure `translate`/`grow` vs. pure `translated`,
and a `render_shapes` function showing polymorphism across the shape
types) and `axes_and_rectangle.py` (the former `draw_shapes.py` turtle
program re-homed as-is — raw-coordinate Point/Line/Rectangle drawing
with the y-axis flipped so the pictures line up with the object
diagrams' "y grows down" convention). The demo's exercise-solution code
(`Line.__eq__`, `Line.midpoint`, `Rectangle.midpoint`,
`Rectangle.make_cross`, and the `Circle` class) was extracted into a new
agent-only `## Reference Solutions` section in `chapter17.instructions.md`
(each verified against its scaffold's doctests); the reading's Code
Exploration section, the chapter instructions' solution-awareness lines,
and the README Chapter Guide row now point at `examples/` instead of the
demos.

### 2026-08-22 — Chapter 16: demo_classes_and_methods.py replaced by examples/ (M7 t18)

`chapter16/demo_classes_and_methods.py` deleted; two new production-style
worked examples added under `chapter16/examples/`: `time_methods.py` (the
reading's `Time` class re-homed as a self-contained library — both calling
syntaxes for methods, the static `int_to_time` factory, `__init__` with
field validation, `__str__`, the `is_after` comparison method, and
invariant debugging with `is_valid` plus `assert`/`try-except`) and
`money_arithmetic.py` (a new `Money` class applying the same
special-method pattern to a new domain, with operator overloading via
`__add__`, a static `from_cents` factory using `divmod`, and an
`is_valid` invariant with `assert` checks). The demo's exercise-solution
code (the `Date` class suite for Exercise 1 and the
`Time.add_time`/`Time.__add__` methods for Exercise 2) was extracted into
a new agent-only `## Reference Solutions` section in
`chapter16.instructions.md` (each verified against its scaffold's
doctests); the reading's Code Exploration section, the chapter
instructions' solution-awareness lines, and the README Chapter Guide row
now point at `examples/` instead of the demo.

### 2026-08-22 — Chapter 15: demo_classes_and_functions.py replaced by examples/ (M7 t17)

`chapter15/demo_classes_and_functions.py` deleted; three new production-style
worked examples added under `chapter15/examples/`: `time_library.py` (the
reading's `Time` material re-homed as a small time-arithmetic library —
`make_time`-style construction, `print_time` with f-string formatting,
`time_to_int`/`int_to_time` base-60 conversion combining Chapters 7 and 12,
a design-first pure `add_time`, a `check_time` field-range validator that
returns error strings, and the `describe_object` debugging helper),
`copy_semantics.py` (aliasing vs `copy.copy` shallow copy vs `deepcopy`
on a `Sensor` class with a nested list attribute — the case the reading
defers to Chapter 17), and `pure_vs_impure.py` (a pure `scale_prices` vs
an impure `apply_fee` over one small `Ticket` class). The demo's
exercise-solution functions (`subtract_time`, `is_after`, the `Date` class
functions, and `make_copy`/`add_seconds`) were extracted into a new
agent-only `## Reference Solutions` section in `chapter15.instructions.md`
(each verified against its scaffold's doctests); the reading's Code
Exploration section, the chapter instructions' solution-awareness lines,
and the README Chapter Guide row now point at `examples/` instead of the demo.

### 2026-08-22 — Chapter 14: demo_files_and_databases.py replaced by examples/ (M7 t16)

`chapter14/demo_files_and_databases.py` deleted; three new production-style
worked examples added under `chapter14/examples/`: `find_duplicates.py`
(`os.walk` over the chapter-local `photos/` directory, MD5 digests with
`hashlib`, a digest -> paths dictionary reported with f-strings, and a
`try/except FileNotFoundError` for a missing directory),
`load_config.py` (loading `photo_report_config.yaml` with `yaml.safe_load`,
missing-key fallbacks with a check-before-using pattern, and graceful
handling of a missing config file), and `word_counter_shelf.py` (a
persistent word counter in a `shelve` store over `words.txt`, using the
reading's read-modify-write pattern from the "Storing data structures"
section). The demo's exercise-solution functions (`replace_all`, `add_word`,
`is_image`/`add_path`/`walk_images`) were extracted into a new agent-only
`## Reference Solutions` section in `chapter14.instructions.md` (each
verified against its scaffold's doctests); the reading's Code Exploration
section, the chapter instructions' solution-awareness lines, and the
README Chapter Guide row now point at `examples/` instead of the demo.

### 2026-08-22 — Chapter 13: demo_text_analysis.py replaced by examples/ (M7 t15)

`chapter13/demo_text_analysis.py` deleted; three new production-style
worked examples added under `chapter13/examples/`: `top_words_report.py`
(word-frequency counter over the chapter-local `dr_jekyll.txt`, stopword
removal via `subtract` on an indexed stopword set, top-N ranking with
`second_element` as a sort key — Chapter 13 counters and dictionary
subtraction combined with Chapter 12's tuple sort-key pattern),
`vocabulary_stats.py` (the vocabulary as a set, a word-length histogram,
and a seeded weighted `random.choices` sample), and
`markov_pipeline.py` (the reading's unigram-keyed Markov example re-homed:
`add_bigram`/`process_word` build the `successor_map` over the book and
`generate_markov_text` walks it with a fixed seed — deliberately distinct
from the bigram-keyed exercise solutions, which stay out of the examples).
The demo's exercise-solution functions moved to a new agent-only
`## Reference Solutions` section in
`.github/instructions/chapter13.instructions.md`, carried over unchanged
from the corrected demo: `count_trigram` + `process_word_trigram` (ex01),
`add_trigram` (ex02), and the 50-word generation block (ex03 — a pipeline
on Exercise 2's bigram-keyed `successor_map`). M5/M6 fixes preserved:
the 2026-08-20 Chapter 13 Deep Pass's parameterized-generic counter
annotations (`dict[tuple[str, str], int]`, `dict[tuple[str, str, str], int]`),
its verified Markov math ("said the lawyer" trigram capstone, `('half',
'a') -> ['bee']` song check, seeded generation outputs), and the
punctuation-set fix for the local `pg43.txt` (no straight apostrophes) —
the latter staying in the reading transcript. Solution-awareness and
environment-default lines updated; README Chapter Guide row updated.

### 2026-08-22 — Chapter 12: demo_tuples.py replaced by examples/ (M7 t14)

`chapter12/demo_tuples.py` deleted; three new production-style worked
examples added under `chapter12/examples/`: `stats_summary.py` (re-homing
the reading's `min_max`/`mean`/`trimmed_mean` as a small stats module
showing tuple returns, unpacking, and `*args` packing),
`top_letter_report.py` (letter histogram over the chapter-local
`words.txt` ranked via `(count, letter)` key tuples, with
`second_element` as a sort key and `invert_dict` grouping letters by
count — Chapter 12 tuple comparison combined with Chapter 11
counters), and `packing_and_zip.py` (`*args` total/average, `zip`
pairing of two score lists with unpacking, and unpacking into a
call via `divmod(*pair)`). The demo's exercise-solution functions moved
to a new agent-only `## Reference Solutions` section in
`.github/instructions/chapter12.instructions.md`, adapted to the
scaffolds' signatures: `shift_word` (ex02), `most_frequent_letters`
plus `second_element` (ex03), `build_anagram_dict` plus `sort_word`
and the `value_length`/`find_anagram_groups` program part (ex04),
`word_distance` (ex05), `is_metathesis` plus an adapted
`find_metathesis_pairs` program part (ex06 — now the two-word test the
scaffold specifies, with an anagram check the demo's whole-list
version got for free from its grouping), and `get_children` /
`is_reducible` plus a longest-word driver (ex07 — now the scaffold's
two-argument `word_set` signature; memoization noted as optional). All
scaffold doctests verified green against these solutions (16/16
passing); the reducible-words driver re-verified over the full
`words.txt` (6,726 reducible words; longest 10 letters). Solution-
awareness and environment-default lines updated to point at the new
section and examples; README Chapter Guide row updated.

### 2026-08-22 — Chapter 11: demo_dictionaries.py replaced by examples/ (M7 t13)

`chapter11/demo_dictionaries.py` deleted; three new production-style
worked examples added under `chapter11/examples/`: `word_frequency_report.py`
(first-letter and word-length histograms over the chapter-local
`words.txt`, built with the `get(key, 0) + 1` collection pattern and
`key_with_max_count` scanning — Chapter 11 dictionaries combined with
Chapter 8 file reading), `inverted_index.py` (letter → list of words,
using the list-of-values accumulation pattern `index[first] =
index.get(first, []) + [word]` and KeyError-safe `words_starting_with`
lookups), and `fibonacci_memo.py` (the reading's slow vs. memoized
fibonacci compared by counting recursive calls instead of timing). The
demo's exercise-solution functions (`value_counts_get`, `has_duplicates`,
`find_repeats`, `add_counters`, `is_interlocking`) moved to a new
agent-only `## Reference Solutions` section in
`.github/instructions/chapter11.instructions.md`, replacing the
`# NOTE:` solution markers that the 2026-08-20 Chapter 11 deep pass had
added to the demo (the solution code itself is carried over unchanged
from that corrected demo; the deep pass's transcript `TypeError`
wording fix stays in the reading and Common Pitfalls). `is_interlocking`
now carries the scaffold's required-`word_set` signature and third
False-doctest instead of the demo's optional-argument version. All five
solutions verified against their scaffold doctests (13/13 passing);
capstones re-verified (113,783 words; interlocking loop uses the
two-argument call fixed on 2026-08-17). Solution-awareness and
environment-default lines updated to point at the new section and
examples; README Chapter Guide row updated.

### 2026-08-22 — Chapter 10: demo_lists.py replaced by examples/ (M7 t12)

`chapter10/demo_lists.py` deleted; three new production-style worked
examples added under `chapter10/examples/`: `word_filter.py` (loading
the chapter-local `words.txt` into a list, filtering by length range,
counting words containing a letter — Chapter 10 lists combined with
Chapter 8 file reading), `shopping_list.py` (an interactive manager
wrapping `append`, `remove`, `pop`, `index`, and `count` with
membership tests and a summary, showing mutation through list
parameters), and `list_chunks.py` (splitting a list into chunks with
slices and contrasting the aliasing of `b = a` with the copy made by
`b = a[:]`). The demo's exercise-solution functions (`is_anagram`,
`is_palindrome`, `reverse_sentence`, `total_length`) moved to a new
agent-only `## Reference Solutions` section in
`.github/instructions/chapter10.instructions.md`; each was verified
against its scaffold's doctests (14/14 passing) and the capstone
numbers (anagrams of `takes`; 7 palindromes with 7+ letters;
total length 902,728). Solution-awareness lines updated to point
there; README Chapter Guide row updated to the new examples.

### 2026-08-22 — Chapter 9: demo_strings_re.py replaced by examples/ (M7 t11)

`chapter09/demo_strings_re.py` deleted; two new production-style
worked examples added under `chapter09/examples/`: `dracula_report.py`
(line/mention counts over the chapter-local `pg345_cleaned.txt` using
Chapter 8 counters and search patterns combined with Chapter 9 string
methods and slicing) and `regex_report.py` (`re.search`, `re.match`,
and `re.sub` over a built-in sample text, including alternation,
optional characters, a phone-number pattern, and British-to-American
spelling substitution). The demo's exercise-solution functions
(`head`, `check_word`, `check_word2`) moved to a new agent-only
`## Reference Solutions` section in
`.github/instructions/chapter09.instructions.md`, with the Monte
Cristo project noted as an approach-level reference (pattern
`\bpale(s|d|ness)?\b|\bpallor\b`, 223 case-sensitive lines); each
solution was verified against its scaffold's doctests. Solution-
awareness lines updated to point there.

### 2026-08-22 — Chapter 8: demo_iteration_search.py replaced by examples/ (M7 t10)

`chapter08/demo_iteration_search.py` deleted; three new production-style
worked examples added under `chapter08/examples/`: `word_list_report.py`
(counting words in `words.txt`, longest/shortest via running max/min
accumulators, percentage containing "e"), `collatz_counter.py` (`while`
loops with step counters and conditional updates, plus a hardest-number
search), and `letter_counter.py` (linear search over a string with an
index variable and `len`, combined with Chapter 7 return-value design
including a sentinel index). The demo's exercise-solution functions
(`uses_none`, `uses_only`, `uses_all`, `check_word`, `word_score`,
`uses_all` composed from `uses_any`) moved to a new agent-only
`## Reference Solutions` section in
`.github/instructions/chapter08.instructions.md`; solution-awareness
lines updated to point there.

### 2026-08-22 — Chapter 7: demo_return_values.py replaced by examples/ (M7 t9)

`chapter07/demo_return_values.py` deleted; three new production-style
worked examples added under `chapter07/examples/`: `geometry_helpers.py`
(the reading's `circle_area` and incrementally developed `distance` as
pure functions with doctests, plus `is_same_point` composing one
function's return value in an expression), `recursive_math.py` (the
demo's `factorial` with `isinstance` input validation, `fibonacci`, and
a `factorial_verbose` scaffolding variant showing the flow of execution
with a doctest on its printed output), and `leap_year.py` (new: boolean
functions in the concise `return x % y == 0` form — `is_divisible` and
`is_leap_year` with conditional returns — plus a `leap_years` for-loop
printer and an `input()` + `int()` conversion in `main`). None contain
exercise solutions; only chapters 7 and earlier concepts are used (no
`while`, no lists/dicts). Refs updated in
`.github/instructions/chapter07.instructions.md` (solution awareness
rewritten to the new convention — examples/ = worked programs, no
exercise solutions; coach with hints, never paste; scaffold doctests are
the executable spec; this pure worked-example chapter gets no
`## Reference Solutions` section) and the README Chapter Guide row.
The reading contained no references to the demo script, so it is
unchanged.

### 2026-08-22 — Chapter 6: demo scripts replaced by examples/ (M7 t8)

The two demo scripts (`countdown.py`, `draw_tree.py`) deleted; three new
production-style worked examples added under `chapter06/examples/`:
`rocket_launch.py` (the old recursive `countdown`/`print_n_times` demo
re-cast as a launch countdown with base-case/recursive-case docstrings
and a `main()` guard), `fractal_tree.py` (the old recursive turtle tree
with the same window/`exitonclick` pattern, now under an `if __name__ ==
"__main__":` guard), and `guess_the_number.py` (new: a fixed-tries
number-guessing game combining `input()` + `int()` conversion, chained
conditionals for feedback, a boolean `won` flag, a top-level `for` loop,
and a final win/lose conditional — no `while` loops, no later-chapter
concepts). None contain exercise solutions. Refs updated in the reading
(Code Exploration section and Exercise 4), `.github/instructions/chapter06.instructions.md`
(solution awareness rewritten to the new convention — examples/ = worked
programs, no exercise solutions; coach with hints, never paste; Exercise 4
now points at `examples/fractal_tree.py`), and the README Chapter Guide row.

### 2026-08-22 — Chapter 5: turtle demo scripts replaced by examples/ (M7 t7)

The three demo scripts (`draw_square.py`, `draw_shapes.py`, `draw_snail.py`)
deleted; two new production-style worked examples added under
`chapter05/examples/`: `shapes_kit.py` (the chapter's generalization chain —
`square`, `polyline`, `polygon`, `arc`, `circle` — composed in a `main()`
that draws a square, heptagon, circle, and half-circle arc, with a `hop()`
pen-up/pen-down repositioning helper) and `snail.py` (the old snail shape:
`polygon` + `arc` + `circle` composed into one continuous drawing). Both
carry over the demo scripts' worked content unchanged — the π-based arc
step math (`arc_length = 2 * pi * r * angle / 360`, `length = arc_length /
n`, `step_angle = angle / n`) and the pen-up/pen-down move handling — plus
the original `speed`/`exitonclick` window pattern, now under `if __name__
== "__main__":` guards. No exercise solutions appear in the examples (the
pie/flower code stays only in the scaffolds). Refs updated in the reading
tip, `.github/instructions/chapter05.instructions.md` (solution awareness
rewritten to the new convention — examples/ = worked turtle programs, no
exercise solutions; coach with hints), and the README Chapter Guide row.

### 2026-08-22 — Chapter 4: demo_functions.py replaced by examples/ (M7 t6)

`chapter04/demo_functions.py` deleted; three new production-style worked
examples added under `chapter04/examples/`: `greeting_card.py` (void
functions, one function calling another, string repetition, `input()`),
`recipe_scaler.py` (`input()` + `int()`, arithmetic, small functions), and
`countdown_timer.py` (`for` loops with `range()`, parameterized void
functions). None contain exercise solutions — the demo's worked content was
re-cast as standalone programs. Refs updated in the reading (Code
Exploration section) and `.github/instructions/chapter04.instructions.md`
(solution-awareness line rewritten; the stale "exercise solutions" wording
in the Environment Defaults bullet fixed). Pure worked-example chapter — no
`## Reference Solutions` section created. README Chapter Guide row now links
the three example files.

### 2026-08-22 — Chapter 3: bug-hunt scripts moved to exercises/ + new practice exercises (M7 t5)

The two bug-hunt scripts `demo_print.py` and `demo_input.py` moved from the
chapter root into `chapter03/exercises/` as `ex03_script_print.py` and
`ex04_input_types.py` (intentional bugs preserved; short "find the bug"
module docstrings added). Three new house-shape scaffold exercises added to
close the chapter's zero-scaffold gap: `ex05_bill_total.py`,
`ex06_greeting.py`, `ex07_celsius_to_fahrenheit.py` (arithmetic, string
concatenation, and conversion/precedence respectively; doctests are the spec).
Reading exercise list (now 7 numbered exercises), `.github/instructions/
chapter03.instructions.md` (solution-awareness line rewritten, Exercise 5–7
coaching flows, and a new agent-only `## Reference Solutions` section), and the
README Chapter Guide row all updated to the new paths and counts.

### 2026-08-22 — Chapter 2: chaos.py re-homed to examples/ (M7 t4)

`chapter02/chaos.py` moved to `chapter02/examples/chaos.py`, gaining a short
module docstring (Chapter 2's single worked example; code otherwise
unchanged). No new exercise scaffolds — the chapter's exercises remain
REPL drills plus the chaos.py exploration. Refs updated in the reading
(Exercise 3), `.github/instructions/chapter02.instructions.md`
(solution-awareness line and Exercise 3 flow), and the README Chapter
Guide.

### 2026-08-22 — M7 examples restructure: global convention changes

M7 examples restructure begins: global convention changes — per-chapter
`examples/` directories replace demo scripts; exercise solutions move from
demo files into per-chapter instructions' agent-only `## Reference Solutions`
sections; the `# NOTE:` demo solution-marker convention is retired. Affected
files: AGENTS.md, README.md, .github/copilot-instructions.md. Per-chapter
content changes follow in subsequent tasks.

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
