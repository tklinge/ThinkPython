# Chapter 7 Report — Return Values

**Files:** `chapter07/reading-07-return-values.md` (822 lines),
`chapter07/demo_return_values.py`, 5 scaffold files in `chapter07/exercises/`,
`.github/instructions/chapter07.instructions.md`

## Summary

The weakest chapter so far, technically. Four transcripts contain **wrong
numbers** — the `radius`/`circle_area` values don't match what Python
actually produces, the combined-expression result is off by a factor that
no floating-point error explains (94.5 vs 63.0), and the `factorial(3)`
debug-output transcript is reversed (indentation grows with depth in the
text, shrinks in reality). Also: the whole chapter uses a two-fence
code-then-output style unlike the rest of the book, the only LaTeX math in
the repo (which VS Code preview can't render), and a `repeat` function
annotated `-> str` that returns `None`. Effort to fix: medium (~2 h).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | reading, "Some functions have return values": `math.sqrt(42 / math.pi)` → `3.655123141190109` | Actual value is `3.656366395715726` (verified). This wrong value propagates: `circle_area(radius)` is shown as `41.99999999999999` (actual `42.00000000000001`), and `a` is shown as `41.99999999999999`. | Re-run the transcript and use the real values. (The float artifacts are fine to keep — they're honest — but they must be the *actual* artifacts.) |
| 🔴 | reading: `circle_area(radius) + 2 * circle_area(radius / 2)` → `94.49999999999999` | Actual value is `63.000000000000014` (verified; mathematically it must be 63: 42 + 2·10.5). 94.5 is not a float-rounding variant of anything here. | Use `63.000000000000014` (or restructure the example). |
| 🔴 | reading, "Debugging": `factorial(3)` print-scaffolding output | The transcript shows indentation *increasing* with depth (`factorial 3` at 3 spaces, `factorial 0` at 9). The actual output is the reverse — `space = ' ' * (4 * n)` means `factorial 3` is the *most* indented (verified by running the exact code). A learner reproducing the example will see "wrong" output. | Replace with the real output (13/9/5/1-space pattern). |
| 🟡 | reading, "And some have None": `def repeat(word: str, n: int) -> str:` | The annotation says `-> str` but the function has no `return` — it returns `None`. This is the chapter on return values teaching a wrong annotation, and it contradicts ch04's `repeat` (`-> None`). | Change to `-> None` (the point of the section is precisely that it returns None). |
| ✅ | Other transcripts | Verified: `absolute_value_wrong(0)` → None behavior, `is_divisible` outputs, `isinstance` outputs, `factorial('crunchy frog')`/`factorial(-2)` messages, `RecursionError` for `factorial(1.5)` and `ackermann(5,5)` (accurate as elided), `repeat_string` output. | — |
| ✅ | Scaffold doctests (all 5) | Achievability verified: `hypot`, `is_between`, `ackermann` (A(3,2)=29, A(3,3)=61, A(3,4)=125 — correct for the book's A(m−1,1) variant), `is_power` (incl. the `is_power(1, 17) → True` tricky base case), `gcd`. | — |
| 🔵 | `demo_return_values.py` | `factorial` carries a `# type: ignore[return-value]` comment — a tooling artifact that will confuse beginners and that the reading never explains. | Remove the comment (the `int | None` annotation plus the `return None` branches are consistent enough for a demo; or drop the annotation to plain `int` and keep the validation). |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, whole chapter (26 `text` fences, 0 with `>>>`) | Every example uses a **two-fence style**: a `python` fence for the code, then a separate `text` fence for the output. Every other chapter uses single `text` fences with `>>>` prompts combining input and output. A reader moving between chapters sees two different transcript conventions. | Convert to the book-standard `>>>` single-fence style (also fixes the A.1–A.3 values in one pass). |
| 🟡 | reading, 7 `$$` LaTeX blocks + inline `$...$` (distance formula, factorial, fibonacci, Ackermann cases) | **The only LaTeX in the repo.** VS Code's built-in Markdown preview does not render `$$` — learners see raw LaTeX source. Same class of problem as ch03's mermaid. | Options: (a) add the "Markdown Math" extension to `.vscode/extensions.json` (keeps the pretty math; GitHub repo rendering also supports MathJax); (b) convert to plain-text/Unicode formulas (consistent with the rest of the book, which has no math notation). Needs author call — pairs with the ch03 mermaid decision. |
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 6 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | instructions, line 22 vs line 36 | **Self-contradiction:** "Solution awareness" says the demo "does not contain solutions to the chapter's exercises," but "Environment Defaults" says "Reference `demo_functions.py`… for helper functions and **and exercise solutions**" (also wrong filename — it's `demo_return_values.py`). | Fix line 36 to match line 22 and the correct filename. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 💡 | reading, "Leap of faith" | Excellent section, faithful to the book. No change. | — |
| 💡 | reading, "Checking types" | The `int | None` return annotation is introduced without explanation (modern union syntax first appears here). One sentence noting the `|` union syntax would help. | Optional. |
| 💡 | reading, Debugging section | Ends with an inline VA exercise ("ask your coding assistant to debug the return-value functions…") — consistent with the ch05/ch06 in-reading VA style; supports making that the global policy (vs ch04's agent-only VA exercises). | Global decision. |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_return_values.py` is a modest candidate (runnable, but mostly console output). Not a strong case. | Note recorded. |

## Verified clean

- All 5 scaffolds compile; doctests achievable (see A.6); no solution leakage.
- Exercise numbering 1–5 matches instructions 1:1 (pre-pass).
- Stack diagram image present (`images/stack-diagram.svg`).
- Cross-references to ch04/ch06 use repo numbering and resolve.
- Glossary complete and consistent.

## Open questions

1. **Wrong values (A.1–A.3):** will be fixed by re-running the transcripts —
   confirm the chapter should be converted to the standard `>>>` single-fence
   style at the same time (I recommend yes).
2. **LaTeX (B.2):** Markdown Math extension vs. plain-text formulas? (Pairs
   with the ch03 mermaid decision — both are "diagram/math rendering in VS
   Code preview" calls.)
3. **`repeat` annotation (A.4):** `-> None` (recommended)?
