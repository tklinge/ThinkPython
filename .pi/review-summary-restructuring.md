# Review Summary — Structural Restructuring Pass

> **Status (2026-08-17):** Review complete — Pass 2 simulation on the 6 suggested exercises (6/6 solvable, no issues) + bug-fix spot-checks (Kangaroo, interlocking loop, song loop) + coaching check. Results: AGENTS.md, "Human Review Results — Restructuring Pass". A full Pass 1 flow read-through remains optional (chapter flow was reviewed in the 2025-07-29 pass; the restructuring changed exercise sections, not flow).
>
> **Purpose:** Bulk human review of the restructuring (data localization, exercise scaffold files, Copilot instruction finalization). This is a review aid, not canon.
> **Scope of change:** 16 chapter directories (ch04–ch19), 20 Copilot instruction files (9 rebuilt), README, global instructions, CHANGELOG, AGENTS.md.
> **Commits:** see `git log --oneline` — one content commit per batch (A–K) plus tracker updates; the final Batch L commit covers docs.
> **Review method:** follow `.pi/skills/human-textbook-review/SKILL.md` (Pass 1 flow + Pass 2 learner simulation). Focus Pass 2 on the **new exercise files** — that is the surface the learner now works in.

---

## What Changed, at a Glance

1. **Data localization (Phase 1):** `data/` removed. `words.txt` (8 chapters), `pg345.txt` (ch09/12), `pg1184.txt` (ch09), `pg43.txt` (ch13), `photos/` (ch14) live in the chapters that use them. Code references bare filenames; scripts run from their own chapter folder.
2. **Exercise scaffolds (Phase 2 VA migration + Phase 3):** 73 new files `chapterXX/exercises/exNN_name.py`. Each is a self-contained working file: module docstring (the exercise text), optional working helpers (marked), the stub function(s) with doctests, and a `doctest.testmod` runner. Readings now point to the file instead of inlining the outline.
3. **Instruction finalization (Phase 3):** every `chapterXX.instructions.md` exercise section now maps 1:1 to the reading's numbered exercises, with `File:` references and Socratic coaching. Nine chapters had instruction exercise lists that did not match the reading at all (topics or original-book exercises) — those were rebuilt wholesale.
4. **Content bug fixes found during the pass** (see below) — these are the highest-value items to spot-check.

## Per-Chapter Change Summary

| Ch | Scaffolds | Reading changes | Instructions | Notes for reviewer |
|----|-----------|-----------------|--------------|--------------------|
| 02, 03 | — | — | — | All exercises are REPL — nothing extracted |
| 04 | 6 | Pointers for Ex 1–4, 6, 9 | Aligned (pre-existing) | ex01 print-right column count, ex06 coin math were re-derived (old examples were wrong) |
| 05 | 5 | Pointers for Ex 1–5 | Rebuilt (was misaligned) | Turtle visual-test convention established here |
| 06 | 4 | **Headings renamed** (Ex 3/4/5/6 were mislabeled vs content); pointers | Aligned (Human Review fix) | ex01/ex06 have no doctests (non-deterministic / VA paste-target) |
| 07 | 5 | Pointers | **Rebuilt wholesale** (list was 100% fictional) | Demo contains NO exercise solutions — anti-spoiler text corrected |
| 08 | 6 | Pointers (Ex 6 stays inline — fallback hint for Ex 5) | Rebuilt (4 fictional exercises removed) | words.txt is chapter-local — run from chapter08/ |
| 09 | 4 | **Numbered 1–5** (VA = Ex 1); pointers | **Rebuilt wholesale** (8 fictional exercises) | Monte Cristo doctest = 223 (case-sensitive); 226 variant documented |
| 10 | 4 | **Numbered 1–5** (VA = Ex 1); pointers | Aligned (word count + one line fixed) | 902,728 total-length capstone verified against chapter words.txt |
| 11 | 5 | Pointers; **interlocking loop fixed** (was calling `is_interlocking(word)` with 1 arg) | Rebuilt (fictional set) | |
| 12 | 6 | **Numbered 1–7** (Ex 1 inline); two bash blocks importing demo solutions removed | Rebuilt (list was chapter topics) | ex03 tie order (stable sort) documented in docstring |
| 13 | 3 | **Numbered 1–3**; VA section → standard pointer; **test loops fixed** (called `process_word_trigram` where they should build `successor_map`) | **Rebuilt wholesale** | `.clear()` doctest convention for module-level state |
| 14 | 3 | 14-N → N renumber; pointers | Audited (duplicate VA heading, stale outcomes) | Shelve read-modify-write trap documented in scaffolds + instructions |
| 15 | 3 | **Numbered 1–3**; pointers | Rebuilt (fictional VA entry, stale solution line) | ex01/ex02 carry working `Time` helpers (marked) |
| 16 | 1 | **Numbered** (Date class = Ex 1); pointers | Rebuilt (list was chapter topics) | Class-exercise pattern: doctests in the scaffold's module docstring |
| 17 | 5 | **Numbered 1–5**; pointers | **Rebuilt wholesale** (fictional set incl. anti-spoiler) | ex05 turtle visual test; ex04 includes working `Line.midpoint` |
| 18 | 7 | **Numbered 1–7**; pointers; **Kangaroo reading bug fixed** | Rebuilt (off-by-one + stale lines) | **Kangaroo: check this one** — reading + scaffold restored to `contents: list = []` so the mutable-default bug actually reproduces; has_straight doctests catch the zero-count trap |
| 19 | 6 | **Numbered 1–6**; pointers | **Rebuilt wholesale** (list was chapter topics) | ex03 helpers are ch19 variants (`add_card`, not ch18's `put_card`) |
| 20 | — | — | — | Final thoughts chapter |

## Content Bug Fixes (spot-check these)

| # | Where | Fix |
|---|-------|-----|
| 1 | ch13 `demo_text_analysis.py` | `main()` now calls `clean_file()` first (crashed on first run) |
| 2 | ch11 reading, interlocking words | Loop now passes `word_dict` to `is_interlocking` (was 1-arg, unsatisfiable) |
| 3 | ch18 reading + ex07 scaffold, Kangaroo | Restored mutable default `contents: list = []` (the type-annotated `list | None = None` version crashed with AttributeError and hid the bug the section teaches) |
| 4 | ch06 reading | Four exercise headings renamed to match their content (Ex 3/4 swapped, Ex 5 said "Bisection method" but was Koch, Ex 6 said "Fractal tree" but was Sierpinski) |
| 5 | ch13 reading, Markov test loops | Loops now inline the 3-word window (the originals called a function that counts trigrams instead of building `successor_map` — the map would never have filled) |
| 6 | ch04 ex01/ex06 doctests | Expected outputs re-derived (column 40 not 32; 67¢ = 2q+1d+1n+2p not 72¢) |
| 7 | ch12 reading | Two bash "test your function" blocks imported from the demo (the solution file) — removed |

## Conventions Established (consistency checks)

- **Scaffold shape:** module docstring = exercise text; `# YOUR CODE HERE` stub; doctests = the spec; `if __name__ == '__main__': doctest.testmod(verbose=True)` runner (turtle/program scaffolds use a visual/`__main__` block instead — ch05, ch06 ex01/ex05/ex06, ch17 ex05).
- **Working helpers in scaffolds** are marked `# ---- Working helpers from the chapter's reading (not part of the exercise) ----` (ch08 ex05/ex07, ch13, ch15 ex01/ex02, ch17, ch18, ch19 ex03/ex06).
- **VA exercises** have no file — the reading carries a pointer to the Copilot instructions' VA section.
- **Doctest state reset:** `.clear()` (mutation), never rebinding — ch13 ex01/ex02.
- **Turtle scaffolds:** visual test block = reading's test code + `turtle.speed(0)` + `turtle.screen.exitonclick()`.

## Verification Already Done (do not re-run)

- `py_compile` on all 97 `.py` files — pass
- Doctest achievability audit on **every** scaffold with doctests: a reference solution (in `/tmp`, never in the repo) was swapped in and all doctests pass — 73/73 files auditable
- Turtle scaffolds traced headlessly (position/heading assertions)
- All data-dependent numbers re-derived against the real chapter-local data files (Monte Cristo 223, total length 902,728, trigram counts, anagram sets, duplicate photo pair, etc.)
- No `data/` references remain in readings, instructions, or README
- All internal links resolve (per-batch)

## Suggested Review Focus

1. **Pass 2 first:** solve 4–6 exercises from the new scaffolds end-to-end (open the file, read the docstring, implement, run doctests). Suggested spread: ch04 ex02, ch07 ex03 (Ackermann), ch11 ex05 (interlocking), ch13 ex02 (Markov), ch18 ex03 (has_straight), ch19 ex05 (memoized binomial).
2. **Bug fixes above** — especially Kangaroo (ch18): read the section and run `ex07_kangaroo.py`; confirm the narrated shared-pouch behavior reproduces.
3. **Pointer lines in readings** — do they describe the scaffold accurately (doctest contents, included helpers)?
4. **Instruction coaching quality** — for the 9 rebuilt files, confirm the coaching is Socratic (hints, not solutions) and the `File:` refs resolve.
5. **README chapter table** — new Exercises column counts match the directories.
