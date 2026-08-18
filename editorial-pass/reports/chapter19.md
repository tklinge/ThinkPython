# Chapter 19 — Python Extras (report-only)

**Scope:** `reading-19-python-extras.md`,
`demo_python_extras.py`, `words.txt`,
`exercises/ex01_uses_none.py` … `ex06_deck_str.py`,
`.github/instructions/chapter19.instructions.md`.

**Verified against:** Python 3.14.4. The full reading transcript re-run in
`/tmp` (sets, Counters, defaultdict, conditional expressions, list
comprehensions, any/all, namedtuple errors, `**kwargs` packing, doctest,
both `unittest` runs — passing and failing variants), `words.txt` counted
and palindromes computed, all six scaffolds verified achievable with
reference solutions in `/tmp`; the demo ran end-to-end (exit 0) with
43/43 doctests.

## Summary

One real defect, and it's a wrong number: the `mean(1, 2, start=3)`
transcript in the `**kwargs` section shows `2.0`, but the code as written
(ignoring kwargs) returns **`1.5`** — verified. Everything else in the
transcript re-runs and matches, including some 3.14-specific output that
happens to agree (the count-ordered `Counter` repr, the
`defaultdict(<class 'list'>, {})` repr, both `namedtuple` error messages,
and the `Point.__new__()` TypeError — all verbatim). Beyond the defect:
the **largest G1 batch of the pass so far** (50 two-fence pairs, 1 mixed
def+call block, 11 bare statement blocks — 62 conversions), a **wrong
cross-chapter reference** (the `subtract` passage says Chapter 12 but the
function and exercise live in Chapter 13), the standing G3/G5/G6
retrofits, Decision-11 NOTE markers, and a new transcript-stability
finding: **string-set display order varies from run to run** (hash
randomization) — verified across four `PYTHONHASHSEED` values. Effort:
**moderate-to-heavy** — mostly the 62 fence conversions.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🔴 | Reading, "Packing keyword arguments" (~line 878–882) | `def mean(*args, **kwargs): print(kwargs); return sum(args) / len(args)` called as `mean(1, 2, start=3)` — the transcript shows `{'start': 3}` then **`2.0`**, but kwargs are ignored in this version: `sum(1, 2) / 2` → **`1.5`** (verified). `2.0` is the mean of all three values — it looks like the next version's semantics leaked in. The following sentence ("the value of `kwargs` is printed, but otherwise it has no effect") only makes sense with `1.5`. | Change the output line `2.0` → `1.5`. |
| A.2 | 🟡 | Reading "Sets" section — every multi-element string-set display | Set display order for **strings** is non-deterministic across runs (hash randomization). Verified: `set('banana')` printed `{'a','n','b'}`, `{'a','b','n'}`, `{'b','a','n'}`, `{'n','a','b'}` under four different `PYTHONHASHSEED` values; `s1.union(s2)` and `set('acd')` vary too. The reading's orderings are each *valid* outputs, but a learner who runs them will usually see a different order and may doubt their code. (Decision-12 class; same treatment as ch13's `KeyError` index note.) Affected lines: `{'a', 'b'}` ×2, `{'a', 'c', 'd'}`, `{'a', 'b', 'n'}`, `{'a', 'b', 'c', 'd'}`. Single-element/empty sets and all operator *results* (`True`, `{'b'}`, `set()`) are stable. | Keep the shown orderings (they're valid) and add one short note after the first multi-element display: the order elements appear in a set's representation varies from run to run — sets are unordered, so never rely on display order. |
| A.3 | 🟡 | Reading, opening "Sets/Counter" class block (~line 28) + demo `Deck` | `Deck.__init__(self, cards: list)` / `make_cards() -> list` — bare `list`, against the full-annotation convention (ch18's same class uses `list["Card"]`). The demo and the ex03/ex06 scaffold helpers carry the same bare `list`. | `list["Card"]` in the reading (2×), demo (2×), and the scaffold `Deck` helpers — subject to the ch18 OQ2 annotation ruling; keep reading/demo/scaffolds in agreement either way. |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Reading, all "run and show output" blocks | **50 two-fence blocks** (`python` + separate `text` output), **1 mixed def+call block**, and **11 bare statement blocks** — the largest G1 / Decision 7 batch of the pass. Representative pair lines (python/text): 74/79, 85/91, 252/259, 338/345, 435/439, 514/522, 554/558, 651/655, 758/763, 848/852, 910/915, 1012/1016, 1042/1046. Bare statement blocks: 196 (`word_counter`/`word_list` test setup), 423 (`import math` / `x = 5`), 428 (`if x > 0:` — multi-line), 449, 508, 546, 564, 584, 602, 745 (`namedtuple` import + `Point`), 970 (`run_doctests(add)` — no output). Mixed block 932 (`def pack_and_print` + call — keep the `def` in `python`, move call + output to one `text` fence). Note: this chapter's existing `text` fences are all output-only (no `>>>`), so the merged blocks add `>>>` prompts to the input lines. | Merge each pair into a single `text` fence with `>>>` prompts (continuation lines `...` for the multi-line `if`); convert the bare statement blocks; `def`/`class` blocks stay `python`. |
| B.2 | 🟡 | Reading, "Sets" (~line 186) | "In **[Chapter 12](../chapter12/reading-12-tuples.md)** we used dictionaries to find the words that appear in a document but not in a word list. We used the following function… `subtract`" — `def subtract` and that exercise live in **Chapter 13** (line 324), not ch12. (The other ch12 reference, the anagram-dictionary one in the `defaultdict` section, is correct.) Wrong cross-chapter reference with a working-but-wrong link. | Repoint to `[Chapter 13](../chapter13/reading-13-text-analysis-and-generation.md)`. |
| B.3 | 🟡 | Reading, Exercises section | No Code Exploration section (G5); `demo_python_extras.py` is not discoverable from the reading. It contains solutions to all six exercises (`uses_none_set`, `can_spell`, `PokerHand.partition`, `fibonacci`, `binomial_coeff`, and the `Deck.__str__` comprehension — the latter embedded in the `Deck` class with only a "(from Exercise)" comment). The solutions warning is required (Decision 11). | Add "## Code Exploration" before "## Exercises": link the demo, summarize (sets/Counters/defaultdict, conditional expressions, comprehensions, any/all, namedtuples, `**kwargs`, doctest/unittest, plus the exercise solutions), with the work-the-exercises-first warning. |
| B.4 | 🟡 | Demo | Exercise solutions embedded with **no `# NOTE` markers** (Decision 11): the `# --- Exercise solutions ---` section (`uses_none_set`, `can_spell`, `fibonacci`, `binomial_coeff`), `PokerHand.partition` (ex03), and `Deck.__str__`'s comprehension (ex06). The instructions file already carries the "Solution awareness" warning. | `# NOTE` above the exercise-solutions section (covering the four functions), above `PokerHand.partition`, and a one-line note on `Deck.__str__`. |
| B.5 | 🟡 | Reading, Exercises intro | The VA exercise is a single "### Exercise: Ask a Virtual Assistant (topics exploration)" paragraph listing the seven exploration topics — G3 / Decisions 13–16 require the named "Virtual assistant exercises" subsection aligned 1:1 with the instructions, which list **two** topics: VA 1 (the seven topic-exploration prompts) and VA 2 (understanding `unittest.main(argv=[''], verbosity=0, exit=False)` — currently absent from the reading). | Retrofit to the ch15–18 subsection format with the two topics; keep the "Full interactive prompts are in your Copilot instructions" closer. |
| B.6 | 🟡 | Reading, Attribution footer | Bare "Original copyright: Copyright 2024…" — G6 / Decision 1. ch19 → **book Chapter 18** (instructions file already says "Book Ch. 18"). | Approved phrasing: "Adapted from Chapter 18 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey ([CC BY-NC-SA 4.0](…))." Keep the remaining footer lines. |
| B.7 | 🔵 | Reading, `defaultdict` section + demo | `all_anagrams` calls `signature(word)`, but the anagram exercise it references (ch12, `ex04_anagram_groups.py`) defines the same helper as **`sort_word`**. Both code versions in the reading would `NameError` on `signature` if pasted as-is (the demo defines `signature` locally, so it runs). | Rename `signature` → `sort_word` in the two reading code blocks (and the demo) to match the chapter the reading points at — or add a half-sentence that `signature` is ch12's `sort_word`. |
| B.8 | 🔵 | Reading, `Debugging` (`run_doctests`) | `def run_doctests(func: object)` — `func.__name__` access on an `object`-annotated parameter is what type checkers flag. | Optional: `Callable`-style annotation (requires `from collections.abc import Callable`), or leave as-is for tutorial simplicity. Low value. |

**Verified consistent:** cross-chapter links resolve (the wrong *target* in B.2 aside; ch12 ×2, ch11, ch09, ch17, ch18 refs all point at real exercises — `uses_only`/`uses_none` in ch08 ✓, anagram in ch10 ✓, palindrome in ch11 ✓, anagram-dict in ch12 ✓, duplicates in ch11 ✓, straight-flush + `Deck.__str__` in ch18 ✓); `words.txt` is chapter-local and used (113783 words ✓); no `python` fence contains `>>>` outside docstring doctests (the `add` example); no images or Jupyter artifacts; exercise count 6 = 6 = 6 (plus the file-less VA exercise); scaffold shape standard (docstring = exercise text, helper markers, doctest runners, no leaked solutions).

## C. Pedagogical quality & improvements

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 💡 | Exercise set | Six exercises, one per section topic, with clean dependency management (each self-contained; ex03's deterministic seven-card doctest vs. the shuffled-deck "bigger test" split is nicely done, and the instructions file knows it). The ex02 `beet` counter-example (presence vs. counts) is the right trap to test. No gaps worth filling. | — |
| C.2 | 💡 | Reading, opening ("Here are versions of the `Card`, `Deck`, and `Hand` classes from Chapter 18") | The "versions" silently **rename ch18's methods**: `take_card` → `pop_card`, `put_card` → `add_card`. A learner coming from ch18 will trip over `add_card` with no flag, and Exercise 3's `partition` (keyed to these names) compounds it. | One sentence after the class blocks: note that this edition's `Deck` renames ch18's `take_card`/`put_card` to `pop_card`/`add_card` (and that `Hand` again starts empty). |
| C.3 | 💡 | Reading, `defaultdict` section | `all_anagrams` uses bare `open(filename)` (×2), as do the `words.txt` comprehensions — ch14 (Decision 13 OQ4) established `with open(…)` as the preferred idiom. One-liner comprehensions are fine, but the two multi-line `all_anagrams` versions are where a `with` would belong. | Optional: switch the two `all_anagrams` versions to `with open(filename) as f:` (demo's copy too), or leave book-style. Low urgency — ch14's passage covers the idiom. |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🔵 | Demo, section comment (~line 15) | `# Card / Deck / Hand classes from Chapter 17 (used in examples)` — these are the **Chapter 18** classes. | "Chapter 18". |
| D.2 | 🔵 | Demo `run_unittest` vs. reading/instructions | Demo uses `verbosity=2` (prints per-test `... ok` lines); the reading and the instructions' VA 2 prompt use `verbosity=0`. Both work; the mismatch could confuse a learner comparing files. | Optional: align the demo to `verbosity=0`. |
| D.3 | 🔵 | Reading, "Debugging" (failing `unittest` transcript) | The traceback shows `File "<string>", line 4`; a learner pasting the same code into a REPL sees `File "<stdin>"` with different line numbers (and `0.000s` instead of `0.001s`). Transcript-realism nit, same class as timing lines accepted elsewhere. | Leave as-is (book transcript); optionally a half-sentence that file/line details in the traceback will differ in your own session. |

## Verified clean

- **Compile:** `py_compile` passes on the demo + all 6 scaffolds (Python 3.14.4).
- **Transcript re-run and matching** (except A.1 and A.2, which are the
  findings): `set()`/`add`/`set('acd')`; `set('banana')` membership;
  `has_duplicates('abba')` → `True`; `s1 - s2` → `{'b'}` (stable);
  `set(word_counter) - set(word_list)` → `set()`; `set('ab') <= set('abc')`
  → `True`; `Counter('banana')` → `Counter({'a': 3, 'n': 2, 'b': 1})`
  (**3.14's count-ordered repr — matches as written**); `Counter((1,1,1,2,2,3))`
  → `Counter({1: 3, 2: 2, 3: 1})`; `counter['d']` → `0`; `most_common()` →
  `[('a', 3), ('n', 2), ('b', 1)]`; `counter + counter2` →
  `Counter({'a': 4, 'n': 3, 'b': 2, 's': 1})`; `defaultdict(<class 'list'>, {})`;
  `d['new key']` → `[]` → `['new value']`; tuple-keyed `d[key]` → `['woods']`;
  `math.log(5)` → `1.6094379124341003`; factorial one-liners; title
  capitalization both ways → `'Monty Python And The Holy Grail'`;
  `len(word_list)` → **113783** (matches the bundled `words.txt`);
  `palindromes[:10]` → `['aa', 'aba', 'aga', 'aha', 'ala', 'alula', 'ama',
  'ana', 'anna', 'ava']` (both versions); `sum(1/2**n …)` → `1.998046875`
  (both forms); `any`/`all` examples; `uses_none`/`uses_all` outputs;
  `Point` namedtuple: repr, `==`, index/name access, unpack,
  `TypeError: 'Point' object does not support item assignment`,
  `AttributeError: can't set attribute` (both verbatim); `mean(1, 2, 3)` →
  `2.0`; `run_doctests(add)` produces no output (passing);
  `from collections import namedtuple` + `Point = …` re-run fine; `TypeError: mean() got an unexpected keyword argument 'start'`;
  `mean(1, 2, start=3)` (sum-forwarding version) → `3.0`; `Point(**d)` →
  `Point(x=1, y=2)`; `TypeError: Point.__new__() missing 1 required
  positional argument: 'y'` (verbatim); `pack_and_print` → `{'a': 1, 'b': 2}`;
  `run_doctests(add)` silent; `run_unittest()` passing → `Ran 1 test in
  0.000s / OK`; failing variant → `FAIL: test_add_broken …
  AssertionError: 4 != 100 … FAILED (failures=1)` (structure verbatim; see D.3).
- **Demo:** runs end-to-end (exit 0), no artifacts; `python3 -m doctest` →
  43/43 pass; `unittest.main` section runs 3 tests, all OK (stderr, verified
  separately). Blemishes only: D.1 chapter number, D.2 verbosity, missing
  NOTE markers (B.4).
- **Scaffold achievability (reference solutions in `/tmp`):** ex01–ex06 all
  `Test passed.` (ex05 via the default-parameter `memo` variant the
  instructions explicitly accept).
- **Set-order check (A.2 evidence):** four `PYTHONHASHSEED` runs —
  `set('banana')`: `{'a','n','b'}` / `{'a','b','n'}` / `{'b','a','n'}` /
  `{'n','a','b'}`; `set('acd')` and `s1.union(s2)` vary too; `s1 - s2`
  (`{'b'}`) and all boolean results stable.
- **Instructions file:** Socratic tone, anti-spoiler policy, "Solution
  awareness" warning present, per-exercise `File:` refs all resolve, two VA
  topics present, common pitfalls are on-point (string-set vs list-of-strings
  gotcha, `Counter` subtraction semantics, comprehension side effects,
  short-circuiting, `defaultdict` key creation).

## Open questions

1. **Set display-order note (A.2):** confirmed nondeterministic on the
   learner's own machine (order changes run to run, same Python). Add the
   short note after the first multi-element set display? Editor leans
   **yes** — unlike ch18's seeded-random case, this one *will* visibly
   differ for most readers, so the note prevents "is my code broken?"
   moments. (Alternative: show `sorted(set('banana'))`-style outputs —
   editor leans against; it distorts the section's point about raw sets.)
2. **Bare `list` annotations (A.3):** convert `list` → `list["Card"]` in
   reading/demo/scaffold helpers, consistent with ch18's class? Editor
   leans **yes** (full-annotation convention), and would apply the same
   call as the ch18 OQ2 annotation ruling for consistency across the pass.
3. **`signature` → `sort_word` (B.7):** rename to match ch12's helper (the
   chapter the reading points at), or keep the book's `signature` and add a
   half-sentence? Editor leans **rename** — three locations, and it makes
   the `defaultdict` section pasteable against ch12's actual code.
