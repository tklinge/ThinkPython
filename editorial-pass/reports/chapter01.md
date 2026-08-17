# Chapter 1 Report — Setup

**Status: ✅ resolved (2026-08-17).** All findings fixed except the
next-chapter link (pending author decision on the global navigation question).
Keybinding kept as-is per author's fresh-install verification. Attribution
policy generalized to all chapters (see EDITORIAL_PASS.md Decisions Log).

**Files:** `chapter01/reading-01-setup.md` (95 lines), `chapter01/test_setup.py`,
`.github/instructions/chapter01.instructions.md`

## Summary

Small chapter, in good shape. No blockers. Main issues are a factual mismatch
between the reading and `.vscode/extensions.json`, a learning-outcome claim in
the instructions that the reading never delivers on, and a few minor wording
nits. Effort to fix: low (~30 min).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, Step 2 ("The recommended extensions include: … GitHub Copilot for AI assistance") vs `.vscode/extensions.json` | The reading claims the workspace recommends the GitHub Copilot extension, but `extensions.json` lists only `ms-python.python` and `ms-python.vscode-pylance`. A learner following Step 2 will not get the Copilot recommendation the text promises. | Either add the Copilot extension ID to `extensions.json` or reword Step 2 to say Copilot is installed separately in Step 3. |
| 🟡 | reading, Step 6: "press `Ctrl + Alt + I`" | This keybinding appears outdated — current VS Code defaults open Copilot Chat with `Ctrl + I` (`Cmd + I` on macOS). Also no macOS variant is given anywhere in the chapter despite Step 1 covering macOS/Linux installs. | Verify against a current VS Code build; update to the current default and add the macOS key. |
| 🔵 | `.vscode/extensions.json` | Trailing comma after the last array element — invalid in strict JSON (VS Code happens to tolerate it). | Remove the trailing comma. |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔵 | reading, line 50 | "Github Copilot" (×2) — inconsistent with "GitHub Copilot" used everywhere else in the repo. | Fix capitalization. |
| 🔵 | reading, Step 6 item 1 | "Reopen the test script" — the script was never closed in Step 5; "With the test script still open" reads better. | Minor reword. |
| ✅ | — | No exercises in this chapter, so no scaffold/instruction mapping to check. Attribution footer matches the standard form. All links resolve. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | instructions, Learning Outcomes vs reading | The instructions promise the learner will be able to "Run Python in the VS Code integrated terminal and REPL," and the "How to Answer Questions" section references `python --version` in the terminal — but the reading **never shows the terminal, the REPL, or a version check at all**. A learner who finishes the reading cannot do what the instructions claim. | Either add a short "Step: Open the integrated terminal and check your Python version" section to the reading (with a `text` transcript of `python3 --version`), or soften the instructions' outcomes. Adding the section is the better fix — it's the one genuinely missing setup skill. |
| 💡 | reading, Summary Checklist | Checklist covers install/sign-in but not the two *verification* steps (turtle window appeared; Copilot answered). | Add: "Ran `test_setup.py` and saw the turtle window" and "Asked Copilot a question and got an answer." |
| 💡 | reading, end of chapter | **Author's open question 1 (next-chapter links):** natural first place for a "Next: [Chapter 2: Programming as a Way of Thinking](../chapter02/reading-02-programming-as-a-way-of-thinking.md)" pointer. | Decide globally in front-matter pass; apply uniformly. |
| 💡 | reading, Step 5 | The turtle test is the chapter's only "did it work?" moment for Python, but a headless/remote learner (common with students) will be stuck with no diagnostic path in the text. The instructions mention this pitfall, but the reading doesn't. | One sentence in Step 5: if no window appears, you may be on a machine without a graphical display — the terminal check (see new step) still confirms Python works. |
| — | `test_setup.py` | Reviewed: correct, annotated, runs as a visual script; no doctests needed. No changes suggested. (Optional nicety: `window.exitonclick()` so the window stays open until clicked — but the reading already says "close the window when done," so current behavior is fine.) |

## Verified clean

- `test_setup.py` compiles and imports; logic is correct (square, 4× forward/right).
- All 18 links in the reading resolve (verified in pre-pass sweep).
- Attribution footer present and matches the standard form used in all other chapters.
- No `>>>` in `python` fences; no Jupyter/`data/` artifacts.
- Instructions file: Socratic style intact, `applyTo` correct, no `File:` refs to check.

## Open questions

1. **Attribution for a wholly new chapter:** ch01 is not derived from the book, yet its footer says "Original copyright: Copyright 2024 Allen B. Downey." Is that intentional (uniform footer policy) or should ch01's footer drop the original-copyright line and credit only the adaptation + MIT code? If the answer is "uniform footer," no action — but worth a conscious decision before publishing.
2. **Copilot keybinding:** do you want me to verify the current VS Code default during the fix pass, or will you confirm it?
3. **Terminal/REPL gap (C.1):** add the missing terminal section to the reading, or adjust the instructions? I recommend adding the section.
