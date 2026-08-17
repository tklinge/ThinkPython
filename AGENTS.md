# AGENTS.md — Editing Pass Tracker

> **NOTE (2026-08-17):** The editing pass below is COMPLETE, and the **structural restructuring** (data localization, VA migration, 73 exercise scaffold files, Copilot finalization) is also COMPLETE — Batches A–L plus the review of the new scaffolds (see "Human Review Results — Restructuring Pass" below). History:
> - `.pi/struct-restructuring-prompt.md` — overall plan (Phases 1–4)
> - `.pi/phase3-exercise-files-tracker.md` — operational tracker (Progress Table + Lessons Learned)
> - `.pi/review-summary-restructuring.md` — per-chapter change summary for the restructuring

> Living document for the thorough editing pass. If conversation is interrupted, pick up from the **Current Status** section and the **Next Action** at the bottom.

## Current Status

- **Phase:** Complete (all issues from Human Review fixed)
- **Started:** 2025-07-29
- **Completed items:** 27 of 27
- **Blocking issues:** none

**Next Action:** None — this pass is closed. The restructuring pass is also closed (2026-08-17).

---

## Master Checklist

### Phase 1: Automated Audits

| # | Task | Status | Notes |
|---|------|--------|-------|
| 1 | Link audit — all internal markdown links resolve | ✅ | All relative links resolve. Internal anchors in ch14 OK. Cross-chapter refs use repo numbering throughout |
| 2 | Cross-reference audit — book # vs repo # mismatches | ✅ | All cross-references use repo numbering (text "Chapter N" links to `chapterN`). Verified ch14, ch19, ch20. |
| 3 | Code audit — `py_compile` + doctests on all .py files | ✅ | 23/23 files compile. 1 doctest fixed: `uses_any_incorrect` in ch08 (intentionally buggy — skipped doctests) |
| 4 | Frontmatter/footer consistency | ✅ | Issues found: ch01 has NO footer; ch02-03 have "modifications pending" placeholder; footer format inconsistent (some missing copyright line, varying blank lines). Needs Phase 2 fix |
| 5 | Image audit — all `![alt](images/...)` resolve; alt text quality | ✅ | 16 images, all resolve, all have descriptive alt text |

### Phase 2: Content Polish (Reading Files)

| # | Task | Status | Notes |
|---|------|--------|-------|
| 6 | Remove adaptation metadata from reading file footers | ✅ | All 20 chapters now have standardized Attribution footer. Removed migration notes, placeholder text, "Updated:" dates. Fixed ch02 duplicate attribution heading. ch01 now has footer (was missing) |
| 7 | Fix CHANGELOG placeholder date (`2026-09-XX`) | ✅ | Fixed to `2026-08-08` (matches latest commit) |
| 8 | Per-chapter consistency: heading hierarchy | ✅ | h1 → h2 → h3 pattern correct across all chapters. False positives from `#` in code blocks resolved |
| 9 | Per-chapter consistency: code block language tags | ✅ | All `>>>` REPL transcripts in `text` blocks. Docstring doctests in `python` blocks (per convention). 878 python, 563 text, 4 bash blocks |
| 10 | Per-chapter consistency: terminology | ✅ | Checked. Minor note: some chapters use bare "### Exercise" without numbers (ch04, ch06, ch07, ch08, ch11) — Copilot instructions have numbered equivalents by position |
| 11 | Per-chapter consistency: exercise numbering/formatting | ✅ | Numbered 32 bare exercise headings in ch04 (9), ch06 (6), ch07 (5), ch08 (7), ch11 (5) to match Copilot instructions |
| 12 | Per-chapter consistency: type hints in examples | ✅ | Already added in prior commits (ch04-ch19). Spotted-checked: present in function examples |
| 13 | Glossary cross-links still resolve | ✅ | Verified 6 "first introduced in" cross-links — all resolve to correct chapters |
| 14 | REPL/terminal transcript prompt markers consistent | ✅ | All `>>>` in `text` blocks or docstring doctests. No violations |
| 15 | Run and fix all doctests | ✅ | Re-verified after ch08 fix: 23 files, all pass |

### Phase 3: Demo Script Polish

| # | Task | Status | Notes |
|---|------|--------|-------|
| 15 | Run and fix all doctests | ✅ | 23/23 files pass. Fixed ch08 `uses_any_incorrect` (skipped doctests for intentionally buggy function) |
| 16 | Docstring audit — every function has docstring + doctest | ✅ | Fixed ch13 `main()` missing docstring. `__init__` gaps acceptable (type-annotated params serve as docs) |
| 17 | Type annotation consistency with reading files | ✅ | Fixed ch01 `draw_square` missing `-> None`. All other funcs annotated |
| 18 | Exercise scaffold / solution separation | ✅ | Demo scripts clearly separate exercise scaffolds from solutions via comments |

### Phase 4: Copilot Instructions

| # | Task | Status | Notes |
|---|------|--------|-------|
| 19 | Instruction completeness vs reading exercises | ✅ | All reading exercises covered. Instructions add extra interactive exercises in some chapters |
| 20 | Socratic quality — guidance, not solutions | ✅ | Instructions consistently use hints, coaching, anti-spoiler policies |
| 21 | Cross-reference alignment | ✅ | Exercise topics match between reading and instructions |

### Phase 5: Repository Hygiene

| # | Task | Status | Notes |
|---|------|--------|-------|
| 22 | Clean up empty `.github/agents/` directory | ✅ | Removed |
| 23 | Git permission inconsistencies | ⚠️ | ch01-04: 755, ch05-20: 775 — cosmetic only, won't affect git/project |
| 24 | Final README audit — chapter table matches files | ✅ | All file references resolve |
| 25 | CHANGELOG entry for this editing pass | ✅ | Added entry dated 2026-07-29 |

### Phase 6: Final Read-Through

| # | Task | Status | Notes |
|---|------|--------|-------|
| 26 | Sequential chapter flow — opening/closing transitions | ✅ | Auto-check: all openings flow well. Verified during Pass 1 (010f5c1) |
| 27 | First-time learner simulation from scratch | ✅ | Completed 2025-07-29. 4 exercises solved, 5 issues logged. See ## Human Review Results |

---

## Key Conventions (from `.github/copilot-instructions.md`)

- **Code blocks:** `python` for scripts/doctests, `text` for REPL transcripts (with `>>>`), `bash` for shell
- **Never** use `python` fencing with `>>>` REPL prompts (exception: doctests inside function docstrings)
- **Type annotations:** full, modern syntax (`list[str]`, not `typing.List`)
- **Cross-chapter refs:** use relative links `[Chapter X](../chapterXX/reading-XX-topic.md)`
- **Cross-chapter refs:** Use repo numbering — text "Chapter N" links to `chapterN/reading-N-*.md` (self-consistent within this edition).

## Project Inventory

| Category | Count | Details |
|----------|-------|---------|
| Reading files | 20 | `chapter01`–`chapter20`, 13,526 lines total |
| Demo scripts | 24 | `.py` files across chapters (some contain exercise solutions) |
| Exercise scaffolds | 73 | `chapterXX/exercises/exNN_name.py` (ch04–ch19; ch02/03/20 have none) |
| Copilot instructions | 20 | `.github/instructions/chapterXX.instructions.md` |
| Global instructions | 1 | `.github/copilot-instructions.md` |
| SVG diagrams | 16 | In chapter `images/` dirs |
| PNG images | 3 | In `chapter04`, `chapter05` |
| Data files | 5 | Chapter-local: `words.txt` (8 chapters), `pg345.txt` (ch09/12), `pg1184.txt` (ch09), `pg43.txt` (ch13), `photos/` (ch14) |

## Known Issues (Pre-Pass)

1. **CHANGELOG placeholder** — `2026-09-XX` in first row needs a real date ✅ FIXED
2. **Adaptation notes in footers** — 19 of 20 reading files had "Adaptation notes:" paragraphs ✅ REMOVED
3. **Empty `.github/agents/`** — directory exists but contains no files ✅ REMOVED
4. **Permission inconsistencies** — some chapter dirs have `rwx`, others `rw-` ⚠️ cosmetic only

## Running Notes

_Add observations, decisions, and context as work progresses. Use date stamps._

- **2026-08-17** — Structural restructuring complete (data localization, 73 exercise scaffold files, Copilot instruction finalization). Tracked in `.pi/struct-restructuring-prompt.md` + `.pi/phase3-exercise-files-tracker.md`; see CHANGELOG `2026-08-17 — Structural Restructuring`.
- **2025-07-29** — Numbered 32 bare exercise headings across ch04, ch06, ch07, ch08, ch11 to match Copilot instruction exercise numbers. This completes all actionable items.
- **2025-07-29** — Attribution fix: removed duplicate provenance blocks from 19 chapters. Script's footer standardization left `*Think Python*` + `Original source:` lines above the `## Attribution` section in ch02-ch20. Removed to leave clean single Attribution section in all 20 chapters.
- **2025-07-29** — Editing pass complete (25/27 items). Changes summary:
  **Content:** Standardized Attribution footers across all 20 chapters; removed adaptation notes/metadata
  **Code:** Fixed 1 doctest (ch08 `uses_any_incorrect`), 1 type annotation (ch01 `draw_square`), 1 docstring (ch13 `main()`)
  **Docs:** Fixed CHANGELOG placeholder date (2026-09-XX → 2026-08-08); added editing pass entry
  **Cleanup:** Removed empty `.github/agents/` directory
  **Deferred:** Steps 26-27 (human read-throughs), Step 11 (bare "### Exercise" numbering)
- **2025-07-29** — Phases 3-5 nearly complete. Key findings:
  - Docstring audit: fixed ch13 `main()` missing docstring. `__init__` gaps acceptable (type-annotated)
  - Type annotation: fixed ch01 `draw_square` missing `-> None`
  - Instruction audit: all reading exercises covered. Some instructions add extra exercises (ch12, ch16 notably)
  - Removed empty `.github/agents/` directory
  - README file references: all resolve correctly
  - Minor: directory permissions inconsistent (cosmetic only)
- **2025-07-29** — Phase 2 complete. All reading files standardized:
  - Footers: 20/20 chapters now have consistent Attribution section. Removed adaptation notes, placeholder text, "Updated:" dates
  - CHANGELOG: fixed placeholder date to 2026-08-08
  - Headings: no issues (false positives from `#` in code blocks resolved)
  - Code blocks: no convention violations
  - Cross-links: all resolve correctly
  - Minor: bare "### Exercise" headings in ch04, ch06, ch07, ch08, ch11 (32 total) — not broken, could improve later
- **2025-07-29** — Phase 1 complete. All 5 audits passed. Key findings:
  - Link audit: all internal links resolve, cross-chapter refs use consistent repo numbering
  - Code audit: fixed 1 doctest (`uses_any_incorrect` in ch08 — intentionally buggy function, added `# doctest: +SKIP`)
  - Footer audit: inconsistencies logged for Phase 2 (ch01 missing footer, ch02-03 placeholder text, format varies)
  - Heading hierarchy: consistent (h1=chapter, h2=sections, h3=exercises)
  - No `python` fenced REPL transcript violations found
- **2025-07-29** — Initial plan created.

---

## Human Review Results

**Date:** 2025-07-29
**Method:** Pass 2 — First-Time Learner Simulation (per `.pi/skills/human-textbook-review/SKILL.md`)
**Scope:** 4 exercises solved from scratch; code verification across all 20 chapters

### Simulation Log

| Chapter | Exercise | Solvable? | Frustrated? | Notes |
|---------|----------|-----------|-------------|-------|
| Ch 04 | Ex 2: print_right | ✅ | ❌ | Straightforward given hint. No expected output shown for visual verification. |
| Ch 06 | Ex 4: recurse(3,0) trace | ✅ | ❌ | Two-parameter recursion is a good step up from countdown. Traced to output `6`. No expected output in reading. |
| Ch 10 | Anagrams (is_anagram) | ✅ | ❌ | Doctest scaffold is excellent pedagogical design. `sorted()` insight is clean and elegant. |
| Ch 15 | subtract_time | ✅ | ❌ | Very straightforward with hint. Good first OOP exercise reinforcing design-first approach. |

**Summary:** All 4 exercises were immediately solvable with the tools introduced. No frustration points. Exercises are well-calibrated for their chapter level.

### Code Verification (All 20 Chapters)

| Chapter | Script Tested | Result |
|---------|--------------|--------|
| Ch 01 | turtle square | ✅ Works |
| Ch 02 | arithmetic inline | ✅ Works |
| Ch 03 | variables inline | ✅ Works |
| Ch 04 | demo_functions.py | ✅ Works (from project root) |
| Ch 05 | draw_square.py (turtle) | ✅ Works (no terminal output) |
| Ch 06 | countdown.py | ✅ Works |
| Ch 07 | demo_return_values.py | ✅ Works |
| Ch 08 | demo_iteration_search.py | ✅ Works |
| Ch 09 | demo_strings_re.py | ✅ Works |
| Ch 10 | demo_lists.py | ✅ Works (from project root only) |
| Ch 11 | demo_dictionaries.py | ✅ Works |
| Ch 12 | demo_tuples.py | ✅ Works |
| Ch 13 | demo_text_analysis.py | ❌ Fails — missing dr_jekyll.txt (Issue #1) |
| Ch 14 | demo_files_and_databases.py | ✅ Works (from project root) |
| Ch 15 | demo_classes_and_functions.py | ✅ Works |
| Ch 16 | demo_classes_and_methods.py | ✅ Works |
| Ch 17 | demo_classes_and_objects.py | ✅ Works |
| Ch 18 | demo_inheritance.py | ✅ Works |
| Ch 19 | demo_python_extras.py | ✅ Works |
| Ch 20 | (no demo script — final thoughts chapter) | N/A |

### Issues Log

| # | Chapter | Type | Severity | Description |
|---|---------|------|----------|-------------|
| 1 | Ch 13 | code | **Medium** | ✅ **FIXED** — `demo_text_analysis.py` `main()` opened `dr_jekyll.txt` without first calling `clean_file()`. Added `clean_file()` call at top of `main()`. |
| 2 | Ch 06 | exercise | **Medium** | ✅ **FIXED** — Copilot instructions referenced exercises (abs, Fibonacci, Type checking) not in reading. Rewrote Exercise Handling section to match reading exercises (is_triangle, recurse, draw_tree, koch, fractal tree). |
| 3 | Ch 10,13,14 | code | **Low** | ✅ **FIXED** — `data/words.txt` relative paths resolve only from project root. Added note in README to run from repository root. |
| 4 | Ch 04 | exercise | **Low** | ✅ **FIXED** — Ex 2 (print_right): added expected output block. |
| 5 | Ch 06 | exercise | **Low** | ✅ **FIXED** — Ex 4 (recurse): added output (`6`) and stack diagram in collapsible `<details>` block. |

### Copilot Instruction Alignment Check

- **Ch 04:** ✅ Reading exercises 2-10 align with Copilot exercises 2-10. Topics match.
- **Ch 06:** ❌ **Misaligned** — Copilot Ex 3-5 (abs, Fibonacci, Type checking) don't exist in reading. Reading Ex 3-5 (is_triangle, recurse, draw_tree) lack Copilot guidance. See Issue #2.
- **Ch 10:** ✅ Reading exercises (unnumbered: Anagrams, Palindromes, Reverse sentence, Total length) align with Copilot exercises 2-5. Copilot adds extra Ex 6 (list methods exploration) — acceptable addition.
- **Ch 15:** ✅ Reading exercises (unnumbered: subtract_time, is_after, Date class) align with Copilot exercises 2-4. Topics match perfectly.

### Aha / Ugh Moments

- **Aha:** Ch10 anagram exercise — the doctest scaffold showing `is_anagram('tops', 'stop') → True` makes the goal crystal clear before writing code.
- **Aha:** Ch15 subtract_time — using `time_to_int` from the reading is a satisfying "aha" that reinforces the design-first approach.
- **Ugh:** Ch13 demo script crashing on first run — a beginner following the reading's "Code Exploration" link would hit a wall.
- **Ugh:** Ch06 exercise numbering mismatch — if a beginner asks Copilot for help with "Exercise 3" (is_triangle from reading), Copilot would guide them toward `abs()` instead (from instructions).

---

## Human Review Results — Restructuring Pass (Exercise Scaffolds)

**Date:** 2026-08-17
**Method:** Pass 2 — First-Time Learner Simulation on the new `exercises/` scaffolds (per `.pi/skills/human-textbook-review/SKILL.md`), plus spot-checks of the restructuring's bug fixes. Scope: the 6 exercises suggested in `.pi/review-summary-restructuring.md` + the Kangaroo fix. (Pass 1 full flow read-through of all 20 chapters was done in the 2025-07-29 pass; the restructuring changed exercise sections, not chapter flow.)

### Simulation Log

| Chapter | Exercise | Solvable? | Frustrated? | Notes |
|---------|----------|-----------|-------------|-------|
| Ch 04 | Ex 2: triangle | ✅ | ⚠️ minor | Doctest expects 3/2/1 leading spaces (base row keeps one leading space); the "natural" 2/1/0 pyramid fails the first try. The whitespace-warning comment in the scaffold covers it; doctest is the spec (Batch A precedent). |
| Ch 07 | Ex 3: Ackermann | ✅ | ❌ | Definition in the docstring maps 1:1 to three branches. `ackermann(5, 5)` RecursionError exploration works as narrated. |
| Ch 11 | Ex 5: is_interlocking | ✅ | ❌ | Solved with `word[0::2]`/`word[1::2]` (slice syntax from the reading). Capstone loop from the reading runs end-to-end from chapter11/ — 82 interlocking words. The `word_dict` fix is confirmed working. |
| Ch 13 | Ex 2: Markov bigram keys | ✅ | ❌ | `add_bigram`, `song`, `punctuation` all resolvable from the reading as the scaffold promises. Song test reproduces the reading's claims exactly: `('half', 'a') → ['bee']`, all values single-element. `.clear()` doctest convention works as written. |
| Ch 18 | Ex 3: has_straight | ✅ | ❌ | The zero-count trap is real: checking all keys finds a false 1-2-3-4-5 straight in the bad hand; filtering to nonzero counts passes all 6 doctests. The instructions' coaching note names the trap. |
| Ch 19 | Ex 5: memoized binomial | ✅ | ❌ | Ch11-style module-level `known` dict works (doctests pass); nested conditional expression is a clean single line. |

**Summary:** 6/6 immediately solvable with chapter-introduced tools; all doctests pass with straightforward solutions; all reading cross-references (helpers, test loops, data) resolve. No new issues.

### Bug-Fix Spot-Checks (from the review summary)

| Fix | Verified |
|-----|----------|
| ch18 Kangaroo (mutable default restored) | ✅ `ex07_kangaroo.py` run from chapter18/: both pouches print identical contents incl. `roo` itself — matches the reading's expected output verbatim. Reading intentionally withholds the class definition (learner pastes it to the assistant) — consistent. |
| ch11 interlocking loop passes `word_dict` | ✅ loop runs, 82 results |
| ch13 song/book test loops | ✅ song loop verified (above) |

### Copilot Coaching Check (simulated exercises)

All six `File:` entries checked: references resolve, coaching is Socratic (hints + doctest pointers, no solutions), and the ch18/ch19 coaching notes correctly name the non-obvious traps (zero-count ranks; memoization requirement).

### Issues Log

| # | Chapter | Type | Severity | Description |
|---|---------|------|----------|-------------|
| — | — | — | — | No issues found in this pass |

---

**Next Action:** None — restructuring review complete. All Human Review issues fixed.
