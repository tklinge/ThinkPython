# Chapter 3 Report — Variables and Statements

**Files:** `chapter03/reading-03-variables-and-statements.md` (450 lines),
`chapter03/demo_print.py`, `chapter03/demo_input.py`,
`.github/instructions/chapter03.instructions.md`

## Summary

The reading itself is in good shape, with one incorrect transcript value
(`len(message)`). But the **instructions file's exercise set is wholly
drifted from the reading** — it coaches the original book's exercises
(Fahrenheit converter, distance conversion, compound interest) while the
reading's exercises are entirely different. A learner following the agent's
"Chapter 3 exercise mode" would be guided through exercises that don't exist
in the text. This is the most serious finding so far. Effort to fix: medium
(~1–2 h, mostly rewriting the instructions' exercise set).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | reading, "Variables" section: `>>> len(message)` → `38` | `'And now for something completely different'` has length **42**, not 38 (verified by execution). A learner who types this gets 42 and loses trust in the transcript. | Change `38` to `42`. |
| ✅ | All other `>>>` transcripts | Verified by execution: `2 * pi`, `round(pi)→3`, `19 + n + round(math.pi) * 2 → 42`, the multi-line "only last value displayed" block, `print` comma/space behavior, `int('101')→101`, `int('101', 2)→5`, `round(math.pi, 3)→3.142`, `1 + 3 / 2 → 2.5`, all three `SyntaxError` examples, all three `TypeError` examples. All correct. | — |
| ✅ | Keyword list | All 35 CPython keywords present, none spurious (verified against `keyword.kwlist`). | — |
| ✅ | `demo_print.py`, `demo_input.py` | Both compile and behave as the exercises describe (bare expression invisible in script mode; `input()` string concatenation bug). | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, "State diagrams" — ` ```mermaid ` block | VS Code's built-in Markdown preview **does not render mermaid**. The chapter's own tip ("be sure you are viewing the chapter in 'Open as Preview' mode") doesn't fix it — the learner will see raw mermaid source in preview. This is the only mermaid block in the repo; every other chapter uses static SVGs (the stated convention). | Two options: (a) replace with a static SVG like the other chapters (consistent, more work), or (b) add the "Markdown Preview Mermaid Support" extension to `.vscode/extensions.json` and keep the mermaid (less work, one more dependency, and GitHub README rendering of the repo would also work). Needs author call. |
| 🟡 | reading, line 100: bare ` ``` ` fence around the keyword list | Convention requires a language tag (`text`). (Same issue appears in ch04–06 — will flag in those passes.) | Use ` ```text `. |
| 🟡 | reading, Attribution footer | Missing the book-chapter reference per the Decisions Log. | "Adapted from Chapter 2 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | instructions, "Solution awareness" | Says "No demo scripts with hidden solutions in this chapter. Exercises are REPL-based," but exercises 3 and 4 are built around `demo_print.py` and `demo_input.py`. | Reword when the exercise set is rebuilt (see C.1). |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | instructions, "Exercise Set" (all four exercises) | **Wholly drifted from the reading.** Instructions coach: (1) Fahrenheit→Celsius converter, (2) distance conversion, (3) compound interest, (4) variable-naming experiments — these are the *original book's* Chapter 2 exercises. The reading's actual exercises are: (1) assignment/variable experiments, (2) expression/type/conversion checks, (3) script mode & `print` with `demo_print.py`, (4) `input` types & bug fix with `demo_input.py`. The pre-pass count check passed (both sides have 4 exercises) but the content is 0% aligned. The reading even says "The full guided exercise flow is hosted in the chapter instructions" — which is currently false. | Rebuild the instructions' Exercise Set to map 1:1 to the reading's four exercises, with `File:` refs for the two demo-based ones, in the same Socratic sub-prompt style used in ch01/ch02. |
| 💡 | reading, "The print function" | The "only the last value is displayed" behavior is demonstrated but never *named* — a learner pasting multi-line code will be confused. One sentence ("this happens when you paste several lines at once; typing one line at a time shows each result") would prevent a common "is my REPL broken?" moment. | Optional one-sentence addition. |
| 💡 | reading, "Comments" | Good section. The `v = 8 # velocity in miles per hour` example is from the book and works well. No change suggested. | — |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_print.py`/`demo_input.py` are intentionally tiny bug-carriers for exercises — not good `examples/` candidates. No change recommended for ch03. | — |

## Verified clean

- All REPL transcripts verified by execution (see A.2–A.4).
- Both demo scripts compile and match their exercise descriptions.
- All links resolve; exercise numbering sequential (1–4) in the reading.
- Code fences: all `>>>` blocks use `text` fencing (one bare non-REPL fence noted in B.2).
- Glossary complete and consistent with the body text.
- Debugging section properly teaches syntax/runtime/semantic errors — note this
  confirms the ch02 report's finding that the error-kinds content lives here,
  so ch02's outcome over-promise should be fixed by *softening ch02*, not by
  duplicating this section.

## Open questions

1. **Instructions rebuild (C.1):** I can draft the rebuilt Exercise Set for your
   review in the fix pass — confirm that's the direction.
2. **Mermaid (B.1):** static SVG (consistency) vs. adding the mermaid preview
   extension (simplicity)? This also sets a precedent for any future diagrams.
3. **ch02 cross-reference:** given this section exists in ch03, do you agree
   ch02's fix is to remove the syntax/runtime outcome rather than add a
   duplicated paragraph? (I recommend removal + a pointer like "you'll meet
   the three error kinds in Chapter 3.")
