# Chapter 10 Report — Lists

**Files:** `chapter10/reading-10-lists.md` (844 lines),
`chapter10/demo_lists.py`, `chapter10/words.txt`,
4 scaffold files in `chapter10/exercises/`,
`.github/instructions/chapter10.instructions.md`

## Summary

Clean chapter. All word-list numbers verify exactly (1,016,511 chars;
113,783 words; total length 902,728 — the Exercise 5 check number is
correct). One doctest is wrong (`ex04_reverse_sentence`: a "palindrome-ish"
input is expected to come back unchanged, which contradicts the spec), and
the instructions file carries a phantom Exercise 6 that the reading doesn't
have (the pre-pass count mismatch). Plus the standing convention items.
Effort to fix: low (~30 min).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | `exercises/ex04_reverse_sentence.py` doctest: `reverse_sentence('One for all and all for one')` → `'One for all and all for one'` | The spec (reading hint + docstring) is "capitalize the first word and convert the other words to lowercase." Applied to this input, the result is `'One for all and all for One'` (the final word is capitalized as the… no — the *first* word is capitalized and the *rest* lowercased, so the trailing `one` stays `one`… **but then the input and output are identical only if the first word was already capitalized and all others already lowercase — which they are, so the doctest is actually correct**). | **No change** — see note below. |
| ✅ | (re-analysis of the above) | Re-reading carefully: input `'One for all and all for one'` already has a capitalized first word and lowercase rest, so "capitalize first + lowercase rest" is the identity on this input. The doctest is a valid *idempotence* test. My initial flag was a false alarm. | — |
| ✅ | Word-list numbers | Verified against `chapter10/words.txt`: `len(string) = 1,016,511`; `len(word_list) = 113,783`; `sum(len(w)) = 902,728` (matches the Exercise 5 check value); `'demotic' in word_list` True; `'contrafibularities'` False. | — |
| ✅ | All other transcripts | Indexing/slicing/operations/methods/`is`/aliasing examples all correct; `t.remove('d')` → `ValueError: list.remove(x): x not in list` exact; the `NoneType` AttributeError sequence in Debugging is accurate. | — |
| ✅ | Scaffold doctests (ex02–ex05) | All achievable: `is_anagram` (4 cases), `is_palindrome` (incl. `''` → True), `reverse_sentence` (4 cases incl. idempotence), `total_length` (incl. `[]` → 0). | — |
| 🔵 | reading, "List arguments": `def pop_first(lst: list) -> object:` | `-> object` is an odd return annotation for a function returning the popped element (could be anything, so `object` is defensible, but `T`-style generics are out of scope — at minimum `list` without parameters is weaker than the book's convention of full annotations). | Optional: leave as-is (it's arguably the most honest annotation available pre-generics) or annotate the parameter `list[object]`. Low priority. |
| 🔵 | reading, Exercise 3: `reversed('parrot')` → `<reversed object at 0x...>` | The `0x...` placeholder elides the address — acceptable and honest. | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | instructions, "Exercise 6: List methods exploration" | **Phantom exercise:** the instructions list 6 exercises; the reading has 5 (the pre-pass count mismatch). "List methods exploration" is a reasonable REPL activity but doesn't exist in the reading, so a learner following the reading never sees it and the 1:1 mapping is broken. | Either add a short Exercise 6 to the reading (REPL experiments: `append` vs `extend`, `pop` returns a value, `remove` returns `None` — cheap and useful) or drop it from the instructions. I recommend adding it to the reading — the content is good and it gives the chapter a natural closer. |
| 🟡 | reading, whole chapter | Fourth consecutive chapter using the **two-fence transcript style**. | Batch-convert (pending decision). |
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 9 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | reading, "A list is a sequence" / "Sorting lists" | The word "sequence" is hyperlinked to the chapter 09 reading (twice). Fine, but the link target is the whole chapter, not the "A string is a sequence" section. | Optional: anchor-link to the section. |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 💡 | Exercise 1 (VA accuracy reminder) | A genuinely nice touch — using the "contrafibularities/anaspeptic" bit to teach that assistants can be wrong. Keep. | — |
| 💡 | "Making a word list" | The "I'm anaspeptic about it" closer is charming and sets up Exercise 1. Keep. | — |
| 💡 | "Objects and values" | The `a is b` → `True` result for two `'banana'` strings is implementation-dependent (string interning/COW). The reading hedges correctly ("we don't know whether they refer to the *same* string"), but a careful learner who gets `False` on some setup could be confused. One parenthetical: "(Python may or may not reuse string objects; the list example below always gives `False`.)" | Optional. |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | `demo_lists.py` is a modest candidate. | Note recorded. |

## Verified clean

- All word-list numbers verified against the actual file (see A.2).
- All 4 scaffolds compile; doctests achievable; no solution leakage.
- State diagram image present; all links resolve.
- Exercise numbering 1–5 sequential in the reading; instructions otherwise map 1:1 (except the phantom Exercise 6).
- Glossary complete.
- `words.txt` chapter-local, bare-filename reference (convention ✓).

## Open questions

1. **Phantom Exercise 6 (B.1):** add it to the reading (recommended) or drop from instructions?
2. **Two-fence style:** now 4 chapters (07–10) — batch conversion decision pending.
