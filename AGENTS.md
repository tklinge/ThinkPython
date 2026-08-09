# AGENTS.md — Repository Instructions for AI Coding Agents

## Role and Context

You are assisting **Titus Klinge** in maintaining *Think Python, 3rd Edition* (by Allen B. Downey), adapted for **self-directed learning with GitHub Copilot** in VS Code.

The learner works through markdown readings and exercises in VS Code, guided by Copilot's chat/agent features — **not** by running Jupyter notebooks.

---

## Chapter Index

All 21 chapters are migrated and in markdown format. Repo `chapterXX` maps to book `Ch. XX-1` after the setup chapter (e.g., `chapter02` = book Ch. 1).

| Repo chapter | Book chapter | Topic | Reading | Copilot instructions |
|---|---|---|---|---|
| `chapter00` | Preface | Introduction | `reading-00-introduction.md` | None |
| `chapter01` | New | Setup | `reading-01-setup.md` | `chapter01.instructions.md` |
| `chapter02` | Ch. 1 | Programming as a Way of Thinking | `reading-02-programming-as-a-way-of-thinking.md` | `chapter02.instructions.md` |
| `chapter03` | Ch. 2 | Variables and Statements | `reading-03-variables-and-statements.md` | `chapter03.instructions.md` |
| `chapter04` | Ch. 3 | Functions | `reading-04-functions.md` | `chapter04.instructions.md` |
| `chapter05` | Ch. 4 | Functions and Interfaces (turtle) | `reading-05-functions-and-interfaces.md` | `chapter05.instructions.md` |
| `chapter06` | Ch. 5 | Conditionals and Recursion | `reading-06-conditionals-and-recursion.md` | `chapter06.instructions.md` |
| `chapter07` | Ch. 6 | Return Values | `reading-07-return-values.md` | `chapter07.instructions.md` |
| `chapter08` | Ch. 7 | Iteration and Search | `reading-08-iteration-and-search.md` | `chapter08.instructions.md` |
| `chapter09` | Ch. 8 | Strings and Regular Expressions | `reading-09-strings-and-regular-expressions.md` | `chapter09.instructions.md` |
| `chapter10` | Ch. 9 | Lists | `reading-10-lists.md` | `chapter10.instructions.md` |
| `chapter11` | Ch. 10 | Dictionaries | `reading-11-dictionaries.md` | `chapter11.instructions.md` |
| `chapter12` | Ch. 11 | Tuples | `reading-12-tuples.md` | `chapter12.instructions.md` |
| `chapter13` | Ch. 12 | Text Analysis and Generation | `reading-13-text-analysis-and-generation.md` | `chapter13.instructions.md` |
| `chapter14` | Ch. 13 | Files and Databases | `reading-14-files-and-databases.md` | `chapter14.instructions.md` |
| `chapter15` | Ch. 14 | Classes and Functions | `reading-15-classes-and-functions.md` | `chapter15.instructions.md` |
| `chapter16` | Ch. 15 | Classes and Methods | `reading-16-classes-and-methods.md` | `chapter16.instructions.md` |
| `chapter17` | Ch. 16 | Classes and Objects | `reading-17-classes-and-objects.md` | `chapter17.instructions.md` |
| `chapter18` | Ch. 17 | Inheritance | `reading-18-inheritance.md` | `chapter18.instructions.md` |
| `chapter19` | Ch. 18 | Python Extras | `reading-19-python-extras.md` | `chapter19.instructions.md` |
| `chapter20` | Ch. 19 | Final Thoughts | `reading-20-final-thoughts.md` | `chapter20.instructions.md` |

### Chapter Layout

Each chapter folder contains:

1. **`reading-XX-TOPIC.md`** — The main reading. REPL examples use ` ```text ` with `>>>` prompts. Script code uses ` ```python ` without prompts.
2. **`.py` scripts** — Supporting demo scripts with exercises. Contain full type annotations and (in exercises) doctest scaffolds.
3. **`images/`** — Chapter-specific diagrams and figures (SVG or PNG).

Each chapter has a Copilot instruction file at `.github/instructions/chapterXX.instructions.md` defining teaching persona, exercise coaching flow, and environment defaults.

---

## Repository Structure

```
ThinkPython/
├── AGENTS.md                          # This file + Phase 2 tracking
├── README.md                          # Chapter index and adaptation log
├── PLAN_PHASE2.md                     # Editorial roadmap
├── chapter00/ ... chapter20/          # Chapter folders
│   ├── reading-XX-TOPIC.md            # Main reading
│   ├── demo_*.py                     # Demo scripts with exercises
│   └── images/                       # Diagrams
├── .github/
│   ├── copilot-instructions.md        # Global Copilot instructions
│   └── instructions/
│       └── chapterXX.instructions.md  # Per-chapter coaching flows
└── data/                              # Shared data files
```

---

## Content Standards

### Markdown Notation

| Context | Fencing | Content |
|---|---|---|
| REPL transcript | ` ```text ` | `>>>` prompt + output lines |
| Script code | ` ```python ` | No `>>>` prompts |
| Expected error output | ` ```text ` | Error message only |
| Shell command | ` ```bash ` | No `>>>` prompts |
| Doctests (in code blocks) | ` ```python ` | `>>>` inside Python (valid doctest format) |

**Key rule:** Never use ` ```python ` with `>>>` REPL prompts — use ` ```text ` instead. Exception: doctest blocks within Python functions, where `>>>` is valid Python syntax.

### Python Code

- **Full type annotations** on every function (parameters + return type)
- Modern type syntax: `list[str]`, `dict[str, int]`, `tuple[int, ...]` (not `typing.List`, etc.)
- `None` return type for void functions: `def func() -> None:`
- snake_case for functions and variables
- Doctests in exercise scaffolds

### Links

- Cross-chapter references use **relative links**: `[Chapter X](../chapterXX/reading-XX-topic.md)`
- No references to `.ipynb` files or the `thinkpython/` package (both removed)
- Attribution footer links (allendowney.com, creativecommons.org) are acceptable external links

---

## Teaching Methodology

The target learning model is **self-directed with AI assistance**:

- **Learner reads** the markdown chapter in VS Code
- **Learner practices** in the VS Code Python REPL or by running `.py` scripts
- **Copilot coaches** through exercises using per-chapter instruction files
- **Socratic style**: prediction → experiment → observation → explanation
- **Anti-spoiler**: hints before solutions
- **One concept at a time**: avoid information overload

---

## Key Constraints

- **No Jupyter dependency** — learner should never need to run notebooks
- **No build/packaging** — this is a learning resource, not a library
- **All links relative** where possible (self-contained repo)
- **Attribution preserved** — CC BY-NC-SA 4.0 for text, MIT for code
- **Numbering offset** — repo chapter numbers offset by 2 from book chapters (`chapter02` = book Ch. 1)
- **Full type annotations** — all functions are fully typed
- **Demo scripts contain solutions** — never leak to learners; use only for verification

---

## Current Priority

**Phase 2: Post-Migration Editorial.** All five workstreams complete. See commit history and [PLAN_PHASE2.md](PLAN_PHASE2.md) progress log for details.

### Phase 2 Status

| Workstream | Status | Detail |
|---|---|---|
| A: Repository Cleanup | ✅ Done | Notebooks, thinkpython/, __pycache__ deleted; README, .gitignore, copilot-instructions updated |
| B: Link Audit | ✅ Done | 10 external notebook links → relative; 30 cross-chapter relative links added; all links verified |
| C: Notation Consistency | ✅ Done | 93 REPL blocks converted; 7 doctest blocks restored; zero violations remain |
| D: Type Hints | ✅ Done | ~200 function definitions across 22 files annotated; chapter04 reading expanded |
| E: Copilot Instructions | ✅ Done | All 21 chapters: Bloom's Taxonomy outcomes, difficulty markers, prerequisites, solution awareness, Common Pitfalls |

---

## Remaining Work

None. All four polish items complete.

### 1. ~~Type hints in reading examples (4–6h)~~ ✅ Done (2026-07-10)

**Complete.** 244/245 function definitions across chapters 04–19 now have full type annotations. Applied in 4 batches across 3 commits:

- Batch 1 (ch04, ch06, ch09, ch10): 20 functions — commit `24f69dd`
- Batch 2 (ch05, ch11–ch14): 54 functions — commit `3d4180b`
- Batch 3 (ch07, ch08, ch15, ch16): 77 functions — commit `7903195`
- Batch 4 (ch17–ch19): 91 functions — commit `d44073e`

The 1 remaining untyped (`print_twice(string: str)` in ch04) is intentional pedagogical scaffolding — introduces parameter annotations before return annotations.

**Pattern applied:** All types cross-referenced against demo scripts in same chapters. Modern syntax used throughout (`list[str]`, `dict[str, int]`, `int | None`, etc.). Custom types (`Time`, `Point`, `Card`, etc.) used where appropriate.

**Known patterns a future agent should be aware of:**
- Exercise scaffolds (e.g., `is_anagram`, `subtract_time`) have `return None` as a placeholder but are typed with their *intended* return type (`-> bool`, `-> int`). Students replace `None` with actual logic.
- `re.Match | None` in ch09 `find_first` requires `import re` in scope (imported in a separate reading block).
- `db` parameter left untyped in ch14 (`walk_images(dirname, db, extensions)`) — `shelve.Shelf` has no clean static type; matches demo script.
- `run_doctests(func: object)` uses `object` where `Callable` would be more precise; `Callable` not introduced until later chapters.

### 2. ~~Glossary cross-links (3–5h)~~ ✅ Done (2026-08-06)

**Complete.** 17 links across 9 reading files — commit `76b839c`. Two types of links applied:

- **6 glossary redefinition links** — back-reference notes in glossary entries that redefine terms from earlier chapters (modulus operator → ch04, value → ch02, hash function → ch11, attribute → ch10, pure function → ch07, method → ch08)
- **11 body text links** — markdown links on terms first referenced in body text from earlier chapters (frame, recursive, objects, sequence, hash function, attributes, method, object-oriented programming)

**Not in scope:** Links in glossary entries that reference earlier concepts without being redefinitions (e.g., ch11 **dictionary** references key-value pairs from earlier). Not adding links to every occurrence of foundational terms (function, variable, statement) — only first meaningful cross-chapter references. Could be expanded in a future pass if desired.

### 3. ~~`bash` blocks for shell commands (1–2h)~~ ✅ Done (2026-08-06)

**Complete — zero violations.** Surveyed all 21 reading files (563 ` ```text ` blocks, 0 ` ```sh ` blocks, 4 ` ```bash ` blocks). All shell command blocks (`head`, `tail`, `python3 -c`) already use correct ` ```bash ` fencing from Phase 2 migration. `pip install` references are inline backtick code, not in code blocks. No edits needed.

### 4. ~~Index / TOC file (2–3h)~~ ✅ Done (2026-08-06)

**Complete.** Created `LEARNING_PATH.md` at repo root — commit `b36b4e9`. 81-line file with:

- 21-chapter table (repo #, book chapter, topic, reading link, demo script links, difficulty)
- Quick-start "How to Use" section
- "Getting Help" section with Copilot guidance
- "What Comes Next" section with post-course resources
- 45 unique relative links, all verified
