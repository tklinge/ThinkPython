# Chapter 11 Report — Dictionaries

**Files:** `chapter11/reading-11-dictionaries.md` (789 lines),
`chapter11/demo_dictionaries.py`, `chapter11/words.txt`,
5 scaffold files in `chapter11/exercises/`,
`.github/instructions/chapter11.instructions.md`

## Summary

Good chapter overall — the palindrome data verifies exactly and all
scaffolds are achievable. But three transcripts are wrong, and the worst
is pedagogically significant: the **interlocking-words slice example
shows `schooled[0::2]` → `'soed'` and `schooled[1::2]` → `'chol'`**, when
the actual (and book-intended) results are `'shoe'` and `'cold'` — the
very words the example is built around. The `ex05` scaffold correctly
uses `'shoe'`/`'cold'` in its doctests, so the reading and its own
exercise contradict each other. Effort to fix: low (~45 min).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | "Exercise 5: Interlocking words" setup: `first = word[0:None:2]` → `'soed'`; `second = word[1::2]` → `'chol'` | Actual: `'schooled'[0::2]` = **`'shoe'`**, `'schooled'[1::2]` = **`'cold'`** (verified). The whole point of the example is that "schooled" splits into "shoe" + "cold" — the wrong outputs destroy the demonstration, and they contradict the `ex05` scaffold's doctests, which correctly use `'shoe'`/`'cold'`. | Change to `'shoe'` and `'cold'`. |
| 🔴 | "The in operator": `len(word_list)**2` → `12946431089` | Actual: `113783 ** 2` = **`12946571089`** (verified; the reading's value has transposed digits). | Fix the number. |
| 🔴 | "Lists and dictionaries": `d = {4: ['r', 'o', 'o', 's']}` displayed as `{4: ['r', 'o', 'u', 's']}` | Typo: the displayed dict has a `'u'` that isn't in the literal. A learner typing this will see `['r', 'o', 'o', 's']` and wonder. | Change the display to `{4: ['r', 'o', 'o', 's']}`. |
| 🟡 | "The in operator": `def too_slow() -> None:` and `def much_faster() -> None:` | Both functions `return count` but are annotated `-> None`. Wrong return annotations in a chapter that (via ch07) has been teaching annotations carefully. (Same class of adaptation-introduced error as ch07's `repeat -> str`.) | Annotate `-> int`. |
| ✅ | Palindrome data | Verified against `chapter11/words.txt`: 91 palindromes; first 10 = `['aa', 'aba', 'aga', 'aha', 'ala', 'alula', 'ama', 'ana', 'anna', 'ava']`; 7+ letter = `['deified', 'halalah', 'reifier', 'repaper', 'reviver', 'rotator', 'sememes']`. All exact. | — |
| ✅ | Other transcripts | `value_counts('brontosaurus')` counts exact; `counter.get('b', 0)`/`('c', 0)`; `value_counts('banana')` → `{'b': 1, 'a': 3, 'n': 2}`; `KeyError: 'three'`; `TypeError: unhashable type: 'list'`; `1 in numbers` → False vs `1 in numbers.values()` → True. All correct. | — |
| ✅ | Scaffold doctests (all 5) | Achievable: `value_counts_get` (insertion-order doctest correct), `has_duplicates` (incl. `'ambidextrously'` → False), `find_repeats`, `add_counters`, `is_interlocking` (incl. `'hello'` → `'hlo'`+`'el'`). | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, whole chapter | Fifth consecutive chapter using the **two-fence transcript style**. | Batch-convert (pending decision). |
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 10 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | reading, "Exercises" intro | An unnumbered VA prompt ("ask your coding assistant why dictionary keys must be hashable…") sits above the numbered Exercise 1. Inconsistent with other chapters where VA exercises are numbered or clearly labeled. | Either number it (shifting others) or label it "Warm-up (coding assistant):" for consistency. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 💡 | "The in operator" (list vs dict search) | The 10,000× speedup demonstration is the chapter's best moment. After fixing the squared-count number, consider showing the actual timing with `time.perf_counter()` in one line so learners can *see* the difference, not just be told. | Optional. |
| 💡 | "Memos" | The `known` dict is a module-level global — fine for the chapter, but one sentence noting that a "real" memoization would use `functools.lru_cache` (foreshadowing Chapter 19) would prevent bad-habit carryover. | Optional. |
| 💡 | "Debugging" | The four strategies (scale down, summaries/types, self-checks, format output) are excellent and book-faithful. No change. | — |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_dictionaries.py` is a modest candidate. | Note recorded. |

## Verified clean

- Palindrome data verified exactly (see A.5).
- All 5 scaffolds compile; doctests achievable; no solution leakage.
- Exercise numbering 1–5 matches instructions 1:1 (pre-pass).
- State diagram and call-graph images present; all links resolve.
- Glossary complete; cross-references to ch02/ch07 use repo numbering.
- `words.txt` chapter-local, bare-filename reference (convention ✓).

## Open questions

1. **Three transcript fixes (A.1–A.3):** confirm — all are simple value
   corrections against verified actuals.
2. **`-> None` on `too_slow`/`much_faster` (A.4):** change to `-> int` (recommended)?
