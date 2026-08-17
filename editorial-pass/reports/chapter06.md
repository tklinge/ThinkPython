# Chapter 6 Report — Conditionals and Recursion

**Files:** `chapter06/reading-06-conditionals-and-statements.md` →
`chapter06/reading-06-conditionals-and-recursion.md` (682 lines),
`chapter06/countdown.py`, `chapter06/draw_tree.py`,
4 scaffold files in `chapter06/exercises/`,
`.github/instructions/chapter06.instructions.md`

## Summary

Technically sound — every transcript verified, all scaffolds well-formed and
achievable. The main issue is **structural**: two sections ("Integer division
and modulus", "Keyboard input") are near-verbatim reprints of chapter 4
sections with the same examples, despite the chapter framing them as a
"review." For a polished book this reads as padding. Also the usual
convention nits (bare fences, dash style, heading case) and the footer.
Effort to fix: medium (~1 h, mostly the condensation).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| ✅ | All `>>>` transcripts | Verified: clock arithmetic `(11+3)%12→2`, `x%10→3`/`x%100→23`, all relational-operator outputs (with `x=5, y=7`), `42 and True→True`, `countdown(3)`, `print_n_times('Spam', 4)`, `int('what?')` error message (correct this time, unlike ch04's), the `IndentationError` and `math domain error` tracebacks (both accurate, including the `9 // 10 → 0` subtlety). | — |
| ✅ | Exercise 3 answer (in `<details>`) | `recurse(3, 0)` → `6` and the stack diagram values (`s = 0, 3, 5, 6`) verified. | — |
| ✅ | `ex02_is_triangle.py` doctests | Achievable (verified with reference solution): the degenerate case `(1,2,3) → Yes` matches the docstring's definition. | — |
| ✅ | Demos/scaffolds | `countdown.py`, `draw_tree.py` compile and match the reading; `ex01` correctly has no doctest (time-dependent, documented); `ex05`/`ex06` are visual per convention. | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 5 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | reading, 7 bare ` ``` ` fences (lines ~358, 372, 399, 486, 508, 617, 623) | Stack diagrams and tracebacks are console/text content → ` ```text `. (Largest bare-fence count in the book so far; ch04 and ch05 have the same issue.) | Tag all as `text`. |
| 🔵 | reading, "Boolean Expressions", "Nested Conditionals" | Title Case headings; every other heading in the book is Sentence case. | "Boolean expressions", "Nested conditionals". |
| 🔵 | reading, several ` -- ` dashes | Same dash-style inconsistency as ch04. | Standardize on `—`. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, "Integer division and modulus" (whole section) | **Near-verbatim duplication of ch04's "Floor division and modulus":** same 105-minute movie example, same subtraction alternative, same `x % 10`/`x % 100` digit extraction. The chapter intro promises "a review of the modulus operator (from Chapter 4)" — a review, not a reprint. | Condense to ~5 lines: one sentence recalling `//` and `%`, the clock-arithmetic example (which is new and is the actual setup for Exercise 1), and a pointer to Chapter 4. Keep the clock example — it's the only new material and it motivates the exercise. |
| 🟡 | reading, "Keyboard input" (whole section) | **Near-verbatim duplication of ch04's "The input function":** same `input()` mechanics, same "What are you waiting for?" and "Arthur, King of the Britons!" transcripts. Only the airspeed-swallow prompt is new. | Condense to 2–3 sentences + the airspeed-swallow example (new, and thematically fun), with a pointer to Chapter 4 for the mechanics. |
| 💡 | reading, "Infinite recursion" | Good section. The "(traceback truncated for brevity)" note is a nice touch. No change. | — |
| 💡 | Exercise 3 `<details>` answer | The collapsible in-reading answer is the only one in the book. It works in both VS Code preview and GitHub. If you like it, consider the pattern for other paper exercises (e.g., ch04's stack-diagram-style questions); if not, no action. | Author preference. |
| 💡 | Exercise 4 (fractal tree) | The reading inlines the `draw` function *and* `draw_tree.py` contains it plus positioning code. A learner could confuse the two versions. One sentence: "the script positions the turtle before calling `draw(100)`; the function itself is identical to the one above." | Optional. |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `draw_tree.py` is a good `examples/` candidate (recursive fractal, visually rewarding, tunable parameters). `countdown.py` is too trivial to warrant a directory. | Note recorded for the global decision. |

## Verified clean

- All transcripts and tracebacks verified (see A.1).
- Exercise numbering 1–6 matches the instructions file 1:1 (pre-pass).
- Scaffolds ex01/ex02/ex05/ex06 present; ex03 (paper) and ex04 (run the demo)
  correctly scaffold-free.
- All links resolve; `draw_tree.py` and `countdown.py` referenced correctly.
- Glossary complete; cross-references to ch04/ch05 use repo numbering.

## Open questions

1. **Duplication condensation (C.1, C.2):** condense both review sections as
   suggested? This is the biggest readability win in this chapter.
2. **`<details>` answer pattern:** keep as a one-off, or adopt for other paper
   exercises book-wide?
