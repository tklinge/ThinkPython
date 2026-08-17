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
**Existing demo:** `demo_text_analysis.py` (contains solutions to all 3 exercises — verified)
**Data files:** `words.txt`, `pg43.txt` in chapter dir; exercises run on `dr_jekyll.txt`, which the chapter generates from `pg43.txt` via `clean_file`
**Numbered in Batch H** (was unnumbered; the unnumbered VA section — Phase 2 had only reworded it — replaced with the standard pointer, not an exercise)

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | Trigram counting | **CODE** | `ex01_trigram_counting.py` — `count_trigram(trigram: list[str]) -> None` + `process_word_trigram(word: str) -> None`; module-level `trigram_counter`/`window` (chapter's REPL-style API); doctests reset state via `.clear()` (see Lessons Learned); "said the lawyer" verified (20 occurrences, top trigram) |
| **2** | Markov with bigram keys | **CODE** | `ex02_markov_bigram_keys.py` — `add_trigram(trigram: list[str]) -> None`; reading's test loops now inline the 3-word window logic (originals called `process_word_trigram`, which counts trigrams instead of building `successor_map` — would never have filled the map); song `('half', 'a') → ['bee']` + all-single-element values verified |
| **3** | Text generation with bigram keys | **CODE** | `ex03_text_generation.py` — program scaffold (no doctest runner, no function stub — needs Exercise 2's `successor_map` state; ch06 ex01/ex06 precedent); docstring carries the 3-step loop + bonus trigram-key variant |

### chapter14 (3 files)
**Existing demo:** `demo_files_and_databases.py` (contains solutions to all 3 exercises — verified)
**Data files:** `words.txt`, `photos/` in chapter dir
**Renumbered 14-1/14-2/14-3 → 1/2/3 in Batch H**

| # | Name | Type | Notes |
|---|------|------|-------|
| 1 | Replace all | **CODE** | `ex01_replace_all.py` — `replace_all(old, new, source_path, dest_path) -> None`; no doctest (file I/O); `__main__` carries the reading's test as comments; output `'These images are from Lorem Picsum at https://picsum.images\n'` verified |
| 2 | Add word | **CODE** | `ex02_add_word.py` — `add_word(word: str, db: object) -> None`; no doctest (needs words.txt + shelve); shelve read-modify-write reminder in the stub comments (the "append to the existing value" hint alone would lead into the silent no-op); `db['opst']` 6-word list + all three "large anagram sets" the reading prints verified (5 such sets total) |
| 3 | Finding duplicate files | **CODE** | `ex03_duplicate_files.py` — `is_image` (3 doctests, case-insensitive `splitext`), `add_path` (shelve reminder in docstring), `walk_images`; exactly one duplicate pair in photos/ verified (jan-2023/photo1.jpg == mar-2023/photo2.jpg), `same_contents` → True |

### chapter15 (3 files)
**Existing demo:** `demo_classes_and_functions.py` (contains solutions to all 3 exercises — verified)
**Numbered in Batch I** (was unnumbered; the VA pointer paragraph at the top of ## Exercises stays unnumbered)

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | subtract_time | **CODE** | `ex01_subtract_time.py` — `subtract_time(t1: Time, t2: Time) -> int` (plan table wrongly said `-> Time`); doctests transcribed from the reading's outline; includes working `Time`/`make_time`/`time_to_int` helpers under a "Working helpers from the chapter's reading" marker (ch08 ex05 precedent); 3 doctests audited |
| **2** | is_after | **CODE** | `ex02_is_after.py` — `is_after(t1: Time, t2: Time) -> bool`; same helpers; doctests from the reading's outline; 3 doctests audited |
| **3** | Date class | **CODE** | `ex03_date_class.py` — `Date` class + `make_date`/`print_date`/`is_after` (name per the exercise text; the demo calls it `date_is_after` to avoid colliding with the Time version in one module); 4 derived doctests (attribute check, `1933-06-22` print, Sept-17 after June-22 → True) match demo behavior; audited |

### chapter16 (1 file)
**Existing demo:** `demo_classes_and_methods.py` (contains the exercise solution — verified)
**Numbered in Batch I** (Date class → Exercise 1; VA keeps its unnumbered pointer heading)

| # | Name | Type | Notes |
|---|------|------|-------|
| — | Ask a virtual assistant | VA | Skip (pointer heading stays unnumbered) |
| **1** | Date class with methods | **CODE** | `ex01_date_class_with_methods.py` — `Date` class stub; the reading's birthday1/birthday2 REPL examples became 5 module-level doctests in the scaffold's docstring (class-exercise pattern); audited via class swap |

### chapter17 (5 files)
**Existing demo:** `demo_classes_and_objects.py` (contains solutions to all 5 exercises — verified); `draw_shapes.py` (reading examples only, no exercise solutions)
**Numbered in Batch J** (was unnumbered; VA pointer paragraph at the top of ## Exercises stays unnumbered)

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | Line.__eq__ | **CODE** | `ex01_line_eq.py` — `__eq__(self, other: object) -> bool`; helpers: Point (with `__eq__` from the "Equivalence and identity" section) + Line; 11 doctests (reading's 4 comparisons + transitivity) audited |
| **2** | Line.midpoint | **CODE** | `ex02_line_midpoint.py` — `midpoint(self) -> Point`; doctests = reading's expected outputs (`Point(150.0, 0.0)`, `Point(0.0, 75.0)` — floats: true division is the spec) |
| **3** | Rectangle.midpoint | **CODE** | `ex03_rectangle_midpoint.py` — `midpoint(self) -> Point`; doctest = reading's example (`Point(80.0, 60.0)`) |
| **4** | Rectangle.make_cross | **CODE** | `ex04_rectangle_make_cross.py` — `make_cross(self) -> tuple[Line, Line]`; includes working `Line.midpoint` (Ex 2) + `translated`-based `make_points`/`make_lines`; derived doctests (len == 2, all Line) — reading's `print(lines)` had no expected output |
| **5** | Circle class | **CODE** | `ex05_circle_class.py` — Circle stub (`__init__`/`__str__`/`draw`); turtle visual-test `main()` (ch05 convention: reading's test code + `speed(0)` + `exitonclick`); no doctests (`print(circle)` output unspecified); `draw_circle` guide moved from reading into the docstring |

### chapter18 (7 files)
**Existing demo:** `demo_inheritance.py` (contains solutions to all 7 exercises — verified)
**Numbered in Batch J** (was unnumbered; VA pointer paragraph stays unnumbered)

| # | Name | Type | Notes |
|---|------|------|-------|
| **1** | Trick.find_winner | **CODE** | `ex01_find_winner.py` — `find_winner(self) -> int`; helpers: Card + Deck; doctests: reading's trick (index 2) + no-one-follows-suit (index 0, from demo) |
| **2** | PokerHand.has_flush | **CODE** | `ex02_has_flush.py` — `has_flush(self) -> bool`; working get_suit_counts/get_rank_counts helpers; doctests = reading's good/bad hands |
| **3** | PokerHand.has_straight | **CODE** | `ex03_has_straight.py` — `has_straight(self, n: int = 5) -> bool`; reading's outline preserved verbatim (pre-filled ace lines); doctests = reading's good/bad hands; note: the outline stores 0 for absent ace positions — implementations must filter to nonzero counts or the bad-hand doctest fails |
| **4** | PokerHand.has_straightflush | **CODE** | `ex04_has_straightflush.py` — includes working `has_straight` (Ex 3, demo version); doctests = reading's three hands incl. the straight-and-fl-but-not-same-cards trap |
| **5** | PokerHand.check_sets | **CODE** | `ex05_check_sets.py` — `check_sets(self, *need_list: int) -> bool`; `has_pair` given as working code (per the reading); doctests = reading's pair/bad/good hands |
| **6** | PokerHand.has_full_house | **CODE** | `ex06_has_full_house.py` — includes working `check_sets` (Ex 5); doctests = reading's boat/pair/good hands |
| **7** | Kangaroo (cautionary tale) | **CODE** | `ex07_kangaroo.py` — the (intentionally buggy) Kangaroo class + `main()` reproduction; **reading bug fixed**: adapted `contents: list \| None = None` + `self.contents = contents` crashed with AttributeError instead of demonstrating the mutable-default bug — restored `contents: list = []`; live run reproduces the narrated shared-pouch behavior |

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
| CODE exercises (new .py files) | TBD — plan estimated 75 (Batches C & E came in 2 under → 73 projected; 67 delivered so far); reconcile in Batch L |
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

**ch13 status:** Steps 1-6 ✅ (3 files; numbered in Batch H; VA section → pointer; instructions rebuilt — see Lessons Learned)

**ch14 status:** Steps 1-6 ✅ (3 files; 14-N → N renumbered in Batch H; instructions audited — duplicate VA heading + writelines/with outcomes removed — see Lessons Learned)

**ch15 status:** Steps 1-6 ✅ (3 files; numbered in Batch I; instructions: fictional VA entry + stale solution-awareness line + wrong mutable-defaults chapter ref fixed)

**ch16 status:** Steps 1-6 ✅ (1 file; numbered in Batch I; instructions: exercise list was chapter topics, not exercises — rebuilt to the single real exercise; `__mul__`/`__lt__`/`__repr__` outcomes removed; static-method pitfall corrected)

**ch17 status:** Steps 1-6 ✅ (5 files; numbered in Batch J; instructions had a fully fictional exercise set — see Lessons Learned)

**ch18 status:** Steps 1-6 ✅ (7 files; numbered in Batch J; Kangaroo reading bug fixed — mutable-default adaptation broke the exercise)

**ch19 status:** Steps 1-6 ✅ (6 files; numbered in Batch K; instructions rebuilt — topic-list exercise set replaced with the 6 real exercises + file refs; anti-spoiler `uses_none_set` → `uses_none`)

**Convention:** Print-only exercises include a whitespace-warning comment before `if __name__`.

**Convention (Batch H):** Doctests that reset module-level state use `.clear()` (mutation of the shared object) — never rebinding (`= {}`) — because doctest runs in a copy of the module's globals; a rebinding is invisible to the function under test and makes the doctest unpassable.

**Turtle exercise convention (established in Batch B):** Turtle drawing can't be asserted by doctest, so turtle exercise files replace the doctest runner with a visual test block in `if __name__ == '__main__':` — the reading's test code plus `turtle.speed(0)` and `turtle.screen.exitonclick()` (matching the chapter's demo scripts). Arc-based exercises (ex04, ex05) include the chapter's `polyline`/`arc` helpers as working code (marked with a comment) since the exercises compose them. Turtle scaffold imports include both `left` and `right`.

## Lessons Learned

**2026-08-17 — Batch L (final cleanup):** verification: 97/97 `.py` compile; all 73 scaffolds run (failures are stub-only — grep for "Error" in doctest output false-positives on `KeyError`/`TypeError` inside expected failure text; grep for `Traceback` instead); no `data/` refs remain outside `.pi/` history; all 73 `File:` refs in instructions resolve. Docs: README (Exercises column with per-chapter counts, structure block, tip reworded — scaffolds are in `exercises/`, demos hold solutions), global instructions (structure line + scaffold constraint), CHANGELOG entry `2026-08-17 — Structural Restructuring` (real date — note the tracker's 2025-07-29 stamps are session dates, the repo's actual clock is 2026-08), AGENTS.md inventory refreshed (13,526 reading lines, 73 scaffolds, 3 PNGs, chapter-local data) + running note. Review summary: `.pi/review-summary-restructuring.md` (per-chapter change table, 7 bug fixes, conventions, suggested review focus). **Phase 3 complete — stop point reached; awaiting bulk human review.**

**2025-07-29 — Batch K (ch19):** `173e443`. 6 files; ch19 numbered 1–6 (VA pointer stays unnumbered). ex01_uses_none (3 doctests verbatim from the reading's outline), ex02_can_spell (3 doctests; `from collections import Counter` import as a nudge), ex03_partition (working Card/Deck/Hand from the **ch19** reading — `add_card`/`pop_card`/`make_cards`, not ch18's `put_card`/`take_card`; deterministic 7-card doctest: `sorted(hands)` → `[0, 1, 2, 3]`, `hands[1]` → three Diamonds in insertion order, `hands[3]` → King of Spades), ex04_fibonacci (4 doctests: 0/1/10→55/20→6765), ex05_binomial_coeff (4 doctests: (10,4)→210, (5,0)→1, (0,1)→0, (6,3)→20 from the demo; module docstring quotes the original function **without its docstring** — a nested `"""` would terminate the module docstring), ex06_deck_str (doctest in the `__str__` stub's docstring; two-card deck prints `2 of Clubs\n10 of Diamonds`; 52-card test moved to the reading's pointer sentence). Reading: 6 headings numbered, outline/test blocks → pointers; kept the loop-based `uses_none`, original `fibonacci`, original `binomial_coeff`, original `__str__`, ch18 `partition` original, and the Ex 3 shuffled-deck test paragraph. **Instructions:** same misalignment pattern as ch13/15/16/17 — "Exercise 1: Ask a Virtual Assistant" collided with the unnumbered VA pointer; Exercises 2–7 were chapter *topics* (Set operations / Counter / List comprehensions / any-all / Named tuples / Doctests-and-unittests), not exercises. Rebuilt 1:1 + `File:` refs; anti-spoiler `uses_none_set` → `uses_none` (reading name is authoritative; demo uses `uses_none_set`). Solution-awareness line **verified accurate** (demo's Exercise solutions section has all 6) — always check, don't assume. Learning Outcomes/Common Pitfalls verified against the reading, kept.

**Audit harness note #5:** when swapping a *method* reference into a class, the FunctionType's globals must be `mod.__dict__` (not `ref.__globals__`) — otherwise the impl's `__module__` is `__main__`, DocTestFinder silently skips it, and the audit reports "0 doctests, all achievable" (a false pass). The ref code must then resolve its names in `mod.__dict__` (e.g. `defaultdict(Hand)`, not `defaultdict(mod.Hand)`). Caught when ex03/ex06 first audited as 0 doctests; re-ran with the fix → 6 + 2 doctests, all achievable.

**2025-07-29 — Batch J (ch17 + ch18):** 12 files. ch17 numbered 1–5; ch18 numbered 1–7. Both chapters' scaffolds carry working chapter classes as marked helpers (Point/Line/Rectangle; Card/Deck/Hand); composition chains: ex04-ch17 includes a working Line.midpoint, ex04-ch18 a working has_straight (demo version), ex06-ch18 a working check_sets.

**Kangaroo reading bug (ch18):** the adapted `__init__` was `contents: list | None = None` + `self.contents = contents` — with the default, `put_in_pouch` crashes with AttributeError, contradicting the section's own narrative (shared pouch, roo containing a reference to itself) which only holds for the original mutable-default `contents=[]`. Fixed the reading + scaffold to `contents: list = []`; verified by running the ex07 scaffold (both pouches print identical contents). Pre-existing content bug, not introduced by this pass — first reading-code bug of the restructuring (ch13's dr_jekyll fix was a demo, not reading) fix.

**ch17 instructions: fully fictional exercise set** (Rectangle class / contains / intersects / diagonal / shallow-vs-deep — chapter topics plus original-book exercises; the anti-spoiler's `clone`/`moved` exercises are also original-book). Rebuilt 1:1 + file refs. Also fixed: solution-awareness (draw_shapes.py has NO exercise solutions — checked the file, don't assume), the turtle pitfall (positive y goes DOWN on the turtle screen, matching the chapter's coordinates — the old text had it backwards), and the VA-entry collision.

**ch18 instructions:** the list was real but off-by-one ("Exercise 1: Ask a Virtual Assistant" + 8 entries vs the reading's unnumbered VA pointer + 7 exercises); renumbered + file refs. Dropped `dir()` from the MRO outcome (chapter uses `mro()` only — grep-verified); solution-awareness parenthetical listed reading classes (Card/Deck/Hand/BridgeHand) as if they were exercise solutions.

**has_straight subtlety (ch18 ex03):** the reading's outline stores `counter[1] = aces` and `counter[14] = aces` unconditionally — with no aces that inserts 0-valued keys at ranks 1 and 14. An implementation that checks consecutiveness over ALL keys (not just nonzero counts) finds a false 1-2-3-4-5 "straight" in the bad hand; the doctests catch it. Coaching note added to the instructions.

**Audit harness note #4:** `types.FunctionType(ref.__code__, ...)` does NOT inherit `__defaults__` — a reference with default args (has_straight's `n=5`) needs `impl.__defaults__ = ref.__defaults__` or the audit fails with a spurious TypeError.

**2025-07-29 — Batch I (ch15 + ch16):** `7a7c7a3`. 4 files. ch15 numbered 1–3 (subtract_time, is_after, Date class — doctests transcribed from the reading's outlines or derived from its specs; ex01/ex02 include working `Time`/`make_time`/`time_to_int` helpers under a "Working helpers from the chapter's reading" marker — ch08 ex05 precedent). ch16: Date class with methods — the reading's birthday1/birthday2 REPL examples became module-level doctests in the scaffold's docstring (class-exercise pattern; audited by swapping the reference class into `mod.__dict__` before `DocTestFinder.find()`).

**Name collision:** the exercise text names the date-comparison function `is_after` (same name as ch15 Ex 2, but a different file — fine); the demo names it `date_is_after` to avoid colliding with the Time version in one module. Scaffold follows the reading (exercise text is authoritative); demo name unchanged.

**ch15 instructions:** "Exercise 1: Ask a Virtual Assistant" collided (the ch15 reading has an unnumbered VA pointer paragraph, not a VA exercise) — removed from the numbered list, rebuilt 1:1 with file refs. Solution-awareness line rewritten (the demo contains all three exercise solutions, not "(Time, Date classes)"). "Mutable defaults: Not introduced until Chapter 18" was wrong (no chapter covers mutable default args — grep-verified) — reworded without the chapter reference.

**ch16 instructions:** the exercise list was chapter *topics* (convert functions to methods / `__init__` / `__str__` / operator overloading / type-generic programming — the last has no section at all); rebuilt to the single real exercise + file ref. Anti-spoiler referenced a `Time.__add__` exercise and an `__str__` exercise that don't exist. Outcomes: `__mul__`/`__lt__` dropped (chapter covers only `__add__`), `__repr__` outcome dropped (never mentioned). Pitfall "Static vs instance methods: Not covered in this chapter" was wrong — the Static methods section exists; reworded.

**2025-07-29 — Batch H (ch13 + ch14):** `e06673c`. 6 files. ch13 (numbered 1–3; the unnumbered VA section had been only reworded in Phase 2 — replaced with the standard pointer, keeping the setdefault + Markov prompts and the "larger scale" curiosity hook): ex01_trigram_counting (two functions, module-level `trigram_counter`/`window` — the chapter's REPL-style API), ex02_markov_bigram_keys (`add_trigram`; the reading's test loops now inline the 3-word window — the originals called `process_word_trigram`, which counts trigrams rather than building `successor_map`, so `successor_map` would never have filled), ex03_text_generation (program scaffold, no doctest runner — needs Exercise 2's state; ch06 ex01/ex06 precedent). ch14 (14-N → N): ex01_replace_all, ex02_add_word, ex03_duplicate_files (is_image doctests).

**Doctest convention — module-level state (new, ch13 ex01/ex02):** doctest runs function tests in a *copy* of the module globals. `>>> trigram_counter = {}` rebinds the test-local name; the function keeps mutating the original dict, so state-rebinding doctests are unpassable by ANY correct answer. Use `>>> trigram_counter.clear()` (mutation of the shared object). Caught by the achievability audit — the scaffolds as drafted in the prior session would have shipped broken.

**Shelve copy trap (ch14 ex02/ex03):** `db[key].append(word)` mutates a *copy* of the stored list — silently a no-op. The reading's "Storing data structures" section already teaches the read-modify-write fix, and the scaffolds now carry a one-line reminder in their "append to the existing value" hints (which would otherwise lead a learner straight into the trap). My verification reference hit the same trap (db['opst'] → ['opts'], no duplicate pair) before I realized — third occurrence of reference-implementation bugs beating scaffold bugs; the reading's expected outputs all verified correct once the reference used read-modify-write.

**Fact verification (all claims verified against real data):** "said the lawyer" is the top trigram in dr_jekyll.txt (20; identical result with and without the `if word:` guard); song `('half', 'a') → ['bee']` with no multi-successor bigram; `db['opst']` → exactly the reading's six words; the three "large anagram sets" printed in the reading all exist (5 total); replace_all output matches the reading's expected string; photos/ contains exactly one duplicate pair (jan-2023/photo1.jpg == mar-2023/photo2.jpg), `same_contents` → True.

**ch13 instructions: fully fictional set** (Ex 2–6 were reading *topics* — word frequency, most common words, random word selection, Markov analysis, random text generation — not exercises; and "Exercise 1: Ask a Virtual Assistant" collided with the reading's new Exercise 1). Rebuilt 1:1 (1 trigram / 2 bigram keys / 3 generation) with file refs + verified capstones. Rest-of-file audit fixes: outcome `random.randint` → weighted `random.choices` (reading uses `choices`, never `randint`); pitfall `readline` removed (never used); solution-awareness line verified against the demo (it contains all three exercise solutions, labeled); Environment Defaults now notes `dr_jekyll.txt` is generated from `pg43.txt`.

**ch14 instructions:** the prior session had already replaced the fictional Ex 2–6; this session removed the leftover duplicate `### Exercise 1: Ask a Virtual Assistant` heading, dropped the `writelines()` and `with`-statement outcomes (chapter never uses either — grep-verified), reworded the "file not closed" pitfall (chapter closes explicitly, no `with`), fixed the anti-spoiler reference ("the chapter's setdefault discussion" is a ch13 topic; ch14 teaches shelve read-modify-write), and added the Shelve mutation pitfall.

**Audit harness note #2:** when a reference function calls a sibling from the same file (`process_word_trigram` → `count_trigram`), swap in ALL dependent references — a stub sibling makes the audit fail for the wrong reason.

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
| H | ch13+14 | 6 | ✅ | `e06673c` — ch13 numbered + VA section → pointer; doctest `.clear()` convention; shelve trap documented in scaffolds + instructions; both instruction sets rebuilt/audited |
| I | ch15+16 | 4 | ✅ | `7a7c7a3` — ch15 numbered + helpers-in-scaffold pattern; ch16 module-docstring doctests for class exercise; both instruction sets rebuilt (topic-lists, not exercises) |
| J | ch17+18 | 12 | ✅ | `cc2cf93` — largest batch; Kangaroo reading bug fixed (mutable default); 80/80 doctests audited; both instruction sets rebuilt |
| K | ch19 | 6 | ✅ | `173e443` — ch19 numbered 1–6; instructions rebuilt (topic-list set); 21/21 doctests audited; solution-awareness line verified accurate | 
| L | Final cleanup | — | ✅ | verification (97 files compile, 73 doctest runs, data/ scan clean, 73/73 `File:` refs resolve); README Exercises column + structure + tip; global instructions scaffold convention; CHANGELOG `2026-08-17 — Structural Restructuring`; AGENTS.md inventory + running note; review summary at `.pi/review-summary-restructuring.md` |

**Total new files:** plan counts are pre-content-verification estimates (Batch C delivered 4, not 5). Reconcile the final total in Batch L.

---

## Batch K State (ch19) — checkpoint 2025-07-29 (machine reboot, mid-batch)

> **Completed 2025-07-29** — `173e443`. This section was a mid-batch checkpoint; the batch finished per its remaining steps. See Lessons Learned (Batch K) for outcomes.

**Uncommitted on disk:** `chapter19/exercises/ex01_uses_none.py`, `ex02_can_spell.py`, `ex03_partition.py`, `ex04_fibonacci.py` (4 of 6 files written; untracked in git — they survive the reboot). NO changes yet to the reading, the instructions, or anything else.

**Verified this session (analysis done — do not redo):**
- Reading has 7 unnumbered `### Exercise:` headings: VA pointer + 6 CODE (lines ~1083-1246 of `chapter19/reading-19-python-extras.md`). Number 1-6; VA stays unnumbered.
- `demo_python_extras.py` contains an **Exercise solutions** section with all 6 solutions (`uses_none_set`, `can_spell`, `PokerHand.partition`, `fibonacci`, `binomial_coeff`, and the list-comp `Deck.__str__`) → the instructions' Solution-awareness line is ACCURATE (verify, don't assume — this one checks out).
- **ch19 instructions misaligned** (same pattern as ch13/15/16/17): "Exercise 1: Ask a Virtual Assistant" collides with the reading's unnumbered VA pointer; Exercises 2-7 are chapter *topics* (Set operations / Counter / List comprehensions / any-all / Named tuples / Doctests and unittests), not the real exercises. Rebuild 1:1 with `File:` refs. Also: Anti-Spoiler calls the first exercise `uses_none_set` — the reading names it `uses_none` (demo uses `uses_none_set`); fix the name. Learning Outcomes and Common Pitfalls (set-of-strings, Counter subtraction, comprehension side effects, any/all short-circuit, defaultdict key creation) all verified against the reading — keep.
- ch11's memoization technique (needed for Ex 5): module-level `known` dict (reading lines 529-552), not a parameter. Demo's `memo: dict | None = None` param is the demo's choice; scaffold follows ch11 pattern, doctests accept either.

**Design decisions (already made; ex01-ex04 already written accordingly):**
- **ex01_uses_none.py** — `uses_none(word: str, forbidden: str) -> bool`; 3 doctests verbatim from reading outline (banana/xyz→True, apple/efg→False, ''/abc→True). Loop-based original stays in reading as spec context.
- **ex02_can_spell.py** — `can_spell(letters: str, word: str) -> bool`; 3 doctests from reading outline (belt T, late T, beet F). Includes `from collections import Counter` import (nudge, allowed).
- **ex03_partition.py** — working helpers Card/Deck/Hand from the **ch19 reading** (ch19 variants: `add_card`/`pop_card`/`make_cards`/`shuffle` — NOT ch18's `put_card`/`take_card`), marked "Working helpers from the chapter's reading". Stub `PokerHand(Hand).partition(self) -> dict`. Deterministic 7-card doctest (suits 0,0,1,1,1,2,3): `sorted(hands)` → `[0, 1, 2, 3]`; `hands[1].cards` → `['3 of Diamonds', '7 of Diamonds', 'Queen of Diamonds']` (insertion order); `hands[3].cards` → `['King of Spades']`. Spec = dict keyed by suit index (per reading outline's docstring). Achievable by demo solution (`defaultdict(Hand)` + `return dict(hands)`).
- **ex04_fibonacci.py** — `fibonacci(n: int) -> int`; doctests 0→0, 1→1 (from reading's original function), 10→55, 20→6765 (reading's test comments).
- **ex05_binomial_coeff.py (TO WRITE)** — `binomial_coeff(n: int, k: int) -> int`; keep reading's original docstring (n:/k: lines) + 4 doctests: (10,4)→210 (reading), (5,0)→1, (0,1)→0, (6,3)→20 (from demo). Module docstring: reading's original function verbatim + "nested conditional expressions" + "memoize as in Chapter 11".
- **ex06_deck_str.py (TO WRITE)** — working Card + Deck helpers (ch19 reading versions) with `__str__` as the stub (marked: helpers are not part of the exercise, `__str__` IS); keep `make_cards` working. Doctest: `Deck([Card(0, 2), Card(1, 10)])` printed → `2 of Clubs\n10 of Diamonds`. Reading's 52-card `print(deck)` test → mention in pointer sentence, not in doctest.

**Remaining Batch K steps (in order):**
1. Write `ex05_binomial_coeff.py`, `ex06_deck_str.py`.
2. Reading: number headings `### Exercise 1: Set-based \`uses_none\`` … `### Exercise 6: Deck \`__str__\` with list comprehension` (VA stays `### Exercise: Ask a Virtual Assistant (topics exploration)`). Replace outline/test code blocks with pointer lines (ch18/ch15 format: "Open [`exercises/exNN_name.py`](exercises/exNN_name.py) and complete the X."). KEEP in reading: the loop-based `uses_none` (Ex 1 spec context), the original `fibonacci` (Ex 4), the original `binomial_coeff` (Ex 5), the original `__str__` (Ex 6), the ch18 `partition` original (Ex 3), the Ex 3 "create a deck, shuffle it…" test paragraph.
3. Instructions: rebuild Exercise Handling 1:1 (VA section kept — VA 1 topic exploration + VA 2 unittest.main — drop the numbered "Exercise 1: Ask a Virtual Assistant" entry); 6 exercises with `File:` refs + coaching (Ex 3: guide toward defaultdict keyed by suit; Ex 5: conditional expression + ch11-style memo; Ex 6: target shape `\n`.join of a generator over self.cards — hint, not solution); fix anti-spoiler `uses_none_set` → `uses_none`.
4. Verify: py_compile + import smoke on all 6; **doctest achievability audit on ALL 6** (all have doctests). Ex 5 audit ref must be self-contained for the harness (use a closure or function-attribute memo; or copy `__defaults__` — see Lessons Learned harness notes #2/#4). Ex 3 audit ref: `defaultdict(Hand)` loop + `return dict(hands)` (must be the real `Hand` from the loaded module — swap in the ref bound to `mod.__dict__`).
5. Commit the whole batch (single commit, `Phase 3 Batch K: ...`).
6. Update tracker (Progress Table row K, ch19 status line, Lessons Learned entry) + Next Action → **Batch L** (final cleanup + tally + consolidated review summary for bulk human review).

---

## Batch L State — checkpoint 2025-07-29 (user restart; nothing uncommitted)

> **Completed 2026-08-17** — all six remaining steps done; review summary at `.pi/review-summary-restructuring.md`. Phase 3 is complete; the pass is ready for bulk human review (per the Mode note, that is the stop point).

**Done (verified this session):**
- Step 1: `py_compile` on all 97 `.py` files — all pass.
- Step 2: doctests run on all 73 exercise files — all run cleanly; failures are stub-only (Expected nothing / stub `None`/`{}` returns, incl. ch12 ex07, ch15 ex03, ch16 ex01, ch19 ex03 — confirmed no real tracebacks).
- Step 6: `data/` reference scan — no stray refs in readings/instructions/README; only historical mentions in `.pi/` docs and the stale AGENTS.md inventory (updated in step 7).
- Tally: **73 exercise files delivered** (plan estimated 75; Batches C & E came in 2 under: ch06 Ex 3/4 inline, ch08 Ex 6 inline). Per-chapter: ch04=6, ch05=5, ch06=4, ch07=5, ch08=6, ch09=4, ch10=4, ch11=5, ch12=6, ch13=3, ch14=3, ch15=3, ch16=1, ch17=5, ch18=7, ch19=6.

**Remaining (in order):**
1. **README:** chapter table — add an Exercises column or note (16 chapters have `exercises/` dirs; ch02/03/20 have none); Repository Structure block — add `exercises/exNN_name.py` line; the "Tip" line about demo scripts containing scaffolds is now partly stale (scaffolds live in `exercises/`, demos contain *solutions*) — reword.
2. **Global instructions (`.github/copilot-instructions.md`):** Structure list — add `chapterXX/exercises/exNN_name.py — exercise scaffolds (doctests, `# YOUR CODE HERE` stubs)`; Project Constraints — "Demo scripts contain solutions" line is still true, add the scaffold convention (scaffolds have doctests + stubs; solutions only in demos; never leak demo solutions into scaffold files).
3. **CHANGELOG:** add an entry for the Phase 3 restructuring (73 scaffold files, numbering, instruction rebuilds, bug fixes: ch13 dr_jekyll, ch11 interlocking loop, ch18 Kangaroo mutable default, ch06 headings) — check the existing `2026-08-13 — Full Release` entry first to decide whether to amend or add above it.
4. **AGENTS.md:** add the restructuring-pass entry + update the stale inventory (data files now chapter-local; 73 exercise files; the `data/` row).
5. **Consolidated review summary** (per Mode note) — one doc for bulk human review: per-batch highlights, all reading changes (numbering, pointer lines, bug fixes), instruction rebuilds, conventions established. Suggest `.pi/batch-L-review-summary.md` or similar; keep it a review aid, not canon.
6. Update tracker (Progress Table row L ✅, Next Action) + final commit.

**Next Action:** None — Phase 3 (Batches A–L) complete, and the scaffold review is complete too (2026-08-17): Pass 2 simulation on the 6 suggested exercises (6/6 solvable, all doctests pass with straightforward solutions) + Kangaroo/interlocking/song-loop bug-fix spot-checks + coaching check. Results logged in AGENTS.md ("Human Review Results — Restructuring Pass"). **The restructuring is closed.**

**Review results (2026-08-17):** ch04 ex02 (triangle) ✅ — doctest expects 3/2/1 leading spaces, the "natural" 2/1/0 fails first try (minor ugh; whitespace note covers it, doctest is spec). ch07 ex03 (Ackermann) ✅. ch11 ex05 (interlocking) ✅ — capstone loop runs from chapter11/, 82 words, `word_dict` fix confirmed. ch13 ex02 (Markov bigram keys) ✅ — song loop reproduces `('half','a') → ['bee']`, all single-element. ch18 ex03 (has_straight) ✅ — zero-count trap real, filter-to-nonzero passes 6/6. ch19 ex05 (memoized binomial) ✅ — ch11-style module-level memo works. Kangaroo ex07 run: shared-pouch behavior reproduces verbatim vs the reading. No issues logged.
