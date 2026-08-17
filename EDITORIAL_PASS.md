# Editorial Pass — Plan & Tracker

**Goal:** A full expert-editor pass over the entire textbook before publishing.
One chapter at a time; each chapter produces a thorough report of potential
improvements/problems. Front matter (README, CHANGELOG, AGENTS.md, global
Copilot instructions) is reviewed at the end.

**Working files:**
- This file: status tracker (update the table as chapters complete) — **committed**
- `editorial-pass/reports/chapterXX.md` — per-chapter report
- `editorial-pass/reports/front-matter.md` — README/CHANGELOG/AGENTS/global-instructions report

**Ground rules (agreed with author):**
- **Report-only:** findings are reported, never auto-fixed. The author decides
  what to change after each chapter's discussion.
- **REPL transcripts:** spot-check (run the ones that look suspect or are
  load-bearing for the pedagogy), not exhaustively.
- **Improvements are in scope:** beyond defects, flag pedagogical and design
  improvements — exercise additions/replacements, wording tweaks, explanation
  gaps, structural changes. The author wants the book to be *pedagogically
  superb and polished*, not merely error-free.

**Author's open design questions to evaluate during the pass** (give a
recommendation per chapter where relevant, and an overall verdict in the
front-matter report):
1. **Next-chapter navigation links:** a link at the bottom of each reading to
   the next chapter (and possibly back to the previous) for easy navigation.
2. **`demo_*.py` → `examples/` directories:** replacing the flat `demo_*.py`
   files with chapter-specific `examples/` directories containing runnable
   example scripts (with `__main__` blocks) for sufficiently complex examples,
   linked from the reading. Evaluate per chapter: which demos would benefit,
   which are too trivial to warrant it, and the cost/benefit of the rename.

**Status legend:** `⬜` not started · `🔄` in progress · `📝` report written, pending discussion · `✅` resolved/closed

## Decisions Log (author rulings — survives session interruptions)

Record rulings here as chapters are discussed so a resumed session applies them
consistently to later chapters.

1. **Attribution policy (ch01 discussion, 2026-08-17):** Only chapters derived
   from the book carry the original-copyright acknowledgment, and it must
   reference the *actual book chapter* (e.g., ch02's footer should say it is
   adapted from Chapter 1 of the original book). Chapters written for this
   edition (ch01) carry only the adaptation copyright/license + code license.
   **Action: apply the book-chapter reference to footers in chapters 02–20
   during their respective passes** (repo ch N = book ch N−2). Ch01 footer
   already rewritten.
   **Approved footer phrasing (author OK'd 2026-08-17):** replace the bare
   "Original copyright: Copyright 2024 Allen B. Downey" line with:
   > Adapted from Chapter {N−2} of *Think Python: How to Think Like a
   > Computer Scientist*, 3rd edition, by Allen B. Downey
   > ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).
   Keep the remaining footer lines (code license, text license, adaptation
   copyright/license) as-is.
2. **ch01 terminal gap:** fixed by adding "Step 5: Check Python in the
   Terminal" to the reading (terminal, `python3 --version`, REPL tour);
   subsequent steps renumbered (test Python = Step 6, test Copilot = Step 7).
3. **Copilot keybinding:** keep `Ctrl + Alt + I` — author verified it on a
   fresh VS Code install (Linux). Do **not** flag it in later chapters.
4. **ch01 other fixes applied:** Step 2 no longer claims Copilot is in the
   workspace-recommended extensions; "Github" → "GitHub" (×2); "Reopen" →
   "With the test script still open"; headless-display note added to the
   turtle test; Summary Checklist now includes the two verification outcomes;
   trailing comma removed from `.vscode/extensions.json`.
5. **Pending author decision (do not apply until ruled):** next-chapter
   navigation links (open question 1) — no links added yet in any chapter.

## Tracker

| # | Item | Files in scope | Status |
|---|------|----------------|--------|
| 0 | Automated pre-pass sweep (once, before ch. 1) | all `.py`, all `.md` | ✅ |
| 1 | chapter01 — Setup | `reading-01-setup.md`, `test_setup.py` | ✅ |
| 2 | chapter02 — Programming as a Way of Thinking | `reading-02-*.md`, `chaos.py` | 📝 |
| 3 | chapter03 — Variables and Statements | `reading-03-*.md`, `demo_input.py`, `demo_print.py` | 📝 |
| 4 | chapter04 — Functions | `reading-04-*.md`, `demo_functions.py`, 6 exercises | 📝 |
| 5 | chapter05 — Functions and Interfaces | `reading-05-*.md`, 3 demos, 5 exercises, images | 📝 |
| 6 | chapter06 — Conditionals and Recursion | `reading-06-*.md`, 2 demos, 4 exercises | 📝 |
| 7 | chapter07 — Return Values | `reading-07-*.md`, `demo_return_values.py`, 5 exercises | 📝 |
| 8 | chapter08 — Iteration and Search | `reading-08-*.md`, `demo_iteration_search.py`, 6 exercises, `words.txt` | 📝 |
| 9 | chapter09 — Strings and Regular Expressions | `reading-09-*.md`, `demo_strings_re.py`, 4 exercises, 4 txt data files | 📝 |
| 10 | chapter10 — Lists | `reading-10-*.md`, `demo_lists.py`, 4 exercises | 📝 |
| 11 | chapter11 — Dictionaries | `reading-11-*.md`, `demo_dictionaries.py`, 5 exercises | 📝 |

**Checkpoint note (2026-08-17):** ch01–12 reported; ch01 fixes applied
and committed. A decision session is **required before ch13–20** — the
pending-questions list (in each chapter report) now includes global
conventions (transcript fence style, rendering extensions, VA-exercise
policy, helper markers, footer policy already ruled) that affect how
remaining chapters are judged. Queued local fixes: ch11's three 🔴
transcript errors + two wrong annotations, ch12's `type(t1)` transcript,
ch10's phantom Exercise 6 (recommend: add to reading).
| 12 | chapter12 — Tuples | `reading-12-*.md`, `demo_tuples.py`, 6 exercises | 📝 |
| 13 | chapter13 — Text Analysis and Generation | `reading-13-*.md`, `demo_text_analysis.py`, 3 exercises, 2 txt | ⬜ |
| 14 | chapter14 — Files and Databases | `reading-14-*.md`, `demo_files_and_databases.py`, 3 exercises, `photos/` | ⬜ |
| 15 | chapter15 — Classes and Functions | `reading-15-*.md`, `demo_classes_and_functions.py`, 3 exercises | ⬜ |
| 16 | chapter16 — Classes and Methods | `reading-16-*.md`, `demo_classes_and_methods.py`, 1 exercise | ⬜ |
| 17 | chapter17 — Classes and Objects | `reading-17-*.md`, 2 demos, 5 exercises | ⬜ |
| 18 | chapter18 — Inheritance | `reading-18-*.md`, `demo_inheritance.py`, 7 exercises | ⬜ |
| 19 | chapter19 — Python Extras | `reading-19-*.md`, `demo_python_extras.py`, 6 exercises | ⬜ |
| 20 | chapter20 — Final Thoughts | `reading-20-final-thoughts.md` | ⬜ |
| 21 | Front matter | `README.md`, `CHANGELOG.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `.gitignore`, `.vscode/` | ⬜ |

## Step 0 — Automated Pre-Pass Sweep

Run once up front so per-chapter passes can focus on judgment calls rather
than mechanical failures. Results recorded in `editorial-pass/reports/pre-pass.md`:

1. `python3 -m py_compile` on every `.py` in the repo
2. Run every scaffold's doctests as-shipped (expect failures at `YOUR CODE HERE`
   is fine — but the *failure mode* should be the stub, not a syntax/import error)
3. Link check: every relative markdown link and `File:` reference resolves
4. Convention greps:
   - `python`-fenced blocks containing `>>>` (should be `text` fences)
   - references to `data/`, `*.ipynb`, `thinkpython/` package, Jupyter magics
   - bare-filename data references resolve to a file in the same chapter dir
   - image/SVG references resolve to existing files
5. Attribution footer present and standard in every chapter reading
6. Exercise-count cross-check: numbered exercises in reading == entries in
   `.github/instructions/chapterXX.instructions.md` == scaffold files

## Per-Chapter Checklist (the fine-toothed comb)

Each chapter pass works through these lenses, in order:

**A. Technical accuracy**
- Every code example, demo, and scaffold is correct and would run as shown
- REPL transcripts (`>>>` blocks): spot-check output by running the suspicious
  or load-bearing ones
- Type annotations are complete and modern (`list[str]`, `-> None`)
- Concepts are explained correctly; no drift from the book's intent
- Doctests are achievable: a correct reference solution passes (verify via
  throwaway script in `/tmp`, never in the repo)

**B. Consistency & conventions** (per AGENTS.md)
- Code fence types correct (`python` / `text` / `bash`)
- Cross-chapter references use repo numbering with working links
- Scaffold shape: docstring = exercise text, helper-marker comment, doctests,
  `doctest.testmod(verbose=True)` runner (or visual `__main__` for turtle)
- Doctests mutate shared state (`.clear()`), never rebind
- No solution code leaked into scaffold files
- Terminology and voice consistent within and across chapters

**C. Pedagogical quality** (expert-editor lens)
- Exercise numbering is sequential and matches the instructions file 1:1
- Exercises build in difficulty; hints/scaffolds are appropriately sized
- Instructions file is Socratic and its `File:` refs point to real files
- Reading flow: no orphaned examples, no gaps between sections
- Data files are chapter-local and actually used by the code shown
- **Improvement opportunities:** missing/weak exercises worth adding or
  replacing, wording that could be sharper, explanations that are missing or
  muddled, pacing issues, examples that would land better in a different form
  (e.g., a runnable script vs. a transcript)
- **Author's open questions:** does this chapter benefit from next-chapter
  navigation links? Would any of its demos be better as an `examples/` script?

**D. Prose & presentation**
- Typos, grammar, punctuation
- Headings hierarchy and formatting consistent
- Attribution footer follows the **Decisions Log policy** (book-derived
  chapters reference the actual book chapter; original-copyright line only
  where derived)
- Images/SVGs: referenced, present, correctly captioned/described

**E. Verification** (before closing the chapter)
- `py_compile` on every touched file
- Doctest achievability spot-checked
- All links/refs in the chapter resolve

## Per-Chapter Report Format

`editorial-pass/reports/chapterXX.md` contains one section per lens:

1. **Summary** — overall condition, effort estimate to fix
2. **A. Technical accuracy** — findings table
3. **B. Consistency & conventions** — findings table
4. **C. Pedagogical quality & improvements** — findings table (defects *and*
   improvement suggestions: exercises, wording, explanations, structure)
5. **D. Prose & presentation** — findings table
6. **Verified clean** — what was checked and found fine (so we don't re-litigate)
7. **Open questions** — anything needing the author's judgment (incl. the
   author's open design questions, where relevant to this chapter)

Each findings row: severity (🔴 blocker / 🟡 should-fix / 🔵 nice-to-have /
💡 improvement idea), location (file + line/section), issue, suggested fix.

**Report-only:** nothing is fixed during the pass — we discuss each chapter's
report before deciding what to change.

## Front-Matter Pass (Item 21)

- **README.md:** chapter table accuracy (files, exercise counts), links,
  first-impression quality for a prospective learner, setup claims match ch. 1
- **CHANGELOG.md:** dates, factual accuracy of each entry against the repo,
  placeholder/stale entries, "What This Adaptation Changes" still true
- **AGENTS.md:** conventions still match reality after all edits
- **`.github/copilot-instructions.md`:** consistent with per-chapter files
- `.gitignore`, `.vscode/`: nothing stale or missing for publishing

## Process

1. Run Step 0; file `pre-pass.md`
2. For each chapter 1→20: pass → write report → **stop and discuss** →
   author decides on fixes → mark `✅` when closed
3. Front-matter pass → report → discuss → close out (includes overall verdicts
   on the author's two open design questions)
4. Final (after fixes are applied in a later pass): re-run Step 0 sweep to
   confirm zero regressions; update CHANGELOG with a dated entry
