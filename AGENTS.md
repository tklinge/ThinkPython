# AGENTS.md

Conventions for editing this repository. History of completed editing/review passes lives in the git log and [CHANGELOG.md](CHANGELOG.md).

## What This Repository Is

*Think Python — Self-Directed Learning Edition*: Allen B. Downey's *Think Python, 3rd edition* (CC BY-NC-SA 4.0; code MIT) adapted for self-directed learning with GitHub Copilot. No Jupyter, no build step — markdown readings plus `.py` scripts, designed to be opened in VS Code.

## Structure

- `chapterXX/reading-XX-topic.md` — chapter readings (canonical content)
- `chapterXX/demo_*.py` — supporting scripts; **some contain exercise solutions**
- `chapterXX/exercises/exNN_name.py` — exercise scaffold files: doctests + `# YOUR CODE HERE` stubs; the learner's working files
- `chapterXX/*.txt`, `chapterXX/photos/` — data files, **localized in the chapter that uses them** (bare filenames in code, e.g. `words.txt`)
- `.github/copilot-instructions.md` — global agent instructions
- `.github/instructions/chapterXX.instructions.md` — per-chapter coaching flows (Socratic; exercise lists map 1:1 to the reading's numbered exercises with `File:` refs)

## Key Conventions

- **Numbering offset:** repo chapter N = book chapter N−1 (e.g., `chapter02` = book Ch. 1). Cross-chapter references use repo numbering: `[Chapter X](../chapterXX/reading-XX-topic.md)`
- **Code fences:** `python` for scripts and doctests, `text` for REPL transcripts (`>>>`), `bash` for shell. Never `python` fencing with `>>>` prompts (exception: doctests inside function docstrings)
- **Type annotations:** full, modern syntax (`list[str]`, `-> None`)
- **Scaffolds vs demos:** never copy solution code from a demo into a scaffold file; when coaching, work in the scaffold and give hints, not solutions
- **Demo solution markers:** demos that contain complete exercise solutions mark them with a `# NOTE: …` comment (coach with hints, don't paste)
- **Scaffold shape:** module docstring = exercise text; optional working helpers marked `# ---- Working helpers from the chapter's reading (not part of the exercise) ----`; doctests are the spec; `doctest.testmod(verbose=True)` runner (turtle/program exercises use a visual `__main__` block instead)
- **Doctest state reset:** mutate shared state (`.clear()`), never rebind — doctests run in a copy of the module globals
- **Attribution:** every chapter reading ends with the standard Attribution section; preserve it. Book-derived chapters (ch02–20) open with "Adapted from Chapter N−1 of *Think Python …*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)"; ch01 (written for this edition) carries only the adaptation copyright/license + code license
- **Substantive edits** get a dated entry in CHANGELOG.md

## Verification Checklist (before committing content changes)

1. `python3 -m py_compile` on every touched `.py` file
2. For scaffold doctests: verify achievability — a correct reference solution must pass them (run via a throwaway script in `/tmp`, never in the repo)
3. Internal links resolve; `File:` refs in instructions point to existing scaffold files
4. No references to `data/` (files are chapter-local) or to Jupyter artifacts (`*.ipynb`, `thinkpython/` package)
