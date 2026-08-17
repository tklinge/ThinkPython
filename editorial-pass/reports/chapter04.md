# Chapter 4 Report — Functions

**Files:** `chapter04/reading-04-functions.md` (701 lines),
`chapter04/demo_functions.py`, 6 scaffold files in `chapter04/exercises/`,
`.github/instructions/chapter04.instructions.md`

## Summary

Largest exercise load so far (9 exercises, 6 scaffolds). One genuine
spec bug: the `print_right` doctest encodes column 44 while the exercise
text and instructions both say column 40 — a correct implementation of the
stated spec fails the doctest. Also a wrong `ValueError` message in a
transcript, and a sequencing wrinkle in `ex09` (returns a tuple before
tuples are taught). Instructions file maps 1:1 to the reading (good).
Effort to fix: low–medium (~1 h).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | `exercises/ex01_print_right.py` doctest | Exercise text and the instructions both say "last letter is in **column 40**", but the doctest expects the last letter in **column 44** (39 spaces + `Monty`; 36 spaces + `Python's`). Verified by counting and by running a column-40 reference solution against the doctest — it fails. A learner who correctly implements the stated spec will be told they're wrong. | Regenerate the doctest for column 40 (35 spaces + `Monty`; 32 spaces + `Python's`). Column 40 is the classic spec and matches both prose locations. |
| 🟡 | reading, "Type conversion functions": `>>> int('Hello')` → `ValueError: invalid literal for int(): Hello` | Actual message is `ValueError: invalid literal for int() with base 10: 'Hello'` (verified). The transcript is missing "with base 10" and the quotes. The second example (`int(num)` with "I need to think about that") also omits the `: 'I need to think about that'` tail. | Reproduce the exact messages. Exact error text matters here because Exercise 1 (ch03) and this chapter train learners to *read* error messages. |
| ✅ | All other `>>>` transcripts | Verified: `int('32')→32`, `int(3.99999)→3`, `int(-2.3)→-2`, `float(32)→32.0`, `str(32)→'32'`, `math.sqrt(5)→2.2360679774997898`, `result = print('Bing')`/`None`, `type(None)`, `minutes/60→1.75`, `105//60→1`, `105%60→45`, input() transcripts. All correct. | — |
| ✅ | Scaffold doctests (ex02–ex04, ex06, ex09) | Achievability verified with throwaway reference solutions in `/tmp`: `triangle`, `rectangle`, `bottle_verse` (incl. n=1 singular/zero forms), `compute_change`, `compute_elapsed` all pass. (ex01 fails only due to the column bug above.) | — |
| ✅ | `demo_functions.py` | Compiles, runs, covers the advertised concepts; `input()` guarded against EOF. | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 3 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | reading, line 286 (traceback block) and other bare ` ``` ` fences | Convention requires language tags; a traceback is console output → ` ```text `. (Bare fences also found in ch05–06; will flag there.) | Tag as `text`. |
| 🔵 | reading, lines 7, 27, 272, 595 | Mixed dash styles: ` -- ` / `---` here vs. the `—` em-dash used throughout the rest of the repo. | Standardize on `—`. |
| 🔵 | instructions, "Solution awareness" | Claims "`demo_functions.py` contains solutions to exercises" — it doesn't; it contains concept demos (`greet`, `square`, `spam_song`, …) with no exercise solutions. | Reword: "contains worked examples of the chapter's concepts, not exercise solutions." |
| 🔵 | instructions, Anti-Spoiler Policy | "The exercise flow below has 10 exercises mapped to the reading" — actually 5 VA + 9 numbered = 14 items. | Fix the count or drop it. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | `exercises/ex09_elapsed_time.py` | Signature returns `tuple[int, int]` and the doctest expects `(1, 15)` — but tuples are not taught until chapter 12, and neither the scaffold docstring nor the reading's exercise note hints at *how* to return two values. First tuple encounter in the book is a return-type spec. | Options: (a) add one sentence to the reading's Exercise 9 note: "To return two values at once, put them in a tuple: `return (minutes, seconds)` — you'll learn more about tuples in Chapter 12"; or (b) change the spec to a printing function. I recommend (a) — returning tuples is good practice and the one-liner defuses the surprise. |
| 💡 | reading, "Fruitful and void functions": `x = math.cos(radians)` | `radians` is an undefined name in context (inherited from the book). A beginner pasting this gets a `NameError`. | One parenthetical: "(assuming `radians` is a variable you defined earlier)". |
| 💡 | `exercises/ex06_change_dispensing.py` | Docstring says "Write a program… a. Ask the user for the change amount," but the scaffold only provides `compute_change(cents)`; the input part is untested and has no stub. The instructions file covers it, but a learner working file-first has nowhere to put the `input()` code. | Optional: add a small `# YOUR CODE HERE: add input() calls in a main section` marker, or reword the docstring to make `compute_change` the deliverable and the input part optional. |
| 💡 | reading, "Repetition" | `print_n_verses` uses `i` without using it, with the note "there has to be a variable name in the header anyway." Good moment to introduce `_` as the conventional throwaway name (foreshadows `chaos.py`'s `for _`). One sentence. | Optional. |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_functions.py` is the strongest `examples/` candidate so far: it's long, runnable, and already structured as concept demos with a `__main__` block. If you go this route, ch04's would become e.g. `examples/function_basics.py` + `examples/type_conversion.py`. | Decide globally; per-chapter note recorded. |

## Verified clean

- Instructions file maps 1:1 to the reading's 9 exercises plus the book's 5
  "VA exercises" (all present in the reading? — **no**: see note below).
- All 6 scaffold files compile; doctest runner present in each; no solution
  code leaked into scaffolds.
- All links resolve (pre-pass sweep).
- Stack diagram image present (`images/stack-diagram.png`).
- Glossary consistent with body text.

**Note on VA exercises:** the instructions file includes "VA 1–5" (virtual
assistant exercises from the book's original). The reading does **not**
contain a VA-exercises section — the instructions reference "the reading's
Tracebacks section" and "the pointer in the reading's Stack diagrams section,"
both of which exist, so the VA exercises are self-contained. This is fine,
but the reading never mentions them; a learner who doesn't use the agent
misses them. Consider whether that's intended (agent-only exercises).

## Open questions

1. **ex01 column bug:** fix doctest to column 40 (my recommendation) or change
   the prose to 44?
2. **ex09 tuple:** one-line tuple hint in the reading (recommended) or change
   the spec to printing?
3. **VA exercises:** intended as agent-only? If so, no change; if they should
   be visible in the reading, that's a content addition.
