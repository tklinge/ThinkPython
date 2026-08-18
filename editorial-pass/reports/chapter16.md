# Chapter 16 — Classes and Methods (report-only)

**Scope:** `reading-16-classes-and-methods.md`,
`demo_classes_and_methods.py`, `exercises/ex01_date_class_with_methods.py`,
`.github/instructions/chapter16.instructions.md`.

**Verified against:** Python 3.14.4. All 16 REPL transcripts in the reading
re-run with a reference `Time` class in `/tmp` (never in the repo); the demo
ran end-to-end in the chapter dir (exit 0) and left no artifacts. The
scaffold's doctests verified achievable with a reference `Date` solution in
`/tmp`.

## Summary

The chapter is in good shape — no technical errors in any code example or
transcript (all 16 re-run and match), the demo is clean and runnable, and the
single exercise maps 1:1 across reading/instructions/scaffold. It is the
smallest chapter in the set (1 exercise) and carries the standard
already-ruled retrofit items: two-fence transcript conversion (G1),
Code Exploration section (G5), footer book-chapter reference (G6),
VA-subsection retrofit (G3), and the demo's exercise-solutions NOTE marker
(Decision 11). Two small wording nits (invariant wording vs. the code;
"class method" for a concept this edition never teaches) and one
wording/annotation tension around fractional seconds round it out. Effort:
**light** — sixteen mechanical fence merges plus four small retrofits, with
two author calls on optional exercise additions.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🔵 | Reading, "Debugging" (~line 417) | "…and if `hour` is positive" — but `is_valid` accepts `hour == 0` (it only fails on `self.hour < 0`; `Time(0, 0, 0).is_valid()` → `True`, verified). The demo's `is_valid` docstring already says the correct thing: "hour >= 0". | Change "positive" to "nonnegative" so the prose matches the code (and the demo). |
| A.2 | 🔵 | Reading, "Debugging" (~line 418) + all `__init__` definitions | "…but we might allow `second` to have a fractional part" — but the annotation is `second: int` (reading and demo), and allowing a float would crash the chapter's own formatting: `f'{1.5:02d}'` raises `ValueError: Unknown format code 'd' for object of type 'float'` (verified). The demo's attribute docstring ("second: float or int") inherits the contradiction. | Pick one: (a) add a half-sentence that the current `__str__` format only handles integer seconds, so fractional seconds are a future refinement; or (b) drop the "fractional part" clause. Option (a) keeps the book's intent and the `int` annotations. |
| A.3 | 🔵 | Demo `__main__`, `__str__` block | `print(f"print(end):", end)` — f-string prefix with no placeholders. | `print("print(end):", end)`. Cosmetic only. |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Reading, all "run and show output" blocks | **16 two-fence blocks** (`python` fence for the call/assignment, separate `text` fence for the printed output) — the anti-pattern G1 / Decision 7 converts away (ch07–15 done). Representative lines: 60/64, 71/75, 111/116, 161/165, 195/200, 227/231, 257/261, 268/272, 278/282, 307/312, 318/323, 329/334, 340/345, 371/378, 433/438, 442/446. | Merge each pair into a single `text` fence with `>>>` prompts (ch13/15 style); keep all `def`/`class` blocks in `python` fences. No `python` fence in this chapter currently contains `>>>`, so the conversion is purely structural. |
| B.2 | 🟡 | Reading, Attribution footer | Still the bare "Original copyright: Copyright 2024…" phrasing — G6 / Decision 1 requires the book-chapter reference. ch16 → **book Chapter 15** (the instructions file already says "Book Ch. 15"). | Replace with the approved phrasing: "Adapted from Chapter 15 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey ([CC BY-NC-SA 4.0](…))." Keep the remaining footer lines (code license, text license, adaptation copyright/license). |
| B.3 | 🟡 | Reading, Exercises section | No "Code Exploration" section (G5): the demo is only discoverable via the agent, and it contains a **complete solution to Exercise 1** (the `Date` class), so the solutions warning is required (Decision 11). | Add a "## Code Exploration" section before "## Exercises" (ch15 wording): link `demo_classes_and_methods.py`, summarize what it shows (methods, `self`, static vs. instance methods, `__init__`/`__str__`/`__add__`, operator overloading, `assert`-based invariant checking), and warn that it contains the complete exercise solution — work the exercise first. |
| B.4 | 🟡 | Demo | The `# --- Date class (exercise solution) ---` section lacks the `# NOTE: … complete solutions to Exercises … — coach with hints, don't paste these in.` marker (Decision 11; ch09/ch13/ch15 pattern). The instructions file already carries the "Solution awareness" warning, so only the demo marker is missing. | Add the NOTE marker directly above `# --- Date class (exercise solution) ---`. |
| B.5 | 🟡 | Reading, Exercises section | VA material is a single "### Exercise: Ask a virtual assistant" paragraph naming 2 of the 3 instruction VA topics (static-vs-instance, function→method rewrite); **VA 3 (decorators / `@staticmethod`)** is missing. G3 / Decision 13 OQ1 + Decision 14 require the named subsection with a 1:1 topic list for ch15–20. | Retrofit to "### Virtual assistant exercises" (ch15 format): numbered list — 1. **Static vs. instance methods** (what's the difference; why "static"), 2. **Code transformation** (ask the VA to rewrite a standalone function like `subtract_time` as a method of `Time`; discuss `self` and the `@staticmethod` it may suggest), 3. **Decorators (optional exploration)** (what is a decorator; explain `@staticmethod`). Keep the "Full interactive prompts are in your Copilot instructions" closer. |

**Verified consistent:** glossary "method" link → ch08 is correct (ch08 is where the edition first introduces the word "method", via `readline` on file objects); cross-chapter links (ch15, ch08) and the `exercises/ex01_*.py` link resolve; type annotations complete and modern; no `python` fence contains `>>>`; no images, data files, or Jupyter artifacts in the chapter.

## C. Pedagogical quality & improvements

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 💡 | Exercise set | Only **1** code exercise (the minimum in the book; neighbours have 3–7). The chapter teaches `add_time` as an instance method, `__add__` / operator overloading, and `is_valid` + `assert` at length, but none of them is practiced — the lone exercise reuses the previous chapter's `Date` material in method form. | Optional: add an `ex02` scaffold that moves the reading's own `Time` material into practice, e.g. (1) write `add_time` as a method on the ch15 `Time` and (2) add `__add__` so `start + duration` works, with doctests mirroring the reading's `11:12:00` examples (and/or a small `is_valid`/assert task). Keep the 1:1 reading↔instructions↔scaffold mapping if added. Author call. |
| C.2 | 💡 | Reading, "Static methods" | The chicken-and-egg framing and the `Time.int_to_time(34800)` → `start.print_time()` sequence land well; no change suggested. Noted so the section isn't second-guessed. | — |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🔵 | Reading, VA exercise paragraph | "…try asking it to rewrite a standalone function as a **class method**." In Python, *class method* is a specific concept (`@classmethod`) that this edition never teaches; the chapter's actual topic is rewriting a function as a (instance) **method**. | "…rewrite a standalone function as a **method**." (The B.5 rewrite absorbs this fix.) |

## Verified clean

- **Compile:** `py_compile` passes on demo + scaffold (Python 3.14.4).
- **All 16 transcripts re-run and matching:** `Time.print_time(start)` / `start.print_time()` → `09:40:00`; `start.time_to_int()` → `34800`; `Time.int_to_time(34800)` → `09:40:00`; `start.add_time(1, 32, 0)` → `11:12:00`; `end.is_after(start)` → `True`; `end.__str__()` / `str(end)` → `'11:12:00'`; `print(end)` → `11:12:00`; `Time(9, 40, 0)` / `Time()` / `Time(9)` / `Time(9, 45)` → `09:40:00` / `00:00:00` / `09:00:00` / `09:45:00`; `Time(9,40,0) + Time(1,32,0)` → `11:12:00`; `Time(minute=132)` → `00:132:00`; `start.is_after(duration)` → `AssertionError: other is not a valid Time`.
- **Demo:** runs end-to-end (exit 0), no artifacts; all printed values correct (including the `Date` exercise-solution block: `1933-06-22`, `False`, `True`).
- **Exercise achievability (reference solution in `/tmp`):** all 5 ex01 doctests pass with a standard `Date` solution (`__init__`, `__str__`, `to_tuple`, `is_after`); the shipped stub fails at the doctests (stub `Date` prints a repr), not with a syntax/import error — correct scaffold shape. Module docstring = exercise text; `doctest.testmod(verbose=True)` runner present; no solution code leaked.
- **Exercise count:** 1 = 1 = 1 (reading / instructions / scaffolds); VA material present in both reading and instructions (alignment gap noted in B.5).
- **Instructions file:** Socratic tone, anti-spoiler policy, "Solution awareness" warning, `self`-is-implicit coaching, common pitfalls (including `@staticmethod` guidance) all present.
- **Data:** none needed/used; no `data/` refs; no image references; no Jupyter artifacts.

## Open questions

**Resolved 2026-08-18:** the author approved both — see Decisions Log
item 15 in `EDITORIAL_PASS.md` (OQ1 yes, add the `add_time`/`__add__`
exercise; OQ2 option (a), keep the fractional-`second` sentence with the
`:02d` caveat).

1. **New exercise (C.1):** add an `ex02` scaffold practicing the chapter's own
   material — `add_time` as a method + `__add__` (optionally with an
   `is_valid`/assert task) — or keep the set at one? (Author call, same
   pattern as the ch15 OQ2 ruling; the editor leans **yes** since
   `add_time`/`__add__` are the chapter's centrepiece and currently
   unpracticed.)
2. **Fractional seconds (A.2):** option (a) — keep the book's "fractional
   `second`" sentence and add a half-sentence that the current `__str__`
   format only handles integer seconds — or option (b) drop the clause?
   Editor leans **(a)** (preserves the book's invariant discussion and
   foreshadows why invariants matter).
