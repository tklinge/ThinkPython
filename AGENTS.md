# AGENTS.md

Conventions for editing this repository. The record of *what this edition changes in
Downey's book* is [CHANGELOG.md](CHANGELOG.md); the record of the work itself — passes,
sweeps, decisions — is the git log.

## Your Role on This Branch

**This is the `dev` branch — the authoring branch. You are the authoring and maintenance assistant for the repository maintainer, the author of record for this edition.** The maintainer directs; you implement. The readings, examples, exercise scaffolds, and per-chapter coaching files are all ordinary work here.

- **Implementation-first:** accurate, minimal, verifiable changes. Call out assumptions, risks, and what still needs validation.
- **The per-chapter `.github/instructions/` files are content you maintain.** Their coaching flows and `## Reference Solutions` sections read like a teaching script because that is the content the edition ships; on this branch they are files to edit and keep in sync with the scaffolds and readings — not your mode of behavior.
- **Scaffolds stay unstuffed.** Never write exercise solutions into `chapterXX/exercises/` files: the doctests there are the executable spec, and the stubs are the learner's.
- **The student-facing contract belongs to `main`.** There the agent is a teaching assistant — guide first, hints before solutions, reference solutions never shown or pasted — and `main` carries no `AGENTS.md`. Here, your audience is the maintainer.

## Branch Model

This repository lives on two branches that share all content and differ in exactly one file.

- **`main` is the student branch** — what a learner clones. It carries **no `AGENTS.md`**; the agent's teaching-assistant contract lives entirely in `.github/copilot-instructions.md` and the per-chapter coaching files. Keep it purely a learning resource.
- **`dev` is the authoring branch** — where you work. It adds this file, the maintainer's role and conventions.

**Content never diverges.** The readings, examples, exercise scaffolds, per-chapter coaching files, `README.md`, `CHANGELOG.md`, and `.github/copilot-instructions.md` must be byte-identical on both branches. The only file allowed to differ is `AGENTS.md` (present here on `dev`, absent on `main`).

- Make every content change on **both** branches so neither falls behind; if you edit content on one, mirror it to the other before you finish.
- **Never merge the branches wholesale** — a `dev` → `main` merge would drag `AGENTS.md` onto `main` and conflict on the copilot file. Sync content file-by-file (`git checkout <branch> -- <path>` or cherry-pick), not with `git merge`.
- `.github/copilot-instructions.md` is the student teaching-assistant contract: teaching-assistant mode only, identical on both branches. Never put maintainer/authoring instructions in it — the maintainer's mode lives only in this file, on `dev`.
- When a verified change is ready, **push both `main` and `dev`** so the student-facing contract on `main` is live and the authoring branch matches.

## What This Repository Is

*Think Python — Self-Directed Learning Edition*: Allen B. Downey's *Think Python, 3rd edition* (CC BY-NC-SA 4.0; code MIT) adapted for self-directed learning with GitHub Copilot. No Jupyter, no build step — markdown readings plus `.py` scripts, designed to be opened in VS Code.

## Structure

- `chapterXX/reading-XX-topic.md` — chapter readings (canonical content)
- `chapterXX/examples/` — 1–3 practical, production-style example programs (a chapter's `unittest` test suite may be an additional file, e.g. `chapter19/examples/test_word_extras.py`); **never contain exercise solutions**
- `chapterXX/exercises/exNN_name.py` — exercise scaffold files: doctests + `# YOUR CODE HERE` stubs
- `chapterXX/*.txt`, `chapterXX/images/`, `chapterXX/photos/` — data files and figures, **localized in the chapter that uses them**, present only where a chapter needs them (e.g. `chapter05/images/`, `chapter14/photos/`); bare filenames in code, e.g. `words.txt`
- `.github/copilot-instructions.md` — global agent instructions
- `.github/instructions/chapterXX.instructions.md` — per-chapter editing and maintenance notes (exercise lists map 1:1 to the reading's numbered exercises with `File:` refs)

## Key Conventions

- **Numbering offset:** repo chapter N = book chapter N−1 (e.g., `chapter02` = book Ch. 1). Cross-chapter references use repo numbering: `[Chapter X](../chapterXX/reading-XX-topic.md)`
- **Code fences:** `python` for scripts and doctests, `text` for REPL transcripts (`>>>`), `bash` for shell. Never `python` fencing with `>>>` prompts (exception: doctests inside function docstrings)
- **Type annotations:** full, modern syntax (`list[str]`, `-> None`)
- **Examples:** each chapter's `examples/` holds 1–3 practical, production-style programs bounded to that chapter's concepts (the chapter and earlier ones only; a chapter's `unittest` test suite may be an additional file): docstrings, type annotations, small functions, `if __name__ == "__main__":` guards. Examples never contain exercise solutions
- **Reference Solutions:** exercise solutions live in the `## Reference Solutions` section of each chapter's `.github/instructions/chapterXX.instructions.md`; they are kept in sync with the scaffolds and never copied into scaffold files
- **Scaffold shape:** module docstring = exercise text; optional working helpers marked `# ---- Working helpers from the chapter's reading (not part of the exercise) ----`; doctests are the spec; `doctest.testmod(verbose=True)` runner (turtle/program exercises use a visual `__main__` block instead)
- **Doctest state reset:** mutate shared state (`.clear()`), never rebind — doctests run in a copy of the module globals
- **End-of-chapter nav block:** every reading carries one `---`-separated line immediately before `## Attribution`, which stays the file's **last** section, linking the previous chapter, this chapter's `exercises/` and `examples/` folders (omit a link when the folder doesn't exist), `../README.md#chapter-guide`, and the next chapter. Links are relative to the reading's own folder; prev/next labels are taken from the target chapter's own H1, never invented
- **Top-of-chapter table of contents:** every reading carries an `**In this chapter:**` contents block immediately under its H1, listing that file's own `## ` headings — harvested from the file, never hand-written or hand-patched. TOC and headings must agree in both directions and in order: an edit that changes an H2's text or level changes its TOC entry and slug in the same edit. When harvesting, track code fences (a `#` inside a fence is not a heading); slug from a heading's link *text* when the heading contains a link (chapter10's `A list is a [sequence](…)` → `#a-list-is-a-sequence`); disambiguate duplicate slugs with GitHub's `-1` suffix
- **Attribution:** every chapter reading ends with a standard `## Attribution` section — preserve it. Book-derived chapters (ch02–20) carry the adaptation notice "Adapted from Chapter N−1 of *Think Python …*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)" in that trailing Attribution section (the readings open with only the top-of-chapter contents block before their content — never add opening attribution lines); ch01 (written for this edition) carries only the adaptation copyright/license + code license
- **`CHANGELOG.md` describes the edition, not the project.** It is the delta from Downey's
  original, organized by topic. A substantive edit to the material (readings, examples,
  exercises, instruction files) updates the relevant section of that description — it does not add a
  dated entry. Dated entries appear only when a release is cut. Process records — review passes,
  verification tallies, internal task IDs, repo housekeeping — belong in commit messages
- **Commits:** imperative subject under ~72 characters, body explaining *why*, and a
  `Co-Authored-By:` trailer naming the assistant that did the work (no anonymous AI in the log)

## Verification Checklist (before committing content changes)

1. `python3 -m py_compile` on every touched `.py` file
2. For scaffold doctests: verify achievability — a correct reference solution must pass them (run via a throwaway script in `/tmp`, never in the repo)
3. Internal links resolve; `File:` refs in instructions point to existing scaffold files
4. No references to `data/` (files are chapter-local) or to Jupyter artifacts (`*.ipynb`, `thinkpython/` package)
5. `unittest` suites run **from the folder that holds them** — e.g. `cd chapter19/examples && python3 -m unittest test_word_extras` (18 tests). A bare `python3 -m unittest` from `chapter19/` discovers **0** tests and exits 0, which looks like a pass
6. Scaffold doctests are verified against the chapter's `## Reference Solutions`, never against the stub: import the scaffold, exec the reference code into its namespace, then run the scaffold's doctests. Reference blocks come in three shapes — full `def`, a bare `return ...` body, and indented method bodies (dedent, then bind onto the class named in the heading, e.g. `### Exercise 1: Line.__eq__` binds to `Line`, not to `Point`)
7. After editing a reading, its two navigation blocks still hold: the `**In this chapter:**` contents agree with the file's `## ` headings in both directions and in order, the nav line still sits immediately before `## Attribution`, and `## Attribution` is still the file's last section
