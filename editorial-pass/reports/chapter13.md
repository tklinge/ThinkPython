# Chapter 13 Report — Text Analysis and Generation

**Files:** `chapter13/reading-13-text-analysis-and-generation.md`,
`demo_text_analysis.py`, data files `pg43.txt`, `words.txt`
(`dr_jekyll.txt` is generated at runtime and gitignored), 3 scaffold files in
`chapter13/exercises/`, `.github/instructions/chapter13.instructions.md`

## Summary

The chapter's *logic* is sound and nearly every deterministic transcript
reproduces exactly against the bundled data (unique-word counts 6039/4003,
top-5 words, top-5 bigrams, spell-check top-5, singletons, the song
`successor_map`, the `'going'`/`'although'` successor lists, and the seeded
unigram generation all match). Two real problems stand out:

1. **🔴 Quote-encoding mismatch** — the reading's transcripts were generated
   against a *straight-ASCII-quote* version of *Dr. Jekyll*, but the bundled
   `pg43.txt` uses *curly Unicode quotes*. This makes the load-bearing
   `clean_word('"Behold!"')` example wrong (it returns `'"behold!"'`, not
   `'behold'`), and the displayed punctuation set + longest-words line show
   straight quotes that don't exist in the file. Same class of issue as ch09's
   Dracula GNUT-vs-current mismatch.

2. **🟡 Seeded `random.choices` outputs don't reproduce** on the current
   Python (3.14.4) + bundled data. The weighted-word sample, the bigram
   sample, and the `KeyError` index all differ from the reading. The
   pedagogical point is intact; only the literal values are stale.

Plus the standing convention items that apply to every not-yet-passed chapter:
G1 two-fence→`>>>` conversion, G6 footer book-chapter reference, G5 demo link.
Effort to fix: **medium** (one data re-run for the quotes + a decision on the
random values + mechanical convention edits).

## A. Technical accuracy

| Sev | Location | Issue (reading value → actual from bundled file) | Suggested fix |
|-----|----------|-------|---------------|
| 🔴 | "Punctuation": `print(punctuation)` | Reading shows `'.',;,-""":?—'!()_` (straight `"` and `'`) → actual: `'.’;,-“”:?—‘!()_'` (curly `’ “ ” ‘`). The bundled `pg43.txt` uses Unicode curly quotes; the reading was generated from a straight-quote edition. | Re-run against bundled `pg43.txt` and update (see Open question 1). |
| 🔴 | "Punctuation": `clean_word('"Behold!"')` | Reading claims `'behold'` → actual: `'"behold!"'`. Because the real punctuation set contains *curly* quotes, the straight `"` in the example is **not** stripped, so the example fails to demonstrate its point. This is the section's load-bearing example. | Either (a) re-run so the example uses a word whose surrounding punctuation is in the real set, or (b) change the example input to use curly quotes `“Behold!”` so it strips to `'behold'`. Decide with Open question 1. |
| 🔴 | "Unique words": `sorted(unique_words, key=len)[-5:]` | Reading shows `superiors—behold!"` (straight quote) → actual: `superiors—behold!”` (curly `”`). Same root cause. | Same re-run. |
| 🟡 | "Random numbers": `random.seed(0)`; `random.choices(words, weights=weights, k=6)` | Reading: `['painfully', 'room', 'i', 'in', 'like', 'i']` → actual (reading's own no-guard `word_counter`, 4003 words): `['mended', 'room', 'i', 'in', 'like', 'i']`. Note the reading's value actually matches the **demo's** empty-guard counter (4002 words), not the reading's own counter — an internal inconsistency. | Re-run and update, or soften the prose ("you'll get a weighted sample") — see Open question 2. |
| 🟡 | "Bigrams": `random.seed(0)`; `random.choices(bigrams, weights=weights, k=6)` | Reading: `to suggest this preface liked well fact is above all goes by` → actual: `begun to after this well hosts is if or above the laboratory`. | Same as above. |
| 🔵 | "Random numbers": `random.choice(word_counter)` | Reading: `KeyError: 422` → actual: `KeyError: 463`. The *point* (a `KeyError` is raised because `choice` indexes a dict by key, not position) is intact; only the literal index differs. | Cosmetic — update the number if re-running, otherwise leave. |
| 🔵 | `demo_text_analysis.py` "Word Counter" | Demo prints `Total unique words (with empty guard): 4002`; the reading's no-guard count is `4003`. The 1-word gap is the empty string `''` (3 lines of pure punctuation clean to `''`, which the reading's unguarded loop counts as a "word"). Not wrong, but the two numbers can look contradictory if a learner compares them. | Optional: add a one-line note in the demo (or reading) that the guard drops the empty string. |
| ✅ | All deterministic transcripts | `len(unique_words)=6039`, `len(unique_words2)=4003`, top-5 words (`the/and/of/to/i` = 1614/972/941/640/640), top-5 bigrams (`of the` 178 … `to the` 73), spell-check top-5 (`i/a/utterson/mr/hyde`), `singletons[-5:]`, `unicodedata.category('A')='Lu'`/`'.'='Po'`, `round(...,ndigits=3)=3.142`, song `successor_map`, `successor_map['going']`, `successor_map['although']`, and the seeded unigram generation (`random.seed(2)` → `continue to hesitate and swallowed the smile withered from that`) — **all verified exact** against bundled data. | — |
| ✅ | Scaffold doctests achievable | `ex01` (13 tests) and `ex02` (5 tests) pass with correct reference solutions (verified via throwaway solved copies in `/tmp`). `ex03` is a visual/print exercise with no doctests (correct for a generation task). | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, whole chapter | **Two-fence transcript style** (G1): 69 `python` fences for code + 31 separate `text` fences for output, no `>>>`. ch07–12 were already batch-converted to the single-`text`-fence `>>>` standard. | Convert to single `>>>` text fences (batch with the other remaining chapters). |
| 🟡 | reading, Attribution footer | **G6**: still the old `Original copyright: Copyright 2024 Allen B. Downey` line; no book-chapter reference. | Replace with the approved phrasing: `Adapted from Chapter 12 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0).` (repo ch 13 = book ch 12). Keep the remaining footer lines. |
| 🟡 | reading | **G5**: `demo_text_analysis.py` is never linked from the reading — it's only discoverable via the agent/instructions. | Add a reading link to the demo (e.g., near the top or in the exercises intro), per the G5 ruling. |
| 🔵 | `demo_text_analysis.py` | Contains **working solutions** to all three exercises (`count_trigram`, `process_word_trigram`, `add_trigram`, `generate_markov_text_bigram`). The instructions file correctly warns "Do NOT provide these directly," but AGENTS.md's convention is that demos don't carry exercise solutions. Same class as ch09's Wordle solutions. | Decide: keep (with the instructions warning + an in-file marker comment) or move the exercise solutions out of the demo. |
| ✅ | Cross-chapter links | The single `../chapter09/...` link resolves; repo numbering used correctly. | — |
| ✅ | Data files | `pg43.txt`, `words.txt` are chapter-local and referenced by bare filename; `dr_jekyll.txt` correctly gitignored as generated output. | — |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, "Exercises" intro | **G3 (VA in-reading)**: the two VA prompts (`setdefault` rewrite of `add_bigram`; "how does Markov generation work") are only mentioned in a single intro paragraph that defers to "Full interactive prompts are in your Copilot instructions." The ch05-style ruling is that the reading should present the full exercise set. Currently the VA items aren't visible as distinct exercises in the reading. | Decide how much to retrofit: at minimum, list the two VA prompts as named, self-contained items in the reading (matching the instructions' VA 1 / VA 2), keeping the 1:1 reading↔instructions↔scaffold mapping. |
| 💡 | "Markov analysis" | The unigram-keyed `successor_map` and the bigram-keyed version (Exercise 2) are the conceptual heart of the chapter, but the reading moves from unigram to bigram keys mostly via "As an exercise, you'll have a chance to implement this." A one- or two-sentence explicit contrast of *why* bigram keys produce more coherent text (they condition on two words, not one) would sharpen the payoff before the exercises. | Optional prose tightening. |
| 💡 | "Generating text" | The generated unigram sample (`continue to hesitate and swallowed the smile withered from that`) is a great "sounds plausible but isn't" example. Consider one sentence naming *why* it breaks (no constraint on word pairs) to set up the bigram/trigram exercises. | Optional. |
| — | Author's open question 1 (next-chapter links) | SKIPPED globally (Decisions Log item 5) — no action. | — |
| — | Author's open question 2 (`examples/` dirs) | NO globally (item 9) — keep flat `demo_text_analysis.py`. The only related action is the G5 reading link (B.3). | — |

## D. Prose & presentation

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🔵 | "Dictionary subtraction" | `print_most_common(diff)` output shows `i` and `a` as the top "misspelled" words; the following sentence explains they're names + single letters. Clear, but a first-time reader may wonder why a 1-letter word is "misspelled." A half-sentence ("single letters and capitalized names are absent from the lowercase word list") would preempt the confusion. | Optional. |
| ✅ | Prose | No typos/grammar issues found; heading hierarchy consistent; glossary complete (default value, override, deterministic, pseudorandom, bigram, trigram, n-gram). | — |

## Verified clean

- All deterministic transcripts reproduce exactly against bundled `pg43.txt`
  (see A, ✅ row) — the chapter is internally consistent except for the
  quote-encoding and seeded-random items above.
- Scaffold doctests achievable (ex01 13/13, ex02 5/5); ex03 correctly has no
  doctests.
- Exercise numbering 1–3 in the reading matches the instructions'
  Exercise 1–3 and the three scaffold files 1:1 (pre-pass + this pass).
- `demo_text_analysis.py` runs clean end-to-end (`python3 demo_text_analysis.py`,
  exit 0) and its printed values match the reading's deterministic values.
- No images/SVGs in the chapter → G2 (Mermaid conversion) does not apply.
- Data files chapter-local; `dr_jekyll.txt` correctly gitignored.
- Instructions file is Socratic, has correct `File:` refs, and correctly flags
  the demo's exercise solutions.

## Open questions

1. **Quote-encoding fix approach (the 🔴):** the bundled `pg43.txt` uses curly
   Unicode quotes; the reading's transcripts assume straight ASCII quotes.
   Options:
   - **(a) Re-run** the affected transcripts against the bundled file and
     update the punctuation-set display, the longest-words line, and — most
     importantly — rework the `clean_word` example so it actually strips to
     `'behold'` (e.g., use a curly-quoted input, or a word whose punctuation is
     in the real set). This is the ch09-consistent choice and makes every
     transcript true to the file the learner has. **Recommended.**
   - (b) Leave the reading as a "clean" straight-quote illustration and add a
     note that the bundled file uses curly quotes. Less consistent; the
     `clean_word` example would still be wrong if run.
   Confirm (a) and note this touches ~3 displayed values + 1 example.

2. **Seeded `random.choices` values (the 🟡):** the weighted-word sample, the
   bigram sample, and the `KeyError` index don't reproduce on Python 3.14.4 +
   bundled data (and the reading's word sample matches the demo's *different*
   counter, an internal inconsistency). Options:
   - **(a) Re-run** on the current Python and update the literal values
     (accepts that they're version-pinned to whatever Python the learner has).
   - **(b) Soften** the prose so the exact values aren't load-bearing ("you'll
     get a weighted sample of six words"), keeping one concrete example.
   - **(c) Pin** a Python version in the setup chapter and re-run to match it.
   Recommendation: **(a)** for consistency with the rest of the re-run, since
   the values are already shown concretely; optionally add a one-line note that
   exact random output depends on the Python version.

3. **VA exercises in-reading (C.1, G3):** how much to retrofit — list the two
   VA prompts as named items in the reading (recommended, matches ch05 style),
   or keep the current single-paragraph pointer?

4. **Demo exercise solutions (B.4):** keep in `demo_text_analysis.py` with the
   instructions warning + an in-file marker, or move them out (same decision
   shape as ch09's Wordle solutions)?

## Resolution (2026-08-17, author approved all recommendations)

1. **Q1 → (a):** re-ran all transcripts against the bundled `pg43.txt`.
   Punctuation display is now `.'’;,-“”:?—‘!()_`; longest-words line shows
   `superiors—behold!”` (curly); the `clean_word` example now uses
   `“Behold!”` (curly quotes) and correctly strips to `'behold'`.
2. **Q2 → (a) + caveat:** `random_words` is now `['mended', 'room', 'i',
   'in', 'like', 'i']` (matches the reading's own 4003-word counter, fixing
   the demo-vs-reading inconsistency); bigram sample is now `begun to after
   this well hosts is if or above the laboratory`; a parenthetical note
   explains that exact random output varies by Python version.
   **New finding during the fix:** the `KeyError` index is *non-deterministic
   across runs* (dict key order depends on per-process string-hash
   randomization) — the reading now shows bare `KeyError` with a note that
   the index varies run to run.
3. **Q3 → retrofit:** the two VA prompts are now a named
   "Virtual assistant exercises" subsection in the reading (ch04 style),
   mapping 1:1 to the instructions' VA 1 / VA 2.
4. **Q4 → keep + marker:** added the ch09-style NOTE comment above the
   exercise-solution functions in `demo_text_analysis.py`. Companion action
   recorded in Decisions Log item 11 (AGENTS.md wording fixed in the
   front-matter pass).

**Convention items applied:** G1 (all 100 two-fence blocks converted to
single `>>>` text fences; `def` blocks stay `python`), G6 (footer now
"Adapted from Chapter 12"), G5 (new "Code Exploration" section links
`demo_text_analysis.py` with a solutions warning).

**Verification:** full reading sequence re-run end-to-end in a fresh process
against the bundled data — every transcript value asserted and passing;
demo `py_compile` clean; scaffold doctests unchanged (verified achievable
in the report).
