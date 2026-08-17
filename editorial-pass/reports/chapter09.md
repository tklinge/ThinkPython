# Chapter 9 Report — Strings and Regular Expressions

**Files:** `chapter09/reading-09-strings-and-regular-expressions.md` (887 lines),
`chapter09/demo_strings_re.py`, data files `pg345.txt`, `pg1184.txt`,
`words.txt`, 4 scaffold files in `chapter09/exercises/`,
`.github/instructions/chapter09.instructions.md`

## Summary

One big problem: **the reading's Dracula transcripts were generated against a
different `pg345.txt` than the one bundled in the repo.** The reading
quotes the retired "GNUT" (country text) edition of the Gutenberg file;
the repo bundles the current Project Gutenberg edition. Roughly ten
transcript values and quoted lines are therefore wrong for the file the
learner actually has — a follow-along chapter where every mismatch erodes
trust. The Monte Cristo data (`pg1184.txt`) verifies exactly. The string
basics half of the chapter is clean. Effort to fix: medium (~2–3 h of
re-running transcripts).

## A. Technical accuracy

| Sev | Location | Issue (reading value → actual value from bundled file) | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | "Writing files": special-lines output | Reading shows `*** Dracula, by Bram Stoker [This is a country text, or GNUT]` / `*** This file is a text version of…` → actual: `*** START OF THE PROJECT GUTENBERG EBOOK DRACULA ***` / `*** END OF THE PROJECT GUTENBERG EBOOK DRACULA ***` | Re-run against bundled `pg345.txt` and update. |
| 🔴 | "Writing files": `line` after first `break` | Reading: `'*** Dracula, by Bram Stoker [This is a country text, or GNUT]\n'` → actual: `'*** START OF THE PROJECT GUTENBERG EBOOK DRACULA ***\n'` | Same. |
| 🔴 | "Writing files": `line` after second `break` | Reading: `'*** END OF THE PROJECT GUTENBERG EBOOK DRACULA\n'` → actual has trailing ` ***`: `'*** END OF THE PROJECT GUTENBERG EBOOK DRACULA ***\n'` | Same. |
| 🔴 | "Writing files": cleaned-file first lines | Reading: `DRACULA / BY / BRAM STOKER` → actual (after strip, leading spaces kept): `                                DRACULA` / `                                  _by_` / `                              Bram Stoker` (note the Gutenberg italic-underscore markup `_by_`) | Same. |
| 🔴 | "Find and replace": cleaned file line count `2330` | Actual: **15,475** lines | Same. |
| 🔴 | "Find and replace": `Jonathan` total `214` | Actual: **200** (the 199 *lines* value is correct) | Same. |
| 🔴 | "Regular expressions": `count_matches('Mina|Murray')` `232` | Actual: **229** | Same. |
| 🔴 | `find_first('Harker').string` | Reading: `'  3rd May, 1893.\n'` → actual: `'CHAPTER I. Jonathan Harker's Journal\n'` | Same. |
| 🔴 | `find_first('^Dracula').string` | Reading: `'Dracula\n'` → actual: `'Dracula, jumping to his feet, said:--\n'` | Same. |
| 🔴 | `find_first('Harker$').string` | Reading: `'  Harker\n'` → actual: `'by five o'clock, we must start off; for it won't do to leave Mrs. Harker\n'` | Same. |
| 🔴 | `find_first('cent(er|re)').string` and `find_first('colou?r').string` (and the `re.sub` output built from the latter) | Reading quotes the GNUT-edition lines; actual first matches: `'horseshoe of the Carpathians, as if it were the centre of some sort of\n'` and `'undergarment with long double apron, front, and back, of coloured stuff\n'`. The *narrative* (British spellings confirmed) still holds with the new lines. | Same. |
| ✅ | Monte Cristo data (`pg1184.txt`) | Verified: case-sensitive whole-word count = **223**, case-insensitive = **226** — exactly as the reading and the `ex05` doctest/docstring claim. | — |
| ✅ | String-basics transcripts | Indexing/slicing/immutability/comparison/methods examples all correct; `re.search` repr `<re.Match object; span=(5, 12), match='Dracula'>` verified. | — |
| ✅ | Scaffold doctests | `ex03`/`ex04` Wordle doctests verified achievable against the stated clues (incl. `emmet`/`emote`/`begum`/`enzym` edge cases); `ex05` verified above; `ex02` correctly has no doctests (file-dependent). | — |
| 🔵 | `demo_strings_re.py` | Contains **working solutions** to the Wordle exercises (`check_word`, `check_word2`) — the instructions file correctly flags this ("contains solutions to exercises. Do NOT provide these directly"), but AGENTS.md's convention is that demos don't carry exercise solutions. | Decide: keep (with the instructions warning, as-is) or move the Wordle solutions out of the demo. If kept, consider an in-file comment marking the exercise-solution functions. |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, whole chapter | Third consecutive chapter using the **two-fence transcript style** (code in `python` fence, output in separate `text` fence, no `>>>`). | Batch-convert with ch07/ch08 (pending decision). |
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 8 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | `exercises/ex03`, `ex04` | Helper markers: "# Working helper from the previous chapter — included so you can build on it." — a **fourth** marker variant. | Standardize book-wide (pending decision). |
| 🔵 | reading, "Debugging" | The `head`/`tail` terminal section is good (bash fences correct). The note about `head`/`tail` not being on all OSes is a nice touch. | — |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 💡 | "Writing files" | The manual reader/writer/clean loop is the right amount of machinery for a first file-writing experience. After the transcript fix, consider adding one sentence explaining *why* the file must be reopened ("reader keeps its position at the end"). The reading does say this — good. | No change beyond the data fix. |
| 💡 | Exercise 1 | VA-only exercise in the reading (regex exploration) — consistent with the in-reading VA policy emerging in ch05–09. | Global decision. |
| 💡 | Wordle exercises | Excellent; the instructions file even knows the answer space ("two of them" left after TOTEM). Verified the doctest cases are consistent with the clues. | — |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_strings_re.py` is a modest candidate; the Wordle-solution issue (A.5) interacts with this decision. | Note recorded. |

## Verified clean

- All string-basics transcripts correct (see A.3).
- `pg1184.txt` data verified exactly (223/226).
- `words.txt` present and chapter-local; Wordle test loop in reading works with it.
- Exercise numbering 1–5 matches instructions 1:1 (pre-pass).
- Slice diagram image present; all links resolve.
- Glossary complete; cross-reference to ch02 uses repo numbering.
- `bash` fences for `head`/`tail` correctly fenced.

## Open questions

1. **Data fix approach:** re-run all Dracula transcripts against the bundled
   file and update the reading (the only viable option — the GNUT file is no
   longer on Gutenberg). Confirm, and note this is the largest single fix in
   the pass so far.
2. **Wordle solutions in the demo (A.5):** keep with the instructions warning,
   or move them out of `demo_strings_re.py`?
3. **Two-fence style:** now 3 chapters (07, 08, 09) — confirm the batch
   conversion to `>>>` single-fence style?
