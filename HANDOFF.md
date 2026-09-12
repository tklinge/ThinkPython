# Handoff: Examples & Exercises Quality Pass (remaining chapters)

## What this is

A pass over the self-paced *ThinkPython* textbook with an eye on the **examples**
(and a lighter touch on the **exercises**). The goal: each chapter's example
programs should demonstrate **best practices** (style, docstrings, typing) and
showcase **everything the student has learned up to that point** in an
**engaging and exciting** way — the "oh, this is how I could apply something in
this chapter!" moment.

This document is the handoff so a second agent can continue the work that was
started in this session. Read it top to bottom, then follow the **Playbook**.

## Status: what's already done

The approach was **piloted on 3 chapters (early / mid / late)** and committed
as `9f2fe03` — *"examples pass (pilot): retheme ch02/10/17 examples as engaging
missions."* These three are **done and are the gold-standard references**:

| Chapter | Before | After (theme) |
|---|---|---|
| ch02 (Variables & Expressions) | `chaos.py` (foreign; used a `for` loop not yet taught) | `mission_control.py` — a space launch |
| ch10 (Lists) | `word_filter.py`, `shopping_list.py`, `list_chunks.py` | `backpack.py`, `word_vault.py`, `map_sections.py` — a treasure hunt |
| ch17 (Classes & Objects) | `shape_library.py`, `axes_and_rectangle.py` | `world_builder.py`, `arcade_screen.py` — a tiny arcade world |

**Read these files first** — they are the template for tone, structure, docstring
style, typing, doctests, and how the reading/instructions/README/CHANGELOG were
updated:

- `chapter02/examples/mission_control.py`
- `chapter10/examples/backpack.py`, `word_vault.py`, `map_sections.py`
- `chapter17/examples/world_builder.py`, `arcade_screen.py`

Also see the dated `CHANGELOG.md` entries for each of the three (they describe
exactly which prose was touched) and `PLAN.md` (the pilot plan + decisions).

## User's decisions & preferences (do not revisit)

1. **Scope:** work chapter-by-chapter and **commit in batches**; the user reviews
   periodically. Do not try to do all 15 remaining chapters in one giant commit.
2. **Intervention:** Chapter *content* (the reading) stays ~the same — only the
   example references and the prose immediately around them may change. The
   **examples themselves are fair game to retheme freely**, as long as each
   showcases the chapter's new concepts. More than one example per chapter is fine.
3. **Themes:** **standalone, fun theme per chapter** (a launch, a treasure hunt,
   an arcade…). Do NOT attempt one cross-chapter running story — the user judged
   that too risky. Each chapter's theme should be self-contained and motivating.
4. **Exercises:** keep them **small, self-contained, and focused on the chapter's
   learning objectives**. In the pilot the exercises were left unchanged (they
   were already fine). For the remaining chapters, **double-check** the exercises
   and **only change them if appropriate** (e.g., if one is too large, leaks the
   theme poorly, or isn't focused). If you change a scaffold, keep its doctests in
   sync with the `## Reference Solutions` in that chapter's `.github/instructions/`
   file (never show solutions to a learner).
5. **Constraints:** keep the folder structure. You **may rename example files**
   (the pilot did) but **must update every link** that references them so no
   inter-file link breaks. Concept boundaries must be respected (below).
6. **Data-file examples are welcome:** keep the pattern where a chapter has a
   data file and the example reads it (e.g., `word_vault.py` reads `words.txt`
   with 113,783 words — processing that many is a genuinely impressive
   "oh, lists do *that*?" moment). Self-contained (hardcoded) examples are also
   fine; either is acceptable.

## The Playbook (repeat per chapter)

1. **Read** `chapterNN/reading-NN-*.md`:
   - Note the chapter's **concepts** (its section headings) — especially the
     *new* ones this chapter introduces.
   - Note the **Code Exploration** section's bullets describing the examples.
2. **Read** every file in `chapterNN/examples/`.
3. **Read** `.github/instructions/chapterNN.instructions.md` and note every
   reference to the example files (the *Solution awareness* line and any coaching
   flow steps that name them).
4. **Design the retheme.** Pick an engaging, self-contained theme that makes the
   student feel "I could *apply* this." Preserve the **same concept coverage** the
   old examples had (list the concepts each old example showcases, and make sure
   the new ones cover at least the same ground). Keep roughly the same number of
   example files.
5. **Rewrite the example files** (rename freely). Every example must have:
   - A **module docstring** that cites the chapter and explains, concretely, what
     it showcases and how to run it.
   - **Full modern type annotations** (`list[str]`, `-> None`, `list[int] | list[str]`…
     use `X | Y` unions, not `Optional`).
   - **Per-function docstrings** (Google-style `Attributes:` for classes is fine).
   - **Doctests** on every *pure* function (the executable self-check). For
     interactive/input-based or turtle programs, doctests may be omitted, but the
     pure helpers should have them.
   - An `if __name__ == "__main__":` guard that runs a short, **engaging demo**
     (print something exciting, not just raw data).
   - **Concept boundaries** (below) — no construct from a later chapter.
6. **Update the reading's** Code Exploration bullets: new file names, working
   links, and descriptions that match the new theme/behavior (and any output
   numbers it quotes).
7. **Update the instructions file's** example references (Solution awareness +
   coaching flow) to the new names.
8. **Update the `README.md`** chapter table row if it lists the example files.
9. **Add a dated `CHANGELOG.md` entry** describing the retheme (old→new names,
   theme, concepts preserved, and which prose was touched).
10. **Verify** (the checklist below).
11. **Commit** the batch with a descriptive message (see commit-style examples).

## Concept boundaries (HARD rule — the examples must not reach ahead)

An example in `chapterNN` may only use constructs taught through `chapterNN`.
From the repo's own editorial notes (see `CHANGELOG.md`, the M7 entry):

- **f-strings:** only from **chapter 14** onward. In chapters 02–13 use string
  concatenation, `str()`, `round()`, and multi-argument `print()`.
- **`set` / `frozenset`:** only from **chapter 19** onward.
- **`dict`:** only from **chapter 11** onward.
- **turtle graphics:** only from **chapter 5** onward.
- Otherwise, "only the chapter and earlier ones." When unsure, check where the
  construct is first taught in the readings.

**Verify your work** for ch02–13 examples: `grep -n "f'" chapterNN/examples/*.py`
should return nothing (outside comments/docstrings).

## House conventions (from `AGENTS.md` — read it)

- **Numbering offset:** repo chapter N = book chapter N−1. Cross-chapter links
  use repo numbering: `[Chapter X](../chapterXX/reading-XX-topic.md)`.
- **Code fences:** `python` for scripts/doctests, `text` for REPL transcripts
  (`>>>`), `bash` for shell. Never `python` fencing with `>>>` prompts (except
  doctests inside docstrings).
- **Examples never contain exercise solutions.** When a reading says exercise
  solutions live elsewhere, keep it that way.
- **Reference solutions** live agent-only in each chapter's
  `.github/instructions/chapterNN.instructions.md` `## Reference Solutions`
  section. If you edit an exercise scaffold, keep its doctests in sync with that
  section. Never show solutions to a learner.
- **Substantive edits get a dated `CHANGELOG.md` entry** (you're adding one per
  chapter anyway).

## Remaining chapters to process

ch01 (Setup) and ch20 (Final Thoughts) have **no examples** — skip them. The 15
content chapters still to retheme, with their **current** example files:

| Chapter | Topic | Current example files |
|---|---|---|
| chapter03 | Variables and Statements | ~~`unit_conversion_desk.py`~~ → `pizza_party_planner.py` (batch 1) |
| chapter04 | Functions | ~~`countdown_timer.py`, `greeting_card.py`, `recipe_scaler.py`~~ → `showtime_countdown.py`, `tour_poster.py`, `merch_stand.py` (batch 1) |
| chapter05 | Functions and Interfaces | `shapes_kit.py` (space-scene finale), `snail.py` (batch 1) (turtle) |
| chapter06 | Conditionals and Recursion | `rocket_launch.py`, `fractal_tree.py` (locked to Exercise 4), `guess_the_number.py` (fixed TARGET — `random` is ch13+) (batch 2: docstrings only) |
| chapter07 | Return Values | ~~`geometry_helpers.py`~~ → `hero_map.py`; `leap_year.py`, `recursive_math.py` kept (batch 2) |
| chapter08 | Iteration and Search | `letter_counter.py`, `word_list_report.py`, `collatz_counter.py` (batch 2: mystery reframe, code frozen) |
| chapter09 | Strings and Regular Expressions | `dracula_report.py`, `regex_report.py` |
| chapter11 | Dictionaries | `fibonacci_memo.py`, `inverted_index.py`, `word_frequency_report.py` |
| chapter12 | Tuples | `packing_and_zip.py`, `stats_summary.py`, `top_letter_report.py` |
| chapter13 | Text Analysis and Generation | `markov_pipeline.py`, `top_words_report.py`, `vocabulary_stats.py` |
| chapter14 | Files and Databases | `find_duplicates.py`, `load_config.py`, `word_counter_shelf.py` |
| chapter15 | Classes and Functions | `copy_semantics.py`, `pure_vs_impure.py`, `time_library.py` |
| chapter16 | Classes and Methods | `money_arithmetic.py`, `time_methods.py` |
| chapter18 | Inheritance | `bridge_hand_deal.py`, `deck_report.py`, `mro_report.py` |
| chapter19 | Python Extras | `invoice_builder.py`, `poker_card_stats.py`, `word_extras.py` (+ `test_word_extras.py`) |

**Suggested batching** (commit per batch, user reviews between): e.g.
batch A = ch03–06, batch B = ch07–09, batch C = ch11–13, batch D = ch14–16,
batch E = ch18–19. Adjust as you see fit.

### Chapter-specific cautions

- **chapter05** `shapes_kit.py` / `snail.py` are **turtle** programs. NOTE:
  the PNGs in `chapter05/images/` (`flower.png`, `pie-chart.png`) are
  **exercise** figures (Exercises 4 and 5 in the reading), not captured
  outputs of the example programs — retheming the example drawings does
  not affect them (verified 2026-09-12). If you retheme these, either keep
  the exact same turtle output (so the PNGs stay valid) or regenerate + re-link
  the images. **Be careful** — a retheme that changes the drawing breaks the
  figure references. Consider a lighter touch here (polish framing without
  changing the drawing) unless the images can be regenerated.
- **chapter19** `word_extras.py` has a companion **unittest** suite
  `test_word_extras.py`. If you retheme `word_extras.py`, keep the public
  function signatures the tests rely on (or update the tests accordingly) so
  `python3 -m unittest` still passes.
- **chapter12** (Tuples) — the key new concept is tuples + tuple unpacking; make
  sure the retheme showcases that.
- **chapter18/19** (Inheritance / Extras) — keep any class-hierarchy examples
  aligned with the chapter's exercises.

## Verification checklist (run before each commit)

1. `python3 -m py_compile` on **every** touched `.py` file.
2. **Run** each example end-to-end from the chapter folder (headless-safe ones).
   Turtle programs: compile-only unless you can open a display.
3. **Run the doctests** for any example that has them:
   `python3 -m doctest chapterNN/examples/<file>.py` (must pass).
4. **All example links resolve:** every `examples/…` link in the reading,
   instructions, and README points at an existing file.
5. **No stale references** to the old example file names anywhere (search the
   repo; the only allowed leftovers are the historical `CHANGELOG.md` entries and
   this handoff/plan).
6. **Concept boundaries** hold (see above).
7. `CHANGELOG.md` has a dated entry for the batch.

## Commit style

Follow the repo's existing style (short prefix + description). Examples:

- `examples pass (pilot): retheme ch02/10/17 examples as engaging missions`
- `ch05: retheme turtle examples ... (keep PNG output identical)`
- `examples pass (batch C): retheme ch11-13 examples`

End multi-line messages with `Co-Authored-By: Claude <noreply@anthropic.com>`.

## Quick start for the next agent

1. `git log --oneline -5` and read the pilot commit `9f2fe03`.
2. Read `chapter10/examples/backpack.py` and `chapter17/examples/world_builder.py`
   as your two main templates (one interactive, one class-based with doctests).
3. Pick the first batch from the table above, and run the Playbook.
4. Verify, commit, and report a short summary per batch.
