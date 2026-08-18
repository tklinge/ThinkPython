# Chapter 15 — Classes and Functions (report-only)

**Scope:** `reading-15-classes-and-functions.md`,
`demo_classes_and_functions.py`, `exercises/ex01_subtract_time.py`,
`exercises/ex02_is_after.py`, `exercises/ex03_date_class.py`,
`images/object-diagram.svg`, `images/stack-diagram-increment.svg`,
`.github/instructions/chapter15.instructions.md`.

**Verified against:** Python 3.14.4. All transcripts in the
prototype-and-patch / design-first sequence re-run with reference code in
`/tmp` (never in the repo); the demo ran end-to-end in the chapter dir
(exit 0) and left no artifacts. Scaffolds' doctests verified achievable
with reference solutions in `/tmp`.

## Summary

The chapter is structurally in good shape — the OOP-vocabulary scaffolding,
the pure-function / copy / `divmod` material, and all three exercises are
sound and the scaffolds are achievable. But it has the pass's clearest
technical problem: **two incorrect REPL transcripts (A.1, A.2), both in the
load-bearing prototype-and-patch → design-first sequence** — a learner who
types the shown calls gets a different answer than the book prints. Beyond
that, the standard already-ruled retrofit items are outstanding: two-fence
transcript conversion (G1), SVG→Mermaid for the object + stack diagrams
(G2), Code Exploration section (G5), footer book-chapter reference (G6),
VA-subsection retrofit (G3), and the demo's exercise-solutions NOTE marker
(Decision 11). Effort: **moderate** — two one-number transcript fixes plus
the mechanical G1 conversion and two diagram rewrites.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🔴 | Reading, "Prototype and patch", `add_time(start, 0, 92, 0)` transcript (~line 363) | Shown as `09:132:00`, but the `increment_time` in effect at that point is the **improved if-check version**, which yields `10:72:00` (verified). `09:132:00` is what the *original* no-carry version produces; the improved version has already carried the minute. | Change the transcript to `10:72:00`. The narrative still holds ("the result is not a valid time" — minute `72`). |
| A.2 | 🔴 | Reading, "Design-first development", final `add_time` example (~line 508) | `start = make_time(9, 40, 0); end = add_time(start, 1, 32, 0)` shown as `10:52:00`, but 9:40 + 1h32m = **`11:12:00`** (verified). `10:52:00` is the earlier 9:20-start example's result and was carried over. | Change the transcript to `11:12:00`. (Note: the demo's `add_time_design_first(make_time(9,40,0),1,32,0)` already correctly prints `11:12:00`, so the demo and reading currently disagree.) |
| A.3 | 🔵 | Demo `__main__`, "Prototype and patch: the bug" block | The block is labelled "the bug" but it calls the **fixed** `add_time` and prints the correct `11:12:00` — it never shows the buggy value. | Relabel to e.g. "Prototype and patch: corrected result", or actually demonstrate the pre-fix `10:72:00`/invalid output for contrast. |
| A.4 | 🔵 | Demo `Time`/`Date` classes vs reading | The reading deliberately **defers `__init__`** ("we'll cover them in upcoming chapters") and shows empty `class Time:` bodies; the scaffolds correctly follow that. But the demo defines `Time`/`Date` *with* `__init__` (default-arg) constructors — the one place a learner meets `__init__` before it is taught. | Not an error (demo is reference code, and the instructions already coach `__init__` as next-chapter). Optionally add a one-line `# NOTE: __init__ is covered in the next chapter; this is just a convenience constructor.` to forestall confusion. |
| A.5 | 🔵 | `ex02_is_after.py`, `is_after` docstring | "Checks whether `t1` is after `t2`." — indicative voice, inconsistent with ex01/ex03 and the demo, which use imperative ("Check", "Compute", "Return"). | Change to "Check whether `t1` is after `t2`." for consistent docstring voice. |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Reading, all "run and show output" blocks | **17 two-fence blocks** (a `python` fence for the call/assignment, then a separate `text` fence for the printed output) — the anti-pattern G1 / Decision 7 converts away (ch07–13 done). Representative lines: 114/118, 138/143, 154/159, 165/171, 188/194, 231/236, 275/280, 287/291, 311/317, 344/349, 357/362, 370/375, 391/396, 416/421, 455/461, 477/482, 501/507. | Merge each pair into a single `text` fence with `>>>` prompts (ch13 style); keep `def` blocks and the class definition in `python` fences. |
| B.2 | 🟡 | Reading, Attribution footer | Still the bare "Original copyright: Copyright 2024…" phrasing — G6 / Decision 1 requires the book-chapter reference. ch15 → **book Chapter 14** (the instructions file already says "Book Ch. 14"). | Replace with the approved phrasing: "Adapted from Chapter 14 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey ([CC BY-NC-SA 4.0](…))." Keep the remaining footer lines (code license, text license, adaptation copyright/license). |
| B.3 | 🟡 | Reading, Exercises section | No "Code Exploration" section (G5): the demo is only discoverable via the agent, and it contains **complete solutions to all three exercises**, so the solutions warning is required. | Add a "## Code Exploration" section before "## Exercises" (ch13 wording): link `demo_classes_and_functions.py`, summarize what it shows, and warn that it contains complete exercise solutions — work the exercises first. |
| B.4 | 🟡 | Demo | No `# NOTE: … complete solutions to Exercises … — coach with hints, don't paste these in.` marker (Decision 11; ch09/ch13 pattern). The `# --- Exercise solutions ---` section (`subtract_time`, `is_after`, and the `Date` functions) is the missing half; the instructions file already carries the do-not-provide warning. | Add the NOTE marker directly above `# --- Exercise solutions ---`. |
| B.5 | 🟡 | Reading, Exercises intro | VA topics are a prose one-paragraph (ch12/14 one-liner style). It names 2 of the 3 instruction VA topics (OOP vocabulary, f-string format specifiers); `__init__` awareness (VA 3) is only implied. G3 / Decision 13 established the named "Virtual assistant exercises" subsection for topic-list chapters. | See Open question 1 — if retrofitting, add the subsection and align the topic list 1:1 with the instructions (VA 1–3). |
| B.6 | 🔵 | `images/object-diagram.svg`, `images/stack-diagram-increment.svg` | Two SVG diagrams remain (G2 / Decision 6 explicitly deferred ch15 to its own pass). Both are representable in Mermaid using the `flowchart LR` style already used in ch10/ch11. | Convert both to Mermaid and delete the SVGs. Object diagram: `lunch --> Time`, `Time --> hour=11 / minute=59 / second=1`. Stack diagram: two frame boxes (`__main__` with `start`, `increment_time` with `time`/`hours: 1`/`minutes: 32`/`seconds: 0`), both `start` and `time` arrows to the same `Time(hour=9,minute=20,second=0)` node, with an "alias" caption. |

## C. Pedagogical quality & improvements

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 💡 | Reading, prototype-and-patch → design-first | The two 🔴 transcript errors (A.1/A.2) sit *exactly* in this sequence, which is the chapter's pedagogical heart (incrementally patched code vs the base-60 insight). Fixing them is not just a correctness win — it keeps the "each new example is a valid, reproducible step" rhythm that makes the argument land. | Fix A.1 + A.2 as part of this pass; re-run the whole sequence in `/tmp` to confirm a clean monotonic narrative. |
| C.2 | 💡 | Exercise set | Only **3** exercises (fewer than neighbouring ch17's 5). `is_after` appears twice (Time in ex02, Date in ex03) and both reduce to "convert then compare" — conceptually near-duplicate. `copy` and `int_to_time` (both taught at length) have **no** exercise attached. | Optional: add one small exercise that (a) uses `copy.copy` (e.g. write a pure `add_time` or a `make_copy`) and/or (b) round-trips through `int_to_time`, so the two load-bearing helpers get practice. Keep the existing 1:1 reading↔instructions↔scaffold mapping if added. |
| C.3 | 🔵 | Reading, "Design-first development" | "`hour` attribute is the 'thirty-six hundreds column'" is jargon-dense; the surrounding base-60 explanation is otherwise clear. | Optional: add a half-sentence gloss ("i.e. hours, because 60 × 60 = 3600") to keep the sexagesimal idea concrete. Not worth changing on its own. |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🔵 | Reading, "Prototype and patch" (~line 427) | "like putting a patch on tire with a puncture" — missing article. | "on **a** tire". |

## Verified clean

- **Compile:** `py_compile` passes on demo + all 3 scaffolds (Python 3.14.4).
- **Exercise achievability (reference solutions in `/tmp`):**
  - ex01 `subtract_time` → `1`, `121`, `5520` — all 3 scaffold doctests pass.
  - ex02 `is_after` → `True`, `False`, `True` — all 3 scaffold doctests pass (equal times → `False`).
  - ex03 `make_date`/`print_date`/`is_after` → prints `1933-06-22`; Sep 17 1933 after Jun 22 1933 → `True`. All scaffold doctests pass.
  - Stubs fail at `# YOUR CODE HERE` (return `None`/`pass`), not with a syntax/import error — correct scaffold shape.
- **Transcripts re-run and matching:** `type(lunch)`, `print(lunch)` (`0x...`), the `:02d` f-string (`11:59:01`), `total_minutes` → `719`, `start is end`/`start == end` → `False`, the divmod walkthrough (`end.minute`→132, `divmod(132,60)`→`(2,12)`, `11:12:00`), final `add_time(start, 0, 90, 120)` → `11:12:00`, and the Debugging section (`isinstance`, `hasattr`, `vars(start)` → `{'hour': 9, 'minute': 40, 'second': 0}`). **Only** A.1 and A.2 are wrong.
- **Demo:** runs end-to-end (exit 0), no artifacts left; its embedded outputs are all correct (including the `11:12:00` that the reading gets wrong in A.2).
- **Scaffold shape:** ex01/ex02 carry the `# ---- Working helpers ----` marker (they reuse `make_time`/`time_to_int` from the reading); ex03 correctly omits it (no reading helpers — the `Date` class is given in the exercise). Module docstring = exercise text; `doctest.testmod(verbose=True)` runner present in all three. No solution code leaked into any scaffold.
- **Fence types:** no `python` fence contains `>>>` (the issue is the two-fence *style*, B.1, not misplaced prompts).
- **Links/refs:** cross-chapter links (ch07, ch10, ch17), both `images/*.svg`, and all three `exercises/*.py` links resolve; instructions `File:` refs point to real scaffolds.
- **Exercise count:** 3 = 3 = 3 (reading / instructions / scaffolds). VA topics present in both reading and instructions (alignment gap noted in B.5).
- **Instructions file:** Socratic tone, anti-spoiler policy, "Solution awareness" warning, `__init__` next-chapter coaching all present.
- **Data:** no data files needed/used in ch15; no `data/` refs; no Jupyter artifacts.

## Open questions

**Resolved 2026-08-18:** the author approved all three — see Decisions Log
item 14 in `EDITORIAL_PASS.md` (OQ1 yes, OQ2 yes with the proposed
`make_copy` + `add_seconds` shape, OQ3 yes add the NOTE).

1. **VA subsection (B.5):** retrofit ch15 to the named "Virtual assistant
   exercises" subsection (ch13/ch14 style) with the topic list aligned 1:1
   with the instructions (VA 1 OOP vocabulary, VA 2 f-string format
   specifiers, VA 3 `__init__` awareness)? This matches the already-ruled
   G3 / Decision 13 pattern for topic-list chapters. Editor leans **yes**
   (consistent with the ch14 ruling); confirm so the fix pass applies it.
2. **New exercise (C.2):** add a `copy`/`int_to_time` exercise so the two
   helpers that get heavy reading coverage get practice, or keep the set at
   three? (Author call — no action unless the author wants a 4th scaffold.)
3. **Demo `__init__` (A.4):** leave the demo's `__init__` constructors as
   silent reference code (instructions already coach `__init__` as
   next-chapter), or add the one-line `# NOTE` to defuse the
   "why is there an `__init__` here?" surprise? Editor leans **add the
   NOTE** (cheap, removes a real stumbling block for the first OOP chapter).
