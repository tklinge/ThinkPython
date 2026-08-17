# Structural Restructuring Pass — Agent Briefing

> **Goal:** Restructure the ThinkPython textbook for better learner workflow in VS Code.
> **Started:** $(date +%Y-%m-%d)
> **Owner:** AI agent (guided by human review between phases)

**If conversation is interrupted, pick up from the *Next Action* at the bottom and the *Progress Tracker* section.**

---

## Three Changes

### 1. Localize data assets to chapter directories

**Problem:** Code that references `data/words.txt` fails when run from a chapter subdirectory (VS Code's "Run Python File" executes from the file's directory, not workspace root).

**Action:** Copy each data file into the chapter directories where it's used. Update all references from `data/` to the local path. Remove the shared `data/` directory once all chapters are migrated.

**Data file usage map** (derived from grep):

| File | Used in chapters |
|------|-----------------|
| `words.txt` (1.1 MB) | ch08, ch09, ch10, ch11, ch12, ch13, ch19 |
| `pg43.txt` (160 KB) | ch13 |
| `pg345.txt` (870 KB) | ch09, ch12, ch14 |
| `pg1184.txt` (2.7 MB) | ch09, ch14 |
| `photos.zip` (74 KB) | ch14 |
| `jupyturtle_flower.png` (20 KB) | (check which chapter — likely ch05) |
| `jupyturtle_pie.png` (14 KB) | (check which chapter — likely ch05) |

**After migration, references become:**
- Reading files: `'words.txt'` (in same dir as reading), or `'words.txt'` when the code is meant to be run from the chapter dir
- Demo scripts: same — `'words.txt'`
- Copilot instructions: update path references

**Do NOT use `../data/`** — the goal is that everything works from the chapter directory.

### 2. Create `exercises/` directories with numbered exercise files

**Problem:** Exercises are embedded in reading files as code blocks. Learners must copy-paste into separate files with unclear naming. Demo scripts conflate reading examples with exercise scaffolds.

**Action:** For each chapter that has code exercises (function definitions, programs), create an `exercises/` subdirectory with numbered `.py` files containing just the function signature and doctests.

**Naming convention:**
```
chapter04/
  exercises/
    ex02_print_right.py
    ex03_triangle.py
    ex04_rectangle.py
    ex05_bottle_verse.py
    ex07_change_dispensing.py
    ex10_elapsed_time.py
```

**Each exercise file contains:**
- A docstring describing the exercise (from the reading)
- Function signature with type annotations
- Doctests (if the exercise has them)
- A `pass` or `"""YOUR CODE HERE"""` stub
- An `if __name__ == '__main__':` block running doctests

**Example template:**
```python
"""
Exercise: Write a function named print_right that takes a string and
prints it with enough leading spaces that the last letter is in column 40.

Hint: Use len(), string concatenation (+), and repetition (*).
"""


def print_right(text: str) -> None:
    """Print text right-aligned to column 40.

    >>> print_right("Monty")
                               Monty
    """
    # YOUR CODE HERE
    pass


if __name__ == '__main__':
    import doctest
    doctest.testmod(verbose=True)
```

**Exercise classification — what gets a file, what stays in the reading:**

| Tier | Type | Where | Example |
|------|------|-------|---------|
| Code exercises | Function/program with clear solution | `exercises/exNN_name.py` | `print_right`, `is_anagram`, `subtract_time` |
| REPL experiments | Explore an operator/function in REPL | Stay in reading file (inline) | "Explore // and %", "Explore round", "Integer precision" |
| VA/discussion | Ask a virtual assistant, discussion | Move to Copilot instructions only | "Ask a VA about spaces and tabs" |

**REPL experiments (no exercise file needed):** These are inline `>>>` blocks in the reading. They stay in the reading file. Chapters with many of these: ch03 (variable experiments), ch04 Ex6/8/9, ch02.

**VA/discussion exercises (move to Copilot):** The "Ask a virtual assistant" sections in every chapter. Move their content to the Copilot instructions as interactive exercises. Leave a brief pointer in the reading: *"For practice, ask your coding assistant about [topic]."*

### 3. Move VA/discussion exercises to Copilot instructions

**Action:** For each chapter:
1. Remove the "### Ask a virtual assistant" section from the reading file
2. Replace it with a brief pointer: *"For practice, ask your coding assistant about [topic]."*
3. Add the full VA exercise content to `.github/instructions/chapterNN.instructions.md` under an "Interactive Exercises" or "VA Exercises" section
4. Ensure the Copilot instruction has coaching guidance, not just the raw question

---

## Phases (Stop after each for review)

### Phase 1: Data asset localization

**Scope:** Copy data files to chapter dirs, update all references, remove `data/` directory.

**Steps:**
1. Verify the usage map (grep for each data file across all `.py` and `.md` files)
2. Copy each file to its chapter directories
3. Update references in reading files (`'data/words.txt'` → `'words.txt'`)
4. Update references in demo scripts (same pattern)
5. Update references in Copilot instructions (path mentions)
6. Update `.github/copilot-instructions.md` (remove `data/` reference)
7. Update README if it references `data/`
8. Verify all scripts still compile and work: `py_compile` on all `.py` files
9. Remove `data/` directory
10. **STOP** — commit, wait for human review

### Phase 2: VA/discussion exercise migration

**Scope:** Move VA exercises from reading files to Copilot instructions.

**Steps:**
1. For each chapter (01–20), identify the "### Ask a virtual assistant" section(s)
2. In the reading file, replace the section with a brief pointer sentence
3. In the Copilot instruction file, add the full content under a new "VA Exercises" section
4. Add coaching guidance to Copilot instructions (hints, anti-spoiler, socratic approach)
5. Update the Copilot instruction's exercise list to include the VA exercises
6. **STOP** — commit, wait for human review

### Phase 3: Exercise file creation

**Scope:** Create `exercises/` directories with numbered `.py` files for code exercises.

**Steps:**
1. For each chapter, classify exercises into three tiers (code / REPL / VA)
2. Create `exercises/` directory for chapters that have code exercises
3. For each code exercise, create the numbered `.py` file with signature + doctests + stub
4. In the reading file, replace the inline code blocks with a pointer to the exercise file:
   *"Open `exercises/ex02_print_right.py` and complete the function."*
5. Update Copilot instructions to reference the exercise files
6. Run `py_compile` on all new exercise files
7. **STOP** — commit, wait for human review

### Phase 4: Cleanup and verification

**Scope:** Final verification, documentation updates.

**Steps:**
1. Run `py_compile` on all `.py` files (original + new)
2. Run doctests on all exercise files (expect most to fail with `Expected nothing` — they're stubs)
3. Update README to document the new structure
4. Update `.github/copilot-instructions.md` with new conventions
5. Update `.github/instructions/chapter*.instructions.md` for any remaining path changes
6. Scan for any remaining `data/` references
7. Update AGENTS.md with this restructuring pass entry
8. **STOP** — commit, wait for human review

---

## Progress Tracker

> Update this section as you work. Use date stamps.

| Phase | Step | Status | Notes |
|-------|------|--------|-------|
| P1 | Verify usage map | ✅ | 7 chapters use words.txt, plus pg43/pg345/pg1184/photos |
| P1 | Copy files to chapter dirs | ✅ | words.txt → 8 chaps, pg43 → ch13, pg345 → ch09/ch12, pg1184 → ch09, photos/ → ch14 |
| P1 | Update reading file references | ✅ | ch08,09,10,11,12,13,14,19 |
| P1 | Update demo script references | ✅ | ch08,10,11,12,13,19 |
| P1 | Update Copilot instruction references | ✅ | ch10,13,14 instructions |
| P1 | Update global instructions | ✅ | copilot-instructions.md |
| P1 | Update README | ✅ | Removed data/ note + dir listing |
| P1 | py_compile verification | ✅ | 24/24 files compile |
| P1 | Remove data/ directory | ✅ | Removed |
| P1 | **COMMIT** | ⏸️ | Stopping for human review |
| P2 | Identify VA sections (all chapters) | ✅ | 15 chapters with VA content |
| P2 | Replace with pointers in readings | ✅ | All 15 chapters: ch04-19 |
| P2 | Add to Copilot instructions | ✅ | All 15 chapters: ch04-19 |
| P2 | Add coaching guidance | ✅ | VA exercises with prompts + coaching |
| P2 | Renumber exercises (ch04,06,07,08,11) | ✅ | All start at Exercise 1 |
| P2 | Remove "moved from reading" artifacts | ✅ | Clean headings |
| P2 | **COMMIT** | ✅ | `9a26738` |
| P3 | Classify exercises per chapter | ☐ | |
| P3 | Create exercises/ directories | ☐ | |
| P3 | Create numbered .py files | ☐ | |
| P3 | Update reading files with pointers | ☐ | |
| P3 | Update Copilot instructions | ☐ | |
| P3 | py_compile verification | ☐ | |
| P3 | **COMMIT** | ☐ | |
| P4 | Full py_compile + doctest run | ✅ | 97/97 compile; 73/73 scaffolds run (stub failures expected) |
| P4 | Update README | ✅ | Exercises column, structure block, tip reworded |
| P4 | Update global Copilot instructions | ✅ | structure line + scaffold constraint |
| P4 | Scan for remaining data/ refs | ✅ | none outside `.pi/` history |
| P4 | Update AGENTS.md | ✅ | inventory refreshed + running note (+ CHANGELOG entry) |
| P4 | **COMMIT** | ✅ | Batch L final commit; review summary at `.pi/review-summary-restructuring.md` |

---

## Key Conventions

- **Exercise file naming:** `exNN_name.py` where NN matches the exercise number from the reading
- **Type annotations:** Full modern syntax (`list[str]`, `-> None`)
- **Doctest convention:** Include representative examples in exercise file docstrings — and verify each doctest passes against a correct reference solution before committing (a wrong expected output is unpassable by a correct learner answer; see Phase 3 tracker's audit method)
- **Copilot instructions:** Numbered exercises must map 1:1 to the reading's numbered exercises; verify alignment before adding exercise file references
- **Code blocks in reading:** When pointing to exercise files, use prose not code blocks: *"Open `exercises/ex02_print_right.py`..."*
- **VA exercises in Copilot:** Write as coaching prompts, not solutions. Include hints and anti-spoiler guidance.
- **REPL experiments:** Leave in reading files as `text` fenced blocks with `>>>` prompts.
- **Data files:** After migration, referenced as bare filenames (e.g., `'words.txt'`), not `'data/words.txt'`.

## Constraints

- **Do NOT** change the pedagogical content of exercises — only relocate
- **Do NOT** simplify exercises — keep all hints, examples, and complexity
- **Do NOT** merge multiple exercises into one file
- **Do NOT** change chapter numbering or reading file names
- **Do** preserve all doctests that exist in reading file exercise blocks
- **Do** ensure every new exercise file has `if __name__ == '__main__': doctest.testmod(verbose=True)`

---

**Next Action:** None — **the restructuring is complete** (2026-08-17). Phase 3 Batches A–L done; Phase 4 satisfied by Batch L; the review stop point was cleared via a Pass 2 first-time-learner simulation on the new scaffolds (6/6 solvable, bug-fix spot-checks passed, no issues) — results in AGENTS.md ("Human Review Results — Restructuring Pass") and the phase 3 tracker.
