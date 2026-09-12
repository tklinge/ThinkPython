# Plan: Examples & Exercises Quality Pass (all chapters)

## Context

The user wants a pass over the self-paced ThinkPython textbook focused on the **examples** and **exercises**:

- Examples should demonstrate **best practices** (style, docstrings, typing) and showcase **everything the student has learned up to that point** in an **engaging and exciting** way — the "oh, this is how I could apply something in this chapter!" moment.
- Exercises are in scope for the same pass (exact depth TBD).

### Current state (from exploration)

- **20 chapters**, each with `examples/` (1–4 programs, ~3,900 LOC total), `exercises/` (scaffold `.py` files), `reading-XX-*.md`, and `.github/instructions/chapterXX.instructions.md`.
- Examples already follow house conventions (recent editorial pass M7, 2026-08-24): module docstring citing the chapter, full type annotations, doctests as self-check, `if __name__ == "__main__":` guards, **concept boundaries** (only constructs taught through the chapter; f-strings only from ch14 onward, sets only from ch19 onward).
- But they are mostly **dry "re-homed" worked examples**: reports, counters, desks, kits, shelves (`word_frequency_report.py`, `top_letter_report.py`, `unit_conversion_desk.py`, `shopping_list.py`…). They teach the syntax but rarely produce the "this is cool!" reaction.
- Examples are **referenced in three places** per chapter: the reading (descriptive bullets + links, sometimes quoting exact output), the instructions file (solution-awareness notes + coaching flow steps naming the example), and occasionally images (ch05 `flower.png`/`pie-chart.png` are turtle outputs of the example programs).
- Exercise scaffolds: module docstring = exercise text, doctests = executable spec, `doctest.testmod(verbose=True)` runner; reference solutions live agent-only in the instructions file; scaffolds map 1:1 to the instructions' numbered exercise lists.

## Decisions (user feedback, 2026-02-14)

1. **Scope:** Pilot a few chapters first (not the whole textbook). Pilot: **chapter02, chapter10, chapter17** (early/mid/late). Review after pilot before scaling.
2. **Intervention:** Chapter content stays ~the same (example references + surrounding prose may change). Examples are fair game to retheme freely, but must showcase the chapter's new concepts (multiple examples welcome). **`chapter02/examples/chaos.py` is removed** (from another textbook); ch02's example must be **very simple** and showcase **one of each "ingredient"** the chapter mentions.
3. **Narrative:** No strong opinion; standalone engaging themes per chapter (safer than one long arc).
4. **Exercises:** Smaller, self-contained, focused on the chapter's learning objectives; double-check and fix where appropriate.
5. **Constraints:** Keep folder structure; example **renames allowed** but update every link (readings, instructions, CHANGELOG) so nothing breaks.

## Approach (pilot)

Per pilot chapter:
1. Read the reading + current examples + instructions; inventory the chapter's concepts and which example outputs/refs are cited.
2. Design rethemized example(s): engaging theme, best practices (docstrings, typing, doctests, `__main__` guards), bounded to constructs taught through the chapter; exercises made smaller/self-contained if needed.
3. Apply: rewrite example files (rename OK), update reading references/prose, update instructions (solution-awareness + coaching flow), keep doctests/reference solutions in sync.
4. Verify: `py_compile` every touched `.py`; run each example; run doctests; check all internal links resolve.
5. CHANGELOG entry per chapter.

After the pilot: report results to the user for go/no-go before scaling to remaining chapters.

## Steps

- [x] 1. Scope resolved: pilot chapter02, chapter10, chapter17 first.
- [x] 2. Intervention resolved: retheme examples freely; keep chapter content ~same.
- [x] 3. Narrative resolved: standalone themes per chapter.
- [x] 4. Exercises resolved: smaller/self-contained; fix where appropriate.
- [x] 5. Constraints resolved: folder structure fixed; renames OK with link updates.
- [x] 6. Pilot chapter02: remove chaos.py; write a very simple example showcasing one of each ingredient; update reading + instructions; verify.
- [x] 7. Pilot chapter10: retheme example(s) to showcase list concepts; update reading + instructions; verify.
- [x] 8. Pilot chapter17: retheme example(s) to showcase class concepts; update reading + instructions; verify.
- [x] 9. Final verification pass (links, compile, run, doctests) + CHANGELOG; report to user for go/no-go on scaling.

## Files to modify (per pilot chapter)

- `chapterNN/examples/*.py` — the example programs (rewrite/rename OK)
- `chapterNN/reading-NN-*.md` — example bullets / quoted output
- `.github/instructions/chapterNN.instructions.md` — solution-awareness + coaching flow (only if example names or themes they reference change)
- `CHANGELOG.md` — dated entry per batch
- Possibly `chapterNN/images/` (ch05 turtle PNGs) if those examples are rethemed

## Verification (per chapter, per AGENTS.md checklist)

1. `python3 -m py_compile` on every touched `.py`.
2. Run each example end-to-end from the chapter folder; output looks right and is engaging.
3. Doctests in examples pass (`python3 -m doctest` or the module runner).
4. Reading bullets/descriptions match the rewritten examples (names, behavior, quoted output).
5. Concept-boundary check: no construct from a later chapter used.
6. Instructions file still consistent (example names, "no solutions" notes).
7. CHANGELOG updated.
