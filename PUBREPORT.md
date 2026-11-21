# PUBREPORT — publish-safety pass on this repository

**Run:** 2026-11-21, ~2.5 h, single agent, working tree only. **Nothing was pushed.**
Four commits on `main`: `8548535`, `b66cbe4`, `5cc84bc`, plus this report.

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
4. **Left the tuple in ch04 Exercise 9's doctest** (`compute_elapsed` returns `(1, 15)`),
   eight chapters before tuples are taught. It's inherited from the upstream exercise, the
   doctest shows the shape, and changing a learner-visible spec is not mine to make. Flagged
   below.
5. **Did not run the 9 remaining example-retheme batches.** This pass was scoped to
   "is it safe to publish"; re-theming 9 chapters is cosmetic, touches ~25 files and every
   cross-reference, and would have made the publishable diff much harder to review. It is
   listed under `## Not done`.
6. **Left ch03's root-relative `File:` refs alone** (the other 19 chapters are
   chapter-relative): both resolve, and normalizing 5 lines vs 75 is a wash either way.
7. **Kept the 3 pre-existing >88-char print lines** in ch13 examples — no line-length
   convention is documented in this repo, and reflowing them adds diff noise for no gain.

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
4. **`ch04/exercises/ex09_elapsed_time.py` returns a tuple** — eight chapters before tuples.
   Keep (upstream fidelity) or change the spec to return a string. I kept it and left the
   `## Reference Solutions` note; your call whether to change the learner-visible spec.
5. **Cosmetic code nits left alone:** 3 print lines over 88 characters in `chapter13/examples/`,
   and ch19's unittest suite is only collected when run from `chapter19/examples/` (the repo's
   own checklist command collects 0 tests). `AGENTS.md` is untouched; say the word if you want
   the checklist corrected.
6. **Interactive examples raise `EOFError` on Ctrl-D** (`backpack.py`, `guess_the_number.py`,
   `merch_stand.py`, `leap_year.py`, `collatz_counter.py`). Graceful exit needs `try`/`except`,
   which this book never teaches, so I left the traceback. Also `backpack.py` accepts `take`
   then a second `Loot:` prompt but not `take lantern` — `command.split()` would fix it if you
   want the friendlier REPL.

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
