# Chapter 2 Report — Programming as a Way of Thinking

**Files:** `chapter02/reading-02-programming-as-a-way-of-thinking.md` (398 lines),
`chapter02/chaos.py`, `.github/instructions/chapter02.instructions.md`

## Summary

Solid chapter; every REPL transcript I spot-checked is correct. Two real
problems: the reading references `for i in range(10):` but `chaos.py` uses
`for _ in range(10):`, and the instructions promise learning outcomes
(modulus, syntax-vs-runtime error distinction) the reading never teaches.
Plus the footer needs the book-chapter reference per the Decisions Log.
Effort to fix: low (~30 min).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, Exercise 3 prompt 3: "What role do these pieces play: `input(...)`, `float(...)`, `for i in range(10):`, and `x = ...`?" | `chaos.py` line 14 uses `for _ in range(10):` — there is no `i` in the program. A learner searching for `for i` won't find it and may conclude they're looking at the wrong file. | Change the prompt to `for _ in range(10):` and (better) add a half-sentence noting `_` is a conventional name for a loop variable you don't use. |
| ✅ | All `>>>` transcripts | Spot-checked and verified: `round(42.4)→42`, `round(42.6)→43`, `7 ^ 2→5`, `1,000,000→(1, 0, 0)`, `1_000_000→1000000`, string concat/repeat/`len`, `int('126')/3→42.0`, `84/2→42.0`, `85//2→42`, `6+6**2→42`, `(12+5)*6→102`, `abs` repr, `type()` reprs, quote-style in REPL output for `"it's a small "`. All correct. | — |
| ✅ | `chaos.py` | Compiles; logic correct (logistic map, 3.9x(1−x)); attribution header credits John Zelle. | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, Attribution footer | Lacks the book-chapter reference required by the Decisions Log policy. | Replace "Original copyright: Copyright 2024 Allen B. Downey" with the approved phrasing: "Adapted from Chapter 1 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | `chaos.py` vs `chapter01/test_setup.py` | `chaos.py` calls `main()` at module level; `test_setup.py` uses an `if __name__ == "__main__":` guard. Inconsistent pattern for the two "complete program" exemplars. | Minor: either is fine for beginners, but consider using the guard in both (or neither). If the `examples/` restructure (author's open question 2) happens, standardize then. |
| 🔵 | reading, "REPL setup in VS Code" vs ch01 Step 5 | Ch01 (after the fix) now teaches opening the terminal and the REPL; ch02 re-teaches REPL opening in more detail. Acceptable as a refresher, but the ch02 section could open with "If you followed Chapter 1, you already have the REPL — here's a refresher." | Optional one-line tweak. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | instructions, Learning Outcomes: "Compare integer division (`//`), float division (`/`), and modulus (`%`)" | The reading never introduces `%`/modulus at all (verified: zero mentions). Modulus is first taught in chapter 04. The outcome over-promises. | Remove modulus from the ch02 outcomes (keep `//` vs `/`), or add a two-line `//` vs `%` example to the reading. I recommend removal — ch04 owns modulus. |
| 🟡 | instructions, Learning Outcomes: "Interpret Python error messages and distinguish syntax errors from runtime errors" | The reading's Debugging section is generic (computer-as-literal-assistant) and never names syntax vs runtime vs logic errors. Exercise 1 generates syntax errors, but nothing teaches the *vocabulary* for distinguishing error kinds. | Either add a short paragraph to the reading's Debugging section naming the three error kinds with one example each (the book's original has exactly this), or soften the outcome. I recommend adding the paragraph — it's the single most useful debugging concept for beginners and it's in the source material. |
| 💡 | reading, Exercise 2 (calculator) | The classic 42:42 pace problem is great, but the prompts jump from "how many seconds" to pace/speed without ever showing a worked example of multi-step arithmetic in the REPL. One worked example (e.g., seconds → pace) would lower the floor. | Optional: add a short worked example of `42 * 60 + 42` and a division chain, keeping the questions as-is. |
| 💡 | reading, "## Debugging" | Very short compared to the book's version (which walks through syntax, runtime, and logic errors with a worked example). Same root cause as the finding above. | Covered by the C.2 fix. |
| 💡 | `chaos.py` | The program is a wonderful first "complete program," but a learner running it sees numbers and no explanation of *why* they're chaotic. The reading's intro to Exercise 3 says "You are not expected to fully understand every line yet," which is good. | Optional: one sentence in the reading before Exercise 3 explaining the program computes a simple nonlinear function and nearby starting values diverge — framing the "chaos" payoff. |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `chaos.py` is interactive (`input()`) and short — it works fine as a flat file; no case for an `examples/` dir here. | No change recommended for ch02. |

## Verified clean

- All REPL transcripts verified by execution (see A.2).
- Code fences: all `>>>` blocks use `text` fencing; no `python` fence violations.
- All links resolve (pre-pass sweep).
- Exercises 1–3 numbered sequentially; instructions file maps 1:1 to the reading
  (including sub-prompts) except the `for i`/`for _` wording noted above.
- No scaffold files expected (all three exercises are REPL/exploration).
- Instructions file: Socratic style, anti-spoiler policy, and common pitfalls
  all consistent with the reading.

## Open questions

1. **Modulus (C.1):** remove from ch02 outcomes or add a brief `//` vs `%`
   example to the reading? (I recommend removal.)
2. **Error-kinds paragraph (C.2):** add the syntax/runtime/logic distinction to
   the reading's Debugging section? (I recommend yes — it's in the book's
   original and the outcome already promises it.)
3. **`chaos.py` guard style (B.2):** standardize `__main__` guards repo-wide,
   or defer to the `examples/` decision?
