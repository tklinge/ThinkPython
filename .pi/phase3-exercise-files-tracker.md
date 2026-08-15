# Phase 3: Exercise File Creation — Tracker

> **Goal:** Extract code exercises into `exercises/exNN_name.py` scaffold files.
> **Started:** 2025-07-29
> **Mode (2025-07-29):** User delegated Batches F–L — no per-batch review stops; full verification (checklist steps 2-6) and a commit per batch; Batch L produces a consolidated review summary for bulk human review.
> **Context recovery:** If conversation is interrupted, check the **Progress Table** and **Next Action** at the bottom.

---

## Classification Legend

| Tag | Meaning | Action |
|-----|---------|--------|
| **CODE** | Function/program with clear solution | Create `exercises/exNN_name.py` |
| **REPL** | Explore an operator/function in REPL | Leave inline in reading |
| **VA** | Ask a virtual assistant / discussion | Already migrated (Phase 2) — skip |

## Chapter Plans

### chapter02 (0 files)
All REPL — no code exercises to extract.

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Syntax and error-reading warm-up | REPL | Read errors |
| 2 | Calculator and unit conversion | REPL | Experiment in REPL |
| 3 | Explore chaos.py | REPL | Run existing script |

### chapter03 (0 files)
All REPL — no code exercises to extract.

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Assignment and variable experiments | REPL | Type checking in REPL |
| 2 | Expression, type, conversion checks | REPL | REPL experiments |
| 3 | Script mode and print behavior | REPL | Print experiments |
| 4 | input, types, fixing a bug | REPL | Bug in reading — no new file |

### chapter04 (6 files)
**Existing demo:** `demo_functions.py` (contains solutions, not to be modified)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | print_right | **CODE** | `print_right(text: str) -> None` |
| 2 | triangle | **CODE** | Print pyramid pattern |
| 3 | rectangle | **CODE** | Print character rectangle |
| 4 | 99 Bottles of Beer | **CODE** | `bottle_verse(n: int) -> str` |
| 5 | Explore // and % | REPL | Inline experiment |
| 6 | Change dispensing program | **CODE** | Count coins |
| 7 | Integer and float precision | REPL | Inline experiment |
| 8 | Explore round | REPL | Inline experiment |
| 9 | Elapsed time program | **CODE** | Time formatting |

### chapter05 (5 files)
**Existing demo:** `draw_square.py` (turtle)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Rectangle | **CODE** | `rectangle(width, height)` — global turtle, no `t` param (matches reading test code) |
| 2 | Rhombus | **CODE** | `rhombus(side, angle)` — turn between sides is `180 - angle` |
| 3 | Parallelogram | **CODE** | `parallelogram(width, height, angle)` + rewrite rectangle/rhombus to use it |
| 4 | Pie chart | **CODE** | `triangle(radius, angle)` + `draw_pie(radius, n_segments=6)` — example has 6 segments |
| 5 | Flower | **CODE** | `petal(radius, angle)` (two arcs) + `flower(radius, angle, n_petals, turn=60)` |
| 6 | Ask a VA | VA | Skip |

### chapter06 (4 files)
**Existing demos:** `countdown.py`, `draw_tree.py` (draw_tree.py is the file for Ex 4)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Modulus operator | **CODE** | `ex01_modulus_time.py` — program scaffold, no doctest (`time()` output is non-deterministic) |
| 2 | Triangle test (is_triangle) | **CODE** | `ex02_is_triangle.py` — 4 doctest cases incl. degenerate 1/2/3 → Yes (spec is strict `>`) |
| 3 | Stack diagram for recurse | INLINE | Trace exercise; answer in reading's `<details>` (no file) |
| 4 | Fractal tree (draw_tree) | INLINE | Exploration of the `draw_tree.py` demo (no file) |
| 5 | Koch curve | **CODE** | `ex05_koch.py` — turtle visual test block (snowflake loop); heading was mislabeled "Bisection method" |
| 6 | Sierpinski triangle | **CODE** | `ex06_sierpinski.py` — VA paste-target scaffold (docstring + PASTE YOUR CODE HERE) |

### chapter07 (5 files)
**Existing demo:** `demo_return_values.py` (chapter functions incl. `distance`, `factorial` + extras; no exercise solutions)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Hypotenuse | **CODE** | `ex01_hypotenuse.py` — `hypot(a: float, b: float) -> float` (name from reading; doctests derived, no test examples in reading) |
| 2 | Is between | **CODE** | `ex02_is_between.py` — `is_between(x: float, y: float, z: float) -> bool` |
| 3 | Ackermann function | **CODE** | `ex03_ackermann.py` — `ackermann(m: int, n: int) -> int` (RecursionError exploration stays in reading) |
| 4 | Is power | **CODE** | `ex04_is_power.py` — `is_power(a: int, b: int) -> bool` (base case a==1) |
| 5 | Greatest common divisor | **CODE** | `ex05_gcd.py` — `gcd(a: int, b: int) -> int` (Euclid recursion) |

### chapter08 (6 files)
**Existing demo:** `demo_iteration_search.py` (contains exercise solutions: uses_none/only/all, check_word, word_score)
**Data file:** `words.txt` in chapter dir (run word-list code from the chapter08 folder)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | uses_none | **CODE** | `ex01_uses_none.py` — `uses_none(word, forbidden) -> bool`, 2 doctests + "add one more" |
| 2 | uses_only | **CODE** | `ex02_uses_only.py` — `uses_only(word, available) -> bool` |
| 3 | uses_all | **CODE** | `ex03_uses_all.py` — `uses_all(word, required) -> bool` |
| 4 | Spelling Bee | **CODE** | `ex04_spelling_bee.py` — `check_word(word, available, required)` + `word_score(word, available)`; search loop stays in reading |
| 5 | Composing functions | **CODE** | `ex05_composing_functions.py` — uses_all via uses_only (working uses_only helper included) |
| 6 | uses_all from uses_only | INLINE | Fallback hint for Ex 5 (ask assistant, same target) — no file |
| 7 | uses_all from uses_any | **CODE** | `ex07_uses_all_from_uses_any.py` — uses_all via uses_any (working uses_any helper; VA-assisted) |

### chapter09 (4 files)
**Existing demo:** `demo_strings_re.py` (contains exercise solutions: head, check_word, check_word2)
**Data files:** `words.txt`, `pg345.txt`, `pg1184.txt` in chapter dir; generated: `pg345_cleaned.txt`, `pg1184_cleaned.txt` (gitignored)
**Numbered in Batch F** (was unnumbered; VA = Ex 1)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | regex exploration | VA | Skip (pointer already in reading) |
| 2 | `head` function | **CODE** | `ex02_head.py` — `head(filename: str, n: int, out: str \| None = None) -> None`; no doctests (needs pg345_cleaned.txt) |
| 3 | Wordle `check_word` | **CODE** | `ex03_wordle_check_word.py` — `check_word(word: str) -> bool`; 4 doctests (emmet/emote/enemy/bingo); uses_any helper |
| 4 | Wordle `check_word2` | **CODE** | `ex04_wordle_check_word2.py` — `check_word2(word: str) -> bool`; 4 doctests (begum/enzym/benny/emmet); only 2 words in list survive |
| 5 | Count of Monte Cristo | **CODE** | `ex05_monte_cristo.py` — `count_pale_lines(filename: str) -> int`; doctest = 223 (case-sensitive; 226 with IGNORECASE — documented) |

### chapter10 (4 files)
**Existing demo:** `demo_lists.py` (contains exercise solutions)
**Data file:** `words.txt` in chapter dir (113,783 words)
**Numbered in Batch F** (was unnumbered; VA = Ex 1)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Ask a Virtual Assistant | VA | Skip (pointer already in reading) |
| 2 | Anagrams | **CODE** | `ex02_anagrams.py` — `is_anagram(word1, word2) -> bool`; 4 doctests |
| 3 | Palindromes | **CODE** | `ex03_palindromes.py` — `is_palindrome(word) -> bool`; 4 doctests |
| 4 | Reverse a sentence | **CODE** | `ex04_reverse_sentence.py` — `reverse_sentence(input_string) -> str`; 4 doctests (empty + single-word edge cases) |
| 5 | Total length | **CODE** | `ex05_total_length.py` — `total_length(str_list: list[str]) -> int`; 2 derived doctests; 902,728 capstone verified |

### chapter11 (5 files)
**Existing demo:** `demo_dictionaries.py` (contains exercise solutions)
**Data file:** `words.txt` in chapter dir

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | value_counts with get | **CODE** | `ex01_value_counts_get.py` — `value_counts_get(string) -> dict[str, int]` (name per chapter demo) |
| 2 | Words with no repeated letters | **CODE** | `ex02_has_duplicates.py` — `has_duplicates(t) -> bool`; capstone loop kept in reading |
| 3 | Find repeats | **CODE** | `ex03_find_repeats.py` — `find_repeats(counter) -> list` (doctests = reading's examples as literal dicts) |
| 4 | Add counters | **CODE** | `ex04_add_counters.py` — `add_counters(counter1, counter2) -> dict` (2 derived doctests) |
| 5 | Interlocking words | **CODE** | `ex05_is_interlocking.py` — `is_interlocking(word, word_set) -> bool`; reading loop fixed to pass word_dict |

### chapter12 (6 files)
**Existing demo:** `demo_tuples.py` (contains exercise solutions)
**Data files:** `words.txt`, `pg345.txt` in chapter dir
**Numbered in Batch G** (was unnumbered; 7 items, Ex 1 = hashability REPL/VA inline)

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Hashability of tuples | INLINE | REPL + VA (append 6, TypeError check) — no file |
| 2 | `shift_word` | **CODE** | `ex02_shift_word.py` — `shift_word(word, n) -> str`; 2 doctests verified (cheer/7→jolly, melon/16→cubed) |
| 3 | `most_frequent_letters` | **CODE** | `ex03_most_frequent_letters.py` — prints; doctest encodes reading's example (stable-sort tie order) |
| 4 | Finding anagram groups | **CODE** | `ex04_anagram_groups.py` — `build_anagram_dict(word_list=None) -> dict` (name per demo); reading now builds anagram_dict explicitly |
| 5 | `word_distance` | **CODE** | `ex05_word_distance.py` — `word_distance(word1, word2) -> int`; 3 doctests |
| 6 | Metathesis pairs | **CODE** | `ex06_metathesis.py` — `is_metathesis(word1, word2) -> bool` (3 doctests) + program task |
| 7 | Reducible words (bonus) | **CODE** | `ex07_reducible_words.py` — `get_children(word) -> list[str]` + `is_reducible(word, word_set) -> bool` (4 doctests) |

### chapter13 (3 files)
**Existing demo:** `demo_text_analysis.py`
**Data files:** `words.txt`, `pg43.txt` in chapter dir

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | Trigram counting | **CODE** | n=3 trigram Markov |
| **2** | Markov with bigram keys | **CODE** | n=2 bigram Markov |
| **3** | Text generation with bigram keys | **CODE** | Generate text |

### chapter14 (3 files)
**Existing demo:** `demo_files_and_databases.py`
**Data files:** `pg345.txt`, `pg1184.txt`, `photos/` in chapter dir

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Replace all | **CODE** | String replacement in file |
| 2 | Add word | **CODE** | Add to word database |
| 3 | Finding duplicate files | **CODE** | Check file duplicates |

### chapter15 (3 files)
**Existing demo:** `demo_classes_and_functions.py`

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | subtract_time | **CODE** | `subtract_time(t1, t2) -> Time` |
| **2** | is_after | **CODE** | `is_after(t1, t2) -> bool` |
| **3** | Date class | **CODE** | Date class design |

### chapter16 (1 file)
**Existing demo:** `demo_classes_and_methods.py`

| # | Name | Type | Notes |
|---|------|------|-------|
| — | Ask a virtual assistant | VA | Skip |
| **1** | Date class with methods | **CODE** | Date class with methods |

### chapter17 (5 files)
**Existing demo:** `demo_classes_and_objects.py`

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | Line.__eq__ | **CODE** | Equality for Line |
| **2** | Line.midpoint | **CODE** | `midpoint() -> Point` |
| **3** | Rectangle.midpoint | **CODE** | Rectangle midpoint |
| **4** | Rectangle.make_cross | **CODE** | Draw cross through center |
| **5** | Circle class | **CODE** | Circle class |

### chapter18 (7 files)
**Existing demo:** `demo_inheritance.py`

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | Trick.find_winner | **CODE** | Find trick winner |
| **2** | PokerHand.has_flush | **CODE** | Flush check |
| **3** | PokerHand.has_straight | **CODE** | Straight check |
| **4** | PokerHand.has_straightflush | **CODE** | Straight flush |
| **5** | PokerHand.check_sets / has_pair | **CODE** | Pair detection |
| **6** | PokerHand.has_full_house | **CODE** | Full house |
| **7** | Kangaroo (cautionary tale) | **CODE** | Kangaroo class |

### chapter19 (6 files)
**Existing demo:** `demo_python_extras.py`
**Data file:** `words.txt` in chapter dir

| # | Name | Type | Notes |
|---|------|------|-------|
| — | Ask a Virtual Assistant | VA | Skip |
| **1** | Set-based uses_none | **CODE** | `uses_none_set` with sets |
| **2** | `can_spell` | **CODE** | Anagram solver with Counter |
| **3** | Partition with defaultdict | **CODE** | Group by prefix |
| **4** | Fibonacci with conditional expressions | **CODE** | Ternary fibonacci |
| **5** | Memoized binomial coefficient | **CODE** | `binomial_coeff(n, k)` |
| **6** | Deck `__str__` with list comprehension | **CODE** | String representation |

### chapter20 (0 files)
No exercises — final thoughts chapter.

---

## Summary

| Metric | Count |
|--------|-------|
| Total exercises across all chapters | ~82 |
| CODE exercises (new .py files) | TBD — plan estimated 75 (Batches C & E came in 2 under → 73 projected; 45 delivered so far); reconcile in Batch L |
| REPL exercises (stay inline) | 6 |
| VA exercises (already migrated) | 16 chapters (Phase 2 + stub fix `184f5f6`) |
| Chapters needing exercise numbering | 3 (ch09, ch10, ch12) |
| Chapters with no code exercises | 3 (ch02, ch03, ch20) |

---

## Per-Chapter Processing Checklist

Each chapter follows this sequence:
1. [ ] Number unnumbered exercises in reading file (if applicable)
2. [ ] Create `exercises/` directory
3. [ ] For each CODE exercise: create `exNN_name.py` scaffold file
4. [ ] Update reading file: replace inline code blocks with pointer to exercise file
5. [ ] Update Copilot instruction: first verify its numbered exercises map 1:1 to the reading's numbered exercises — if misaligned, restructure the exercise list before adding file references (ch05 was misaligned in Batch B; ch06 was fixed in Human Review). Also confirm each exercise heading matches its content (ch06 had three mislabeled headings — see Lessons Learned). Then add `File: exercises/exNN_name.py` references.
6. [ ] Verify (all three):
   a. `py_compile` + import smoke test on all new files
   b. **Doctest achievability audit** — for every scaffold with doctests: write a throwaway reference solution (in `/tmp`, never in the repo) and run it against the scaffold's doctests. Every doctest must PASS with a correct solution. `py_compile` and stub doctest runs cannot catch wrong expected output (Batch A shipped two: ex01 expected column 32 not 40; ex06 coin math summed to 72¢ not 67¢).
   c. For turtle/visual scaffolds: trace a reference solution headlessly (state-tracking `forward`/`left` instead of drawing) and assert the turtle returns to start position/heading.

**ch04 status:** Steps 2-6 ✅ (no numbering needed)

**ch06 status:** Steps 1-6 ✅ (no numbering needed; headings corrected — see Lessons Learned)

**ch07 status:** Steps 1-6 ✅ (5 files, plan count verified against reading; instructions had a fully fictional exercise set — see Lessons Learned)

**ch08 status:** Steps 1-6 ✅ (6 files, not 7 planned — Ex 6 is a fallback hint with no unique code target; instructions had 4 fictional exercises + break/continue references to content the chapter never covers)

**ch09 status:** Steps 1-6 ✅ (4 files; numbered in Batch F; instructions were a fully fictional set — see Lessons Learned)

**ch10 status:** Steps 1-6 ✅ (4 files; numbered in Batch F; instructions were aligned — only word count + one outcome line fixed)

**ch11 status:** Steps 1-6 ✅ (5 files; no numbering needed; instructions were a fictional set; interlocking loop in reading fixed to pass word_dict)

**ch12 status:** Steps 1-6 ✅ (6 files; numbered in Batch G; Ex 1 hashability inline; two bash blocks importing demo solutions removed)

**Convention:** Print-only exercises include a whitespace-warning comment before `if __name__`.

**Turtle exercise convention (established in Batch B):** Turtle drawing can't be asserted by doctest, so turtle exercise files replace the doctest runner with a visual test block in `if __name__ == '__main__':` — the reading's test code plus `turtle.speed(0)` and `turtle.screen.exitonclick()` (matching the chapter's demo scripts). Arc-based exercises (ex04, ex05) include the chapter's `polyline`/`arc` helpers as working code (marked with a comment) since the exercises compose them. Turtle scaffold imports include both `left` and `right`.

## Lessons Learned

**2025-07-29 — Batch G (ch11 + ch12):** `6729a48`. 11 files; ch12 numbered 1-7 (Ex 1 hashability inline — REPL+VA, no file). ch11: ex01 value_counts_get (name per chapter demo; first-seen key order doctest + note), ex02 has_duplicates, ex03 find_repeats (doctests = reading's examples as literal dicts — avoids a value_counts dependency in the file), ex04 add_counters (2 derived doctests), ex05 is_interlocking (demo's doctest cases reused; **reading bug fixed**: the interlocking loop called is_interlocking(word) with one arg — impossible to satisfy; now passes word_dict). ch12: ex02 shift_word (cheer/7→jolly, melon/16→cubed verified by hand + audit), ex03 most_frequent_letters (prints — doctest encodes the reading's example; tie order = first-seen via stable sort, documented in docstring), ex04 build_anagram_dict (name matches demo; reading's printing loops referenced an undefined anagram_dict — added the explicit build line), ex05 word_distance, ex06 is_metathesis (core function design — the demo's find_metathesis_pairs is a whole program; apple/papel doctest case mirrors the demo's pair test), ex07 reducible (get_children + is_reducible with explicit word_set param — the demo's None-default loads words.txt, too heavy for a scaffold doctest; 4 doctests incl. zzzzz False). **Anti-spoiler leftovers found and removed:** two bash blocks in the ch12 reading ran `from chapter12.demo_tuples import ...` — the solution file — as the "test your function" command. Scaffolds have their own runners. **Instructions:** ch11 fictional set (and "anagram groups" is a ch12 exercise!); removed "sparse matrix" from outcomes (0 matches in reading); memoization kept (line 530). ch12 list was chapter-content topics (tuple assignment, min/max, frequency ranking, match) not the real exercises; anti-spoiler referenced a "ratio computation exercise" that doesn't exist anywhere. **Audit harness note:** references must be self-contained — a module-level `letters` in the ref source is invisible to the swapped-in function (NameError); keep helpers as locals.

**2025-07-29 — Batch F (ch09 + ch10):** `c97ab8c`. 8 files, both chapters numbered (5 unnumbered exercises each → 1-5, VA = Ex 1). ch09: ex02_head (no doctest — output depends on pg345_cleaned.txt; __main__ runs the example with a dependency comment), ex03/ex04 Wordle (doctest words chosen from words.txt so the reading's test loop also exercises them — check_word: emmet T / emote F (e at pos 5) / enemy F (e at pos 3) / bingo F (no e); check_word2: begum T / enzym T / benny F (no m) / emmet F — only 2 words survive all 3 guesses), ex05_monte_cristo. **Monte Cristo 223 verified**: case-sensitive `\b(pale|pales|paled|paleness|pallor)\b` on cleaned pg1184.txt = 223 (the reading's number); IGNORECASE = 226 (three 'Pale'-at-sentence-start lines) — doctest keeps the reading's spec (223) and the docstring + coaching document the 226 variant so neither behavior is a silent trap. ch10: 4 standard files; **902,728 total_length verified** against the chapter words.txt (113,783 words); ex04_reverse_sentence doctests from the reading (empty string + single word are the edge cases). **Instructions:** ch09 fully fictional (8 exercises: slicing/vowels/find+count/ROT13/palindrome/regex/email-URL — none in reading) + outcomes listed f-strings/enumerate/find()/match/findall (none covered) → rebuilt. ch10 aligned (Ex 6 'List methods exploration' = documented acceptable addition, kept); fixed word count 113,809→113,783 (verified) and removed `del`/`+`/`*` from outcomes (not covered). **Audit note:** my first reverse_sentence reference failed the audit (trailing space on single words) — scaffold doctest was right, reference was wrong (third time this pattern has bitten; the audit earns its keep). .gitignore: added pg345_cleaned.txt, pg345_cleaned_100_lines.txt, pg1184_cleaned.txt.

**2025-07-29 — Batch E (ch08):** `1ac3f23`. 6 files (plan said 7 — Ex 6 "uses_all from uses_only" is the fallback hint for Ex 5: "if you got stuck on the previous question, ask your coding assistant…"; same target function, no unique code → stays inline, Batch C precedent). Delivered: ex01/ex02/ex03 (the three uses_* outlines with 2 doctests each + "add at least one more doctest" note), ex04_spelling_bee (two functions: check_word 5 doctests, word_score 3 doctests incl. pangram bonus — 'cartload' = 8 letters + 7 = 15), ex05_composing_functions (uses_all-via-uses_only with working uses_only helper — the connection is argument swapping: uses_all(w, r) = uses_only(r, w)), ex07_uses_all_from_uses_any (working uses_any helper from the reading's Doctest section; VA-assisted). 22/22 doctests achievable. Search loop validated end-to-end from chapter08/ (words.txt is chapter-local; run from the chapter folder). **ch08 instructions audit:** 4 of 7 exercises fictional (logarithm table, bisection square root, Newton's method, in_order — original-book exercises not in this edition) + numbering off; break/continue appeared in Learning Outcomes, vocabulary, and Common Pitfalls but the chapter never covers them (replaced with accumulator pattern + case-sensitivity pitfall — uppercase 'ACDLORT' vs lowercase words). Solution-awareness line was ACCURATE here (demo contains exercise solutions) — unlike ch07; always verify the claim against the demo, don't assume.

**2025-07-29 — Batch D (ch07):** `83f13f6`. 5 files: ex01_hypotenuse (`hypot(a, b) -> float`, doctests derived — reading gave none; 3-4-5 and 5-12-13 pairs are exact in float), ex02_is_between (4 doctests from reading), ex03_ackermann (3 doctests; RecursionError note kept as plain text, not a doctest), ex04_is_power (4 doctests incl. the tricky `is_power(1, 17) -> True`), ex05_gcd (2 doctests). All 15 doctests verified achievable. **The ch07 instructions contained a fully fictional exercise set** (area of circle, distance, cylinder volume, BMI, factorial, fibonacci — none in the reading; the plan's 5 exercises were hypotenuse/is_between/ackermann/is_power/gcd). The drift extended beyond the exercise list: the Anti-Spoiler Policy, Common Pitfalls (`area(radius)` example, angle-units pitfall that doesn't belong to this chapter), Learning Outcomes (listed `sin`/`radians` — no trig in chapter), and the Solution-awareness line (claimed the demo contains exercise solutions — `demo_return_values.py` actually has `distance`/`factorial` from the reading's sections plus extras `circle_area`/`repeat_string`/`fibonacci`, no exercise solutions). Lesson: when an instruction file's exercise set doesn't match the reading at all, audit the WHOLE file (pitfalls, policies, outcomes) against the chapter, not just the exercise list.

**2025-07-29 — Phase 2 follow-up: VA coaching stubs filled in (ch04, 06, 07, 08, 11):** `184f5f6`. Phase 2 created "VA Exercises" sections in the instructions, but five chapters got title-only stubs (ch04: 5 entries, ch06: 4, ch07: 2, ch08: 2, ch11: 2) while the other 10 had full Prompt/Coach content. Original VA text recovered from git history (`git show 9a26738^:<reading>` — the pre-migration readings) and rewritten into the Prompt/Coach format; two removed code samples were restored (ch06 `countdown_by_two` bug — odd `n` never reaches the base case; ch07 functions referenced by name). ch07's reading was the only chapter where Phase 2 left no "ask your coding assistant" pointer — added one at the end of its Debugging section. Verified: all 16 chapters with VA content now have ≥1 pointer line in their reading.

**Doctest achievability audit method** (reuse in every batch with doctest scaffolds):
```python
import doctest, types, pathlib
p = pathlib.Path('chapterNN/exercises/exNN_name.py')
mod = types.ModuleType('audit')
exec(compile(p.read_text(), str(p), 'exec'), mod.__dict__)   # loads stub (docstring has doctests)
ref = <reference implementation>
impl = types.FunctionType(ref.__code__, mod.__dict__, ref.__name__)
impl.__doc__ = mod.__dict__['exNN_name'].__doc__             # keep scaffold doctests, use ref code
mod.__dict__['exNN_name'] = impl
for t in doctest.DocTestFinder().find(mod, 'audit'):         # run ALL returned tests,
    r = doctest.DocTestRunner(verbose=False).run(t)          # not just tests[0]
    assert r.failed == 0
```

**2025-07-29 — Batch C (ch06):** 4 files, not the 5 the plan listed — Ex 3 (recurse trace, answer in `<details>`) and Ex 4 (draw_tree exploration) are trace/demo exercises that stay inline (demo `draw_tree.py` is the file for Ex 4). Delivered: ex01_modulus_time (program scaffold, no doctest — `time()` output is non-deterministic; docstring says so), ex02_is_triangle (4 doctest cases from the reading's test list, incl. the degenerate 1/2/3 → Yes case), ex05_koch (turtle visual test block = reading's snowflake loop + speed/exitonclick), ex06_sierpinski (VA-generated exercise → minimal paste-target scaffold: module docstring + `# PASTE YOUR CODE HERE`, no function stub or `__main__` block — new convention for VA paste targets).

**Heading drift caught in ch06:** three reading headings had drifted from their content — "Exercise 5: Bisection method" contained the Koch curve; "Exercise 3: Recursive countdown" vs "Exercise 4: Stack diagram for recurse" were swapped relative to their content; "Exercise 6: Fractal tree" was the Sierpinski triangle. Renamed in reading + instructions (1:1 alignment preserved): Ex 3 = "Stack diagram for recurse", Ex 4 = "Fractal tree (draw_tree)", Ex 5 = "Koch curve", Ex 6 = "Sierpinski triangle".

**Degenerate-triangle subtlety (ex02):** the achievability audit first failed against my own reference (used `a + b <= c` → "No" for (1,2,3)); the reading's spec is strict greater-than, so the degenerate case (sum equals third side) prints "Yes". The scaffold doctest was right, the reference was wrong — re-check the reading's rule wording before trusting a "failing" audit result. Instructions carry the coaching note.

**2025-07-29 — Batch A follow-up audit (ex01, ex06 fixed):** Running the audit above against all six ch04 scaffolds found two doctests no correct solution could pass: ex01 `print_right` expected lines ended in column 32 (spec says 40 — the pre-Batch A reading example was also wrong, ending at column 35/36, and was removed in Batch A); ex06 `compute_change(67)` expected "2 nickels" (2q+1d+2n+2p = 72¢; correct greedy breakdown is 2q+1d+1n+2p = 67¢). Both fixed. ex02–ex04, ex09 verified achievable. Note: ex02's doctest specifies a *centered odd-width* pyramid (row i has 2i−1 chars), not the 1/2/3 right-aligned variant — it is achievable, just non-obvious; the doctest's expected output is the spec.

**Reading examples are not trustworthy specs:** when a reading example contains numbers/whitespace, re-derive them (coin math, column counts) before copying into scaffold doctests. The tracker's plan-table signatures are also unverified notes — the reading's test code is authoritative (ch05's `(t, ...)` turtle param did not exist).

## Batch Order (proposed)

Process chapters in small batches for separate commits:
- **Batch A:** ch04 (6 files) — warmup, simple functions
- **Batch B:** ch05 (5 files) — turtle exercises
- **Batch C:** ch06 (4 files) — recursion + turtle (plan said 5; Ex 3/4 stay inline)
- **Batch D:** ch07 (5 files) — return values
- **Batch E:** ch08 (7 files) — iteration + search (uses words.txt)
- **Batch F:** ch09 + ch10 (8 files) — strings, lists (needs numbering)
- **Batch G:** ch11 + ch12 (11 files) — dicts, tuples (needs numbering)
- **Batch H:** ch13 + ch14 (6 files) — text analysis, files
- **Batch I:** ch15 + ch16 (4 files) — OOP basics
- **Batch J:** ch17 + ch18 (12 files) — OOP advanced
- **Batch K:** ch19 (6 files) — Python extras
- **Batch L:** Final — numbering updates for ch09/10/12, README, global instructions

---

## Progress Table

> Updated as each chapter batch is completed. Check here first on context recovery.

| Batch | Chapter(s) | Files | Status | Notes |
|-------|-----------|-------|--------|-------|
| A | ch04 | 6 | ✅ | `2812296` + doctest fix `e4e7a74` (see Lessons Learned) |
| B | ch05 | 5 | ✅ | `05edb2f` |
| C | ch06 | 4 | ✅ | `7fd384d` — ex01, ex02, ex05, ex06 (see Lessons Learned) |
| D | ch07 | 5 | ✅ | `83f13f6` — instructions had a fully fictional exercise set (see Lessons Learned) |
| E | ch08 | 6 | ✅ | `1ac3f23` — 4 fictional exercises + break/continue refs removed (see Lessons Learned) |
| F | ch09+10 | 8 | ✅ | `c97ab8c` — ch09 instructions were fictional; Monte Cristo 223 + ch10 902,728 verified |
| G | ch11+12 | 11 | ✅ | `6729a48` — ch11 instructions fictional; ch12 bash demo-import blocks removed; interlocking loop fixed |
| H | ch13+14 | 6 | ☐ | |
| I | ch15+16 | 4 | ☐ | |
| J | ch17+18 | 12 | ☐ | Largest batch |
| K | ch19 | 6 | ☐ | |
| L | Final cleanup | — | ☐ | README, global instructions |

**Total new files:** plan counts are pre-content-verification estimates (Batch C delivered 4, not 5). Reconcile the final total in Batch L.

---

**Next Action:** Batch G DONE (`6729a48`). Continue (delegation active): **Batch H** (ch13 + ch14, 6 planned files). ch13: trigram Markov (n=3), bigram Markov (n=2), text generation (3) — data: words.txt, pg43.txt; NOTE: ch13 demo had the dr_jekyll.txt bug fixed in Human Review (main() calls clean_file first) — demo_text_analysis.py works now. ch14: replace all, add word, duplicate files (3) — data: pg345.txt, pg1184.txt, photos.zip. Verify readings first; audit instruction files WHOLE. After H: I (ch15+16, 4), J (ch17+18, 12), K (ch19, 6), L (final cleanup + tally + consolidated review summary).
