# PUBREPORT — publish-safety pass on this repository

**Run:** 2026-11-21, single agent, working tree only. **Nothing was pushed.**
Six commits on `main`: `8548535` (examples runnable from a fresh clone), `b66cbe4` (ch04 reference
solutions + `arcade_screen` doctests), `5cc84bc` (README front door + `LICENSE.md`), `3ead37f` and
`acdffd2` (this report + one count made exact), `f45a0a4` (long lines + the verification checklist).

## 30-second summary

I ran the whole check set on clean clones and fixed what was actually broken rather than
re-theming anything. Three defects were real: one example program could not be imported
(it called `input()` at module level), **four examples crashed on a fresh clone** because
they read generated data files nobody commits, and **chapter04 had no `## Reference
Solutions` section** — the only chapter with doctested scaffolds whose AI coach had no
solution awareness, which is a hole in the repo's central idea. All three are fixed and
verified: 42/47 example files pass their doctests with zero failures (the other 5 are
turtle/graphical — 2 of them pass, 3 have no doctests), 65 of 80 exercise scaffolds
verify against their reference solutions with zero failures, links and concept boundaries
come back clean, and every reading's attribution is correct. I also added the `LICENSE.md`
the repo claimed to have ("MIT per-file" with no per-file headers and no license file) and
wrote the README front door: design note, 5-minute path (every command run first), honest
status.

**The one thing that is not publishable yet is not in the code:** the work is not on
GitHub. See `## Needs Titus` item 1 — the public URL currently serves Allen Downey's
upstream notebooks, not this edition.

## What I verified (command → result)

Every command below was run on `main` and, except where noted, again in a fresh
`git clone` into `/tmp`.

| Check | Command | Result |
|---|---|---|
| Syntax | `python3 -m py_compile` over every `.py` | **128/128 OK** (Python 3.14.4) |
| Example doctests | `python3 -m doctest <file>` from each chapter folder | **42 pass, 0 fail**, 5 skipped as GUI-import; of those 5, `world_builder.py` (23 tests) and `arcade_screen.py` (21 tests) pass when run directly, so **44/47 example files pass**. `shapes_kit.py`, `snail.py`, `fractal_tree.py` are pure turtle drawing — no pure functions, no doctests |
| Examples actually run | each example executed with piped stdin | all non-GUI examples exit 0; 4 failures found and fixed (see below); 5 need a display |
| Scaffold ↔ reference solutions | new harness: import the scaffold (the spec), then exec the chapter's `## Reference Solutions` into its namespace (plus earlier exercises' solutions) and run the scaffold's doctests against that | **65 PASS / 0 FAIL**, 11 scaffolds with no doctests by design (turtle, REPL-only, print-only), 3 references that are prose/approach by design, 1 meta-exercise with no reference to write |
| Links | every relative markdown link in all 26 `.md` files | **0 broken.** 14 remaining greps are pattern text: `exNN_name.py` in README/AGENTS structure blocks, `example.py` inside traceback transcripts (ch04, ch06), `ThinkPython/` in the structure diagram, `../chapterXX/...` in prose about link syntax |
| `File:` refs | every backticked `examples/…` / `exercises/…` ref in the 20 instructions files | **all resolve.** ch03 is the only chapter writing them root-relative (`chapter03/exercises/…`); the other 19 use chapter-relative — both resolve, left as-is |
| Concept boundaries | `grep -P "(?<![\w'\"\-])f['\"]"` on ch02–13, `dict`/`.items()` before ch11, `set(`/`.add(`/`frozenset` before ch19, `turtle` before ch05 | **clean — zero violations** (no code changes needed) |
| ch19 test suite | `cd chapter19/examples && python3 -m unittest test_word_extras` | **18 tests OK.** Note: bare `python3 -m unittest` from `chapter19/` collects **0** tests — the repo's own checklist command silently passes |
| Attribution | all 20 `reading-*.md` | **all 20 end with `## Attribution`**; each book-derived chapter cites the correct offset (repo N = book N−1), the CC BY-NC-SA link, and the code-license line. No changes needed |
| README commands | each of the four 5-minute commands | run from a clean clone before being written down |
| Generated data files | regenerated `pg345_cleaned.txt` and `dr_jekyll.txt` from the committed `pg345.txt` / `pg43.txt` | **byte-identical** to the ones the readings' REPL steps produce (`cmp` clean) |

## What I changed

### `8548535` fix(examples) — make every example runnable from a fresh clone

- **`chapter03/examples/pizza_party_planner.py`** called `input()` at module level and had
  no `if __name__ == "__main__":` guard — the only example in the repo like it, against the
  repo's own convention. Importing it blocked on stdin, so `python3 -m doctest` on it died
  and an assistant opening it got an interactive hang. Work moved into `main()` behind the
  guard, matching `chapter02/examples/mission_control.py`. Output unchanged.
- **`chapter09/examples/dracula_report.py`** and **`chapter13/examples/{top_words_report,
  vocabulary_stats,markov_pipeline}.py`** read `pg345_cleaned.txt` / `dr_jekyll.txt`, which
  are generated-and-gitignored, so they raised `FileNotFoundError` on a fresh clone — while
  the committed `pg345.txt` / `pg43.txt` sources sat in the same folder. Each now runs the
  reading's own cleaning step (`is_special_line` + `clean_file`) before reporting, prints
  one line saying so, and the regenerated files are byte-identical to the reading's.
  Generated files stay out of git; `.gitignore` untouched.

### `b66cbe4` docs(ch04) — the missing `## Reference Solutions`, plus doctests for `arcade_screen.py`

- **chapter04 had no `## Reference Solutions`.** Every other chapter with scaffolds has one;
  the file even said "the exercise solutions live only in the learner's scaffold doctests",
  which is the opposite of the design (the coach is supposed to check against a private
  reference). Wrote all six solutions to the scaffold doctests as the spec and verified them
  by running those doctests against them. `## Solution awareness` now points at the section.
- **Exercise 4 (`bottle_verse`) is not solvable with chapter-4 concepts.** `1 bottle` and
  `No more bottles` require a choice, and `if` is chapter 6. Verified empirically: the
  always-plural version passes the `n = 3` example and fails only the `n = 1` one. Said so
  plainly in the agent-only file (get `n = 3` green now, revisit after chapter 6) and in one
  line of the scaffold's docstring, so a learner with a red doctest knows why.
- **`chapter17/examples/arcade_screen.py`** was the repo's only example with no method
  docstrings and no doctests, while its sibling `world_builder.py` is the repo's own
  gold standard. Docstrings + doctests for the pure surface (21 tests passing). No drawing
  code changed; the y-flip comment is preserved.

### `5cc84bc` docs(readme) — front door, and a real `LICENSE.md`

- **`LICENSE.md` added.** The README claimed "MIT License (per-file)"; there was no license
  file and no per-file header in any `.py`. Now: MIT for the code/coaching files this
  adaptation adds, CC BY-NC-SA 4.0 for adapted prose, plus an explicit note on what the
  chapter `*.txt` files are (Project Gutenberg copies, upstream's `words.txt`, book figures).
- **Design note** high on the README: what keeps the tutor from answering (agent-only
  `## Reference Solutions`, doctests as executable spec, per-exercise Socratic flows,
  concept boundaries, examples that never contain solutions) — and the caveat in the same
  section, that these are prompt-level guardrails, not enforced sandboxing.
- **"Try It in 5 Minutes"** (4 commands, each run first) and an honest **Status** line that
  names the nine chapters whose example retheme is still pending.

### `f45a0a4` style — long lines and an honest checklist

- 15 lines over 88 characters wrapped in the ch05/ch10–ch17 examples (prints, two signatures, one
  assignment, one docstring), re-verified after. One line left long on purpose: a doctest in
  `chapter14/exercises/ex01_replace_all.py`, because scaffold doctests stay byte-stable — that is what
  the reference solutions are synced against.
- `AGENTS.md`'s verification checklist now states the two things this pass had to rediscover: the
  `unittest` command that actually collects tests (the old one silently collected **zero**), and the
  scaffold-vs-reference method, including the class-rebinding trap.

## Decisions (with reasoning)

1. **Regenerate rather than commit.** Making the four data-hungry examples clean the book
   file themselves keeps the repo lean, keeps `.gitignore` policy, and re-teaches the
   reading's cleaning step in real code. Verified byte-identical, so it cannot drift.
   `encoding='utf-8'` added to `open` — otherwise the PG texts crash on a cp1252 default.
2. **No `os.path.exists` guard** in ch09/ch13 examples even though it would be the
   shortest fix: `os.path` is chapter-14 vocabulary and the repo's hard rule is that
   examples don't reach ahead. Unconditional clean-then-read uses only taught constructs.
3. **ch04's reference solutions use `if`.** Unavoidable for `bottle_verse`; the alternative
   (bool arithmetic like `"s" * (n != 1)`) is worse than the boundary break. Handled by
   naming the boundary explicitly and sequencing the coaching, not by hiding it.
4. **Left the tuple in ch04 Exercise 9's doctest** (`compute_elapsed` returns `(1, 15)`), eight
   chapters before tuples are taught. The reading previews it deliberately ("The function returns the
   elapsed time as two values at once — a tuple — so write `return (minutes, seconds)`. You'll learn
   more about tuples in Chapter 12"), so it is a documented reach-ahead rather than an oversight.
   I now think the preview is unnecessary — see `## Elaborating: the chapter-4 tuple`.
5. **Did not run the 9 remaining example-retheme batches.** This pass was scoped to
   "is it safe to publish"; re-theming 9 chapters is cosmetic, touches ~25 files and every
   cross-reference, and would have made the publishable diff much harder to review. It is
   listed under `## Not done`.
6. **Left ch03's root-relative `File:` refs alone** (the other 19 chapters are
   chapter-relative): both resolve, and normalizing 5 lines vs 75 is a wash either way.

## Needs Titus

1. **🔴 The work is not on GitHub, and the public URL serves upstream content.**
   `git branch -vv` shows `main` has **no upstream**, and `git ls-remote` + the GitHub API
   agree: `tklinge/ThinkPython` has exactly one branch, **`v3` at `19cb35f` ("Updating the
   zip file", Allen Downey, 2026-03-08)**, which is GitHub's default for that fork. The
   served file list is `ThinkPython3Notebooks.zip`, `chapters/`, `thinkpython.py` — i.e.
   Downey's notebook edition. **Your edition — 200 commits ahead of that one server-side
   branch — exists only on this laptop.** So
   `application/links.md`'s "already public and clean (verified 2026-11-21) — no action
   needed; use the URL" is not true, and a reviewer clicking it sees the upstream repo, not
   your edition. I did not push (rule: never push; also no GitHub credentials here). The
   fix is yours: `git push -u origin main`, then set the default branch to `main` on GitHub
   (and decide whether `v3` should stay or be deleted). Until then, do not cite the URL.
   This is also why the earlier sweep believed the repo "already public" — it checked
   `origin/main..HEAD`, a ref that does not exist, and the error was swallowed by `2>/dev/null`.
2. **License wording to confirm.** I wrote "Copyright (c) 2026 Titus H. Klinge" (first commit
   by you: 2026-06-20) and MIT-for-code / CC-BY-NC-SA-for-text, mirroring what the README
   already claimed. Check the year, the name form, and whether you want the *prose* under
   CC BY-NC-SA only (as now) or the whole adaptation under one license.
3. **Do the generated book files stay out of git?** My fix makes that policy work. If you'd
   rather a reviewer not wait ~1 s for cleaning, un-ignore `pg345_cleaned.txt`,
   `pg1184_cleaned.txt`, `dr_jekyll.txt` (~3.6 MB, same license as their sources) and I'll
   drop the `clean_file` calls instead.
4. **`ch04/exercises/ex09_elapsed_time.py` returns a tuple** — eight chapters before tuples are
   taught. Elaboration and four options with costs: `## Elaborating: the chapter-4 tuple`. My
   recommendation is **B** (return total seconds); it is a learner-visible spec change, so I have not
   made it.
5. ~~Cosmetic nits~~ **done in `f45a0a4`**: 15 lines over 88 characters wrapped across the
   ch05/ch10–ch17 examples (verified after), and `AGENTS.md`'s verification checklist now records the
   correct `unittest` invocation — running it from `chapter19/` discovers **zero** tests and exits 0,
   which is a false green. One line stays long on purpose (`chapter14/exercises/ex01_replace_all.py:29`,
   inside a doctest: scaffold doctests stay byte-stable because the reference solutions sync to them).
6. **Interactive examples still print an `EOFError` traceback on Ctrl-D** (`backpack.py`,
   `guess_the_number.py`, `merch_stand.py`, `leap_year.py`, `collatz_counter.py`), and the same for
   typing letters where a number is wanted. **I did not add `try`/`except`, deliberately:** the first
   place this book uses `try`/`except` is the chapter-14 examples (`load_config.py`,
   `find_duplicates.py`, `word_counter_shelf.py`), and every crashing example sits in ch03–ch10, so a
   graceful handler there would break the concept-boundary rule the repo is built on. `backpack.py`
   now explains this in its docstring instead. If you want the tidy version anyway, the honest fix is
   a short "handling input errors" aside in the reading first — say the word and I'll draft it.
   Related observation: **no reading ever teaches `try`/`except`, yet 7 examples from ch14 onward use
   it** (`chapter16`, `chapter19` too). Worth a two-paragraph aside in the ch14 reading.
7. **`backpack.py` commands are two-step** (`take`, then a `Loot:` prompt); `take lantern` reports
   "Unknown command". `command.split()` would accept both, and `split` is chapter-9 vocabulary so it
   stays in bounds for a chapter-10 example. Not done — it changes the interaction the ch10 reading
   describes ("the `take`/`toss`/`grab`/`where`/`gems`/`have` commands"), so it's your call.
## Elaborating: the chapter-4 tuple

*Prompted by "we should consider updating — elaborate" (2026-11-21).*

`chapter04/exercises/ex09_elapsed_time.py` (repo ch04 = book Ch. 3, Functions) asks the learner to
write:

```python
def compute_elapsed(start_min: int, start_sec: int,
                    end_min: int, end_sec: int) -> tuple[int, int]:
    ...
    return (difference // 60, difference % 60)
```

Repo chapter 12 is where tuples are taught — eight chapters later. The reading does signpost it
("so write `return (minutes, seconds)` … You'll learn more about tuples in Chapter 12"), so nothing is
accidental. Three things I checked that bear on whether to keep it:

1. **It is not upstream fidelity.** I unpacked the upstream 3e notebooks from this fork's own git
   history (`3bd5072:chap03.ipynb`, book Ch. 3). Downey's Ch. 3 exercises are exactly four:
   `print_right`, `triangle`, `rectangle`, `bottle_verse`. There is **no** elapsed-time exercise, and no
   change-dispensing one either — those are additions this adaptation made. So "we must match Downey"
   is not a reason to keep the tuple.
2. **Downey handles this problem later, and so do you.** His time arithmetic lives in the classes
   chapters (`book.tex` lines 13053/13723, `is_after`/`add_time` on `Time` objects). This repo mirrors
   that: `chapter15/exercises/ex01_subtract_time.py` returns **the interval in seconds** — a plain
   `int`, same convert-subtract-convert idea, no new type — and `ex02_is_after.py` returns a bool.
   Both verified passing this session. So the concept already has a properly-placed home.
3. **The tuple buys the exercise nothing.** Its stated lesson, in the reading's own words, is "the
   seconds should be a value between 0 and 59! Therefore simply subtracting minutes and seconds will
   not work" — i.e. `//` and `%` with a remainder. Returning a pair is decoration on that lesson, and
   the type appears twice before the learner has a name for it: in the `-> tuple[int, int]` annotation
   and in the doctest's expected `(1, 15)`.

**Options.**

| | Change | In bounds? | Cost | What you lose |
|---|---|---|---|---|
| **A** | Leave as is | deliberate reach-ahead | 0 | — (the preview is honest, just early) |
| **B** *(recommended)* | `-> int`, return total seconds; do the `// 60` / `% 60` in the interactive part | yes | ~20 min: scaffold docstring + doctests + signature, ch04 `## Reference Solutions`, one sentence in the reading's Exercise 9 note, CHANGELOG, re-run the harness | the "two values at once" teaser |
| **C** | Return a formatted string (`"1 minute and 15 seconds"`) | **no, quietly** | ~20 min | singular/plural reintroduces the `if` problem from Exercise 4 ("1 minutes and 0 seconds"), so it looks in-bounds and isn't |
| **D** | Move the exercise to ch12 (Tuples) and return a pair to unpack | yes, and it is the *right* place | ~1 h: renumber exercises in the ch04 reading + instructions + README table, add a new ch12 scaffold + reference | ch04 loses one of its few fruitful-function exercises |

**My recommendation: B.** The lesson is `//` and `%`; an `int` keeps it, keeps the exercise fruitful,
avoids a `tuple[int, int]` in week two, and matches the shape you already chose for ch15. If you'd
rather keep the two-value return, **A** is defensible precisely because the reading flags it — and then
ch12 deserves a "remember Exercise 9 in Chapter 4? now unpack that properly" callback, which is the
free win the current version is missing. **C** is the trap option; **D** is the right long-term move if
you ever re-cut the exercise lists.

## Not done / next

- **The remaining example retheme** (the repo's own `HANDOFF.md` playbook): ch09, ch11–16,
  ch18–19 — nine chapters, suggested batches A/B/C from its table. Concept boundaries,
  link updates, and CHANGELOG entries per batch are all specified there; nothing in my pass
  conflicts with it.
- **Optional:** doctests for the remaining print-style scaffolds (ch09 `ex02_head`,
  ch17 `ex05_circle_class`, ch18 `ex07_kangaroo`) — each could become doctested, but they are
  print-and-predict exercises upstream deliberately writes that way.
- **Optional:** the `## Reference Solutions` format is not machine-checkable across chapters
  (headings key on filename, method name, or exercise title). I handled all three forms in
  the harness; standardizing on `` ### Exercise N: title (`exercises/exNN_name.py`) `` would
  make a future CI check trivial.
- **`__pycache__/`** dirs are ignored and harmless; `git clean -fdX` if you want them gone.
