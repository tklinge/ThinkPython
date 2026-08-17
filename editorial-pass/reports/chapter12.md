# Chapter 12 Report — Tuples

**Files:** `chapter12/reading-12-tuples.md` (1005 lines),
`chapter12/demo_tuples.py`, `chapter12/words.txt`, `chapter12/pg345.txt`,
6 scaffold files in `chapter12/exercises/`,
`.github/instructions/chapter12.instructions.md`

## Summary

The longest reading in the book and in good shape. One wrong transcript
(`type(t1)` shown as the value instead of the type), the standing
two-fence style, and the footer. All seven scaffolds (including the bonus
reducible-words exercise) have achievable doctests — I verified the tricky
ones (Caesar cipher wrap-around, tie-break ordering, metathesis identity
case). Effort to fix: low (~20 min).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | "Tuples are like lists": `t1 = 'p',` then `type(t1)` → shown as `('p',)` | `type(t1)` returns **`<class 'tuple'>`** (verified) — the transcript shows the *value's* repr instead of the type's. The very next example (`t2 = ('p')` → `<class 'str'>`) is correct, which makes the wrong one more confusing by contrast. | Change the output to `<class 'tuple'>`. |
| ✅ | All other transcripts | Verified: single-element tuple repr, `tuple('lupin')`, slicing/concat/repeat, `sorted(t)` → list, `TypeError: 'tuple' object does not support item assignment`, `AttributeError: 'tuple' has no attribute 'remove'`, tuple-as-dict-key lookups, `ValueError: too many values to unpack (expected 2, got 3)`, `divmod` examples, `mean`/`trimmed_mean` (2.0 / 4.0 / 2.5), zip wins count (3), `letter_map['a'], letter_map['z']` → `(0, 25)`, enumerate, tuple comparisons, `value_counts('banana')` sorting pipeline, `invert_dict` result. All correct. | — |
| ✅ | Scaffold doctests (all 6 files) | Achievable — verified the non-obvious ones: `shift_word('cheer', 7) → 'jolly'` and `('melon', 16) → 'cubed'` (wrap-around correct); `most_frequent_letters('brontosaurus')` tie-break order matches stable insertion order; `word_distance("kitten", "mutton") → 3`; `is_metathesis('abc', 'abc') → False` (identity excluded — consistent with the docstring); `get_children('cat') → ['at', 'ct', 'ca']`; `is_reducible('sprite', …) → True`. | — |
| 🔵 | reading, `def min_max(t: list) -> tuple:` | Unparameterized `list`/`tuple` annotations — weaker than the book's stated full-annotation convention, though generics for arbitrary element types are out of scope here. | Optional: `list[object]` / `tuple[object, object]`, or leave (consistent with ch10's `pop_first`). |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, whole chapter | Sixth consecutive chapter using the **two-fence transcript style**. | Batch-convert (pending decision). |
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 11 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | reading, Exercise 6 credit | "Credit: This exercise is inspired by an example at http://puzzlers.org" — bare-URL credit is fine, but `http://` (not `https`) and unlinked. | Make it a proper markdown link with `https` if the site supports it; otherwise leave. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 💡 | Opening pronunciation note | "tuh-ple" vs "too-ple" — a genuinely useful touch for a self-directed learner who can't ask a human. Keep. | — |
| 💡 | Exercise 7 (bonus, reducible words) | Explicitly labeled "bonus… not in the book" with four staged hints and a Car Talk quote — excellent transparency and scaffolding. The memoization hint ties back to Chapter 11's memos nicely. Keep. | — |
| 💡 | Exercises intro | "You'll find that the assistant may not get everything right on the first try, giving you practice refining prompts" — good reinforcement of the ch10 accuracy-reminder theme. | — |
| 💡 | "Zip" section | The seven-game series example is clear; the "Sadly, the first team won only three games" line keeps the book's voice. No change. | — |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_tuples.py` is a modest candidate. | Note recorded. |

## Verified clean

- All transcripts verified except the one flagged (A.1).
- All 6 scaffolds compile; doctests achievable; no solution leakage.
- Exercise numbering 1–7 matches instructions 1:1 (pre-pass).
- `words.txt` and `pg345.txt` chapter-local; Exercise 3's `pg345.txt` reference resolves.
- Glossary complete.
- Cross-references to ch10/ch11 concepts (`value_counts`, anagrams) use repo numbering.

## Open questions

1. **`type(t1)` fix (A.1):** confirm — simple value correction.
2. **Two-fence style:** now 6 chapters (07–12) — batch conversion decision pending.
