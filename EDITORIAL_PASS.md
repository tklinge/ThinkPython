# Editorial Pass — Plan & Tracker

**Goal:** A full expert-editor pass over the entire textbook before publishing.
One chapter at a time; each chapter produces a thorough report of potential
improvements/problems. Front matter (README, CHANGELOG, AGENTS.md, global
Copilot instructions) is reviewed at the end.

**Working files:**
- This file: status tracker (update the table as chapters complete) — **committed**
- `editorial-pass/reports/chapterXX.md` — per-chapter report
- `editorial-pass/reports/front-matter.md` — README/CHANGELOG/AGENTS/global-instructions report

**Ground rules (agreed with author):**
- **Report-only:** findings are reported, never auto-fixed. The author decides
  what to change after each chapter's discussion.
- **REPL transcripts:** spot-check (run the ones that look suspect or are
  load-bearing for the pedagogy), not exhaustively.
- **Improvements are in scope:** beyond defects, flag pedagogical and design
  improvements — exercise additions/replacements, wording tweaks, explanation
  gaps, structural changes. The author wants the book to be *pedagogically
  superb and polished*, not merely error-free.

**Author's open design questions to evaluate during the pass** (give a
recommendation per chapter where relevant, and an overall verdict in the
front-matter report):
1. **Next-chapter navigation links:** a link at the bottom of each reading to
   the next chapter (and possibly back to the previous) for easy navigation.
2. **`demo_*.py` → `examples/` directories:** replacing the flat `demo_*.py`
   files with chapter-specific `examples/` directories containing runnable
   example scripts (with `__main__` blocks) for sufficiently complex examples,
   linked from the reading. Evaluate per chapter: which demos would benefit,
   which are too trivial to warrant it, and the cost/benefit of the rename.

**Status legend:** `⬜` not started · `🔄` in progress · `📝` report written, pending discussion · `✅` resolved/closed

## Decisions Log (author rulings — survives session interruptions)

Record rulings here as chapters are discussed so a resumed session applies them
consistently to later chapters.

1. **Attribution policy (ch01 discussion, 2026-08-17):** Only chapters derived
   from the book carry the original-copyright acknowledgment, and it must
   reference the *actual book chapter* (e.g., ch02's footer should say it is
   adapted from Chapter 1 of the original book). Chapters written for this
   edition (ch01) carry only the adaptation copyright/license + code license.
   **Action: apply the book-chapter reference to footers in chapters 02–20
   during their respective passes** (repo ch N = book ch N−1). Ch01 footer
   already rewritten.
   **Approved footer phrasing (author OK'd 2026-08-17):** replace the bare
   "Original copyright: Copyright 2024 Allen B. Downey" line with:
   > Adapted from Chapter {N−1} of *Think Python: How to Think Like a
   > Computer Scientist*, 3rd edition, by Allen B. Downey
   > ([CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)).
   Keep the remaining footer lines (code license, text license, adaptation
   copyright/license) as-is.
2. **ch01 terminal gap:** fixed by adding "Step 5: Check Python in the
   Terminal" to the reading (terminal, `python3 --version`, REPL tour);
   subsequent steps renumbered (test Python = Step 6, test Copilot = Step 7).
3. **Copilot keybinding:** keep `Ctrl + Alt + I` — author verified it on a
   fresh VS Code install (Linux). Do **not** flag it in later chapters.
4. **ch01 other fixes applied:** Step 2 no longer claims Copilot is in the
   workspace-recommended extensions; "Github" → "GitHub" (×2); "Reopen" →
   "With the test script still open"; headless-display note added to the
   turtle test; Summary Checklist now includes the two verification outcomes;
   trailing comma removed from `.vscode/extensions.json`.
5. **Next-chapter navigation links (open question 1): SKIPPED for now**
   (ruled 2026-08-17) — no links added in any chapter. Revisit after
   publishing if desired.
6. **Rendering & diagrams (ruled 2026-08-17):** Mermaid and LaTeX math
   both render in **vanilla VS Code markdown preview — no extensions
   needed**. Author **prefers Mermaid over the SVG state/object/stack/call
   diagrams** (SVGs look poor; Mermaid looks clean). **Action: convert
   SVG state/object/stack/call diagrams to Mermaid during each chapter's
   fix pass**; keep an SVG only if Mermaid cannot represent it well. Turtle
   *output* PNGs (ch05 pie/flower) are program screenshots — keep them.
   In current pass: ch05, ch07, ch08, ch09, ch10, ch11. Deferred to their
   own passes: ch15 (object, stack), ch17 (object×2, shallow-copy, state).
7. **Two-fence transcript style (ruled 2026-08-17):** batch-convert
   ch07–12 to the standard single-`text`-fence `>>>` style (AGENTS.md
   convention). Do this as part of each chapter's fix pass.
8. **VA (agent-assisted) exercises (ruled 2026-08-17):** in-reading is
   canonical — the reading must show the full exercise set (ch05 style).
   **Action: retrofit ch04** (its VA exercises currently live only in the
   instructions file) so the reading lists them; keep the 1:1
   reading↔instructions↔scaffold mapping.
9. **`demo_*.py` → `examples/` dirs (open question 2): NO** (ruled
   2026-08-17) — keep flat `demo_*.py` naming. **But** add reading links to
   demos that are currently only discoverable via the agent (ch05
   `draw_shapes.py`/`draw_snail.py`; check others in their passes).
10. **Part 2 local fixes (approved in bulk, 2026-08-17):** apply all
   per-chapter fixes listed in the reports for ch02–12 (transcript
   corrections, ch09 Dracula re-run, ch10 phantom Exercise 6 added to
   reading, ch11 three 🔴 transcript errors + two annotations, ch12
   `type(t1)`, ch02 modulus/error-kinds, ch03 instructions rebuild, ch04
   ex01 col-40 + ex09 tuple hint, ch05 delete `jump` + helper-marker +
   demo links, ch06 condense both review sections, ch07 `repeat -> None`,
   ch08 `round(x,2)` + doctest-runner sentence).
11. **Demo exercise solutions (ch13 discussion, 2026-08-17):** demos MAY
   contain complete exercise solutions, provided (a) the solution functions
   are marked with a `# NOTE: … complete solutions to Exercises … — coach
   with hints, don't paste these in.` comment (ch09/ch13 style) and
   (b) the chapter's instructions file carries the do-not-provide warning.
   **Action: fix AGENTS.md's "demos don't carry exercise solutions"
   wording to match during the front-matter pass** (item 21); apply the
   same keep-and-mark pattern in ch14–20 where demos contain solutions.
12. **Random-output transcripts (ch13 discussion, 2026-08-17):** re-run
   seeded `random` outputs against the current Python (3.14) and add a
   short note that exact values vary by Python version. `KeyError` indices
   from `random.choice(dict)` are non-deterministic across runs (hash
   randomization) — show bare `KeyError` with a note. Apply the same
   treatment in later chapters.
13. **ch14 report — all five open questions resolved (author approved the
    editor's leans, 2026-08-17):**
   - **OQ1 (VA subsection):** YES — retrofit ch14 to a named "Virtual
     assistant exercises" subsection (ch13 style) with the topic list aligned
     1:1 with the instructions file (10 topics). **Also retrofit ch12** (its
     Exercises-intro one-liner becomes the same subsection; align its topic
     list with ch12's instructions file) so topic-list chapters are
     consistent. Apply the same pattern in ch15–20.
   - **OQ2 (shelve layout):** rewrite the `os.listdir` transcript to the
     Python 3.14 sqlite3 reality (single `captions` file) with a short
     legacy-backend footnote (gdbm/ndbm → `.dat`/`.dir` pairs, as in the
     book). Verify by running, not from the book.
   - **OQ3 (scaffold shape):** keep comment-stub + REPL-capstone style for
     ex01/ex02 (no doctests that write files into the chapter dir); keep all
     three ch14 scaffolds consistent in that style.
   - **OQ4 (`with` statement):** YES — add a short passage to the reading
     introducing `with open(…)` as the preferred idiom (explicit `close()`
     used in-chapter to keep mechanics visible); soften the instructions'
     file-closing pitfall accordingly.
   - **OQ5 (repo hygiene):** delete the untracked `dr_jekyll.txt` from the
     repo root and add it to `.gitignore` during the front-matter pass.
14. **ch15 report — all three open questions resolved (author approved,
    2026-08-18):**
    - **OQ1 (VA subsection):** YES — add the named "Virtual assistant
      exercises" subsection, topic list aligned 1:1 with the instructions
      file (VA 1 OOP vocabulary, VA 2 f-string format specifiers, VA 3
      `__init__` awareness).
    - **OQ2 (new exercise):** YES — add **Exercise 4: `make_copy` and
      `add_seconds`** (`exercises/ex04_make_copy_add_seconds.py`): (1)
      `make_copy` uses `copy.copy`; (2) `add_seconds(time, seconds)`
      returns a new `Time` that many seconds later without modifying the
      original (one-liner via `time_to_int`/`int_to_time` round-trip;
      may assume < 24 h). Covers the two unexercised helpers (`copy`,
      `int_to_time`). Update reading, instructions, and demo to keep the
      1:1 mapping.
    - **OQ3 (demo `__init__` NOTE):** YES — add a one-line `# NOTE`
      above the demo's `Time`/`Date` `__init__` constructors: `__init__`
      is covered in the next chapter; this is just a convenience
      constructor.
15. **ch16 report — both open questions resolved (author approved,
    2026-08-18):**
    - **OQ1 (new exercise):** YES — add **Exercise 2: `add_time` as a
      method** (`exercises/ex02_add_time_as_method.py`): (1) `add_time`
      method on a working `Time` (helpers provided: `__init__`, `__str__`,
      `time_to_int`, `int_to_time`); (2) `__add__` so `+` works on `Time`
      objects. Covers the chapter's unpracticed centrepiece. Update
      reading, instructions, and demo (per-method `# NOTE` markers) to
      keep the 1:1 mapping.
    - **OQ2 (fractional `second`):** option (a) — keep the book's
      "fractional part" sentence and add a half-sentence noting the `:02d`
      format specifiers accept only integers, so fractional seconds would
      take a format change.
16. **ch17 report — both open questions resolved (author approved,
    2026-08-18):**
    - **OQ1 (turtle coordinate flip, B.7):** YES — add a one-sentence
      note (in the Code Exploration section) that the reading's inline
      turtle calls use raw coordinates for simplicity, while
      `draw_shapes.py` flips the y-axis to match the "y grows down" screen
      convention. No code changes.
    - **OQ2 (demo `__eq__` parity, C.3):** LEAVE AS-IS — keep the demo's
      `isinstance` guard in `Point.__eq__`; the reading mirrors the book
      and the guard is invisible to the scaffolds.
17. **ch18 report — both open questions resolved (author approved,
    2026-08-18):**
    - **OQ1 (seeded-random caveat):** YES — add a half-sentence after the
      first `random.seed(3)` shuffle block in the reading: the seed makes
      the order repeatable, but the exact values vary by Python version
      (Decision 12, minimal form). No transcript changes — the outputs
      match 3.14 exactly.
    - **OQ2 (`move_cards` annotation):** YES — annotate the polymorphic
      parameter `other: Deck` in the reading and the demo (accurate: `Hand`
      *is* a `Deck`; keeps the chapter's full-annotation convention).
    **Non-open-question rulings (approved together, 2026-08-18):** apply
    all per-chapter findings in the ch18 report — A.1 duplicate
    `@staticmethod` deleted; A.2/A.3 annotations (`other: Deck`,
    `item: object` in demo + ex07); A.4 Kangaroo fix-vs-bug wording in the
    demo; B.1 all 18 two-fence pairs + 2 bare statement blocks → single
    `text` fences; B.2 footer → book Ch. 17; B.3 Code Exploration section;
    B.4 `# NOTE` markers (exercise-solutions section header + Kangaroo
    section); B.5 VA subsection (3 topics 1:1 with instructions); B.7
    ex03 "reading's outline" phrasing fix; D.1 wrapped `mro()` line left
    as-is; C.2 `check_sets` greedy/descending note skipped (optional).
20. **Front-matter report — rulings (author, 2026-08-18):**
    - **OQ1 (ch04 stack PNG):** YES — converted to Mermaid `flowchart TB`
      (four frames + call chain, ch07 style); PNG + empty `images/` deleted.
      "Mermaid for structure diagrams" is now a blanket rule.
    - **OQ2 (ch09 slice SVG):** **RESOLVED 2026-08-18 — Option A2
      (Markdown table) wins.** Round 1 Mermaid `flowchart` attempt was
      rejected by the author; round-2 candidates (A/A2 tables, B
      block-beta, C flowchart, D SVG) were compared in
      `editorial-pass/ch09-diagram-compare.md`. The reading now uses the
      two-row table (indices row above characters row, `ana` bolded to
      mark `[3:6]`) plus a one-sentence reading of the table; the SVG and
      `chapter09/images/` were deleted (repo remains SVG-free) and the
      compare file was deleted after the decision.
    - **OQ3 (`.code-workspace`):** leave local (not force-tracked).
    - **Full findings list approved and applied:** A.1 ch14 shelve rebase
      (🔴→🟡 correction: `config` *is* defined in the YAML section's plain
      `python` block, so the issue is cross-section dependency + `photo_info/`
      artifact + bare-filename-convention drift; re-ran bare 3.14 REPL
      clean), A.2 "offset by 1" in AGENTS/global instructions/CHANGELOG,
      A.3 README counts ch15 (4)/ch16 (2), A.4 Graphics line → Mermaid,
      A.5 date "2026-06–2026-08", B.1 both `dr_jekyll.txt` deleted, B.2
      `.gitignore` + `captions`/`anagram_map`/`config.yaml`, B.3 Decision-11
      wording in global instructions, B.4 README tip, B.5 AGENTS `# NOTE`
      bullet + attribution bullet now reflects Decision 1, D.1 new
      2026-08-18 CHANGELOG entry, D.2 status line left as-is.
19. **ch20 report — all three open questions resolved (author approved the
    editor's leans, 2026-08-18):**
    - **OQ1 (Six R's, A.2):** option (a) — reword the ch20 sentence so it
      names the three ch13 R's (reading, running, ruminating) as "from
      [Chapter 13]" and introduces rubber-ducking and resting as "the two
      R's that round them out", with one-phrase glosses. ch13 untouched.
    - **OQ2 (AI Tools, C.1):** minimal fix — replaced the two drifted
      sentences ("a tool like Copilot", "I did not recommend …") with a
      Copilot-aware version (chat → try inline autocomplete; the two styles
      complement each other); book's paragraph shape kept.
    - **OQ3 (capstone section, C.3):** NO — keep the reading's book shape;
      project-suggesting stays with the agent per the instructions file.
    **Non-open-question rulings (approved together, 2026-08-18):** apply
    all remaining per-chapter findings — A.1 ref ch16 → ch15 (also added
    `type` to the tool list, since ch15's section teaches all four), B.1
    footer → book Ch. 19 (last G6), B.2 instructions "00–19" → "01–19",
    C.2 VS Code one-liner ("you have already used one … throughout this
    book"), D.1 optional ch19 pointer for the testing-modules sentence.
18. **ch19 report — all three open questions resolved (author approved,
    2026-08-18):**
    - **OQ1 (set display-order note):** YES — add a short note after the
      first multi-element set display: sets are unordered, so the order
      elements appear in a displayed set varies from run to run; never
      rely on display order. Keep the shown orderings (they're valid).
    - **OQ2 (bare `list` annotations):** YES — convert `list` →
      `list["Card"]` in the reading (2×), the demo (2×), and the ex03/ex06
      scaffold `Deck` helpers, consistent with Decision 17 OQ2 and ch18's
      own `Deck`.
    - **OQ3 (`signature` → `sort_word`):** YES — rename in the two
      `all_anagrams` blocks in the reading and in the demo, matching ch12's
      actual helper name so the section is pasteable against ch12's code.
    **Non-open-question rulings (approved together, 2026-08-18):** apply
    all per-chapter findings in the ch19 report — A.1 `mean` transcript
    `2.0` → `1.5`; A.2 set-order note; A.3 annotations; B.1 all 62 fence
    conversions; B.2 `subtract` ref ch12 → ch13; B.3 Code Exploration
    section; B.4 `# NOTE` markers (exercise-solutions section, `partition`,
    `Deck.__str__`); B.5 VA subsection (2 topics 1:1 with instructions);
    B.6 footer → book Ch. 18; B.7 `sort_word` rename; D.1 demo comment
    "Chapter 17" → "Chapter 18"; D.2 demo `verbosity=2` → `0`. Skipped
    (optional/low value): B.8 `run_doctests` annotation, C.3 `with open`
    conversion, D.3 `<string>`/`<stdin>` half-sentence. C.2 `add_card`/
    `pop_card` rename one-liner: apply (one sentence, prevents real
    confusion).

## Tracker

| # | Item | Files in scope | Status |
|---|------|----------------|--------|
| 0 | Automated pre-pass sweep (once, before ch. 1) | all `.py`, all `.md` | ✅ |
| 1 | chapter01 — Setup | `reading-01-setup.md`, `test_setup.py` | ✅ |
| 2 | chapter02 — Programming as a Way of Thinking | `reading-02-*.md`, `chaos.py` | ✅ |
| 3 | chapter03 — Variables and Statements | `reading-03-*.md`, `demo_input.py`, `demo_print.py` | ✅ |
| 4 | chapter04 — Functions | `reading-04-*.md`, `demo_functions.py`, 6 exercises | ✅ |
| 5 | chapter05 — Functions and Interfaces | `reading-05-*.md`, 3 demos, 5 exercises, images | ✅ |
| 6 | chapter06 — Conditionals and Recursion | `reading-06-*.md`, 2 demos, 4 exercises | ✅ |
| 7 | chapter07 — Return Values | `reading-07-*.md`, `demo_return_values.py`, 5 exercises | ✅ |
| 8 | chapter08 — Iteration and Search | `reading-08-*.md`, `demo_iteration_search.py`, 6 exercises, `words.txt` | ✅ |
| 9 | chapter09 — Strings and Regular Expressions | `reading-09-*.md`, `demo_strings_re.py`, 4 exercises, 4 txt data files | ✅ |
| 10 | chapter10 — Lists | `reading-10-*.md`, `demo_lists.py`, 4 exercises | ✅ |
| 11 | chapter11 — Dictionaries | `reading-11-*.md`, `demo_dictionaries.py`, 5 exercises | ✅ |

**Checkpoint note (2026-08-17):** ch01–13 reported; **ch01–13 fixes
applied and committed** (one commit per chapter: ch08 `09d1385`, ch09
`279f346`, ch10 `5681c64`, ch11 `7034a4b`, ch12 `bccaec4`, ch13 in this
session). All global questions ruled (Decisions Log items 5–12). Note:
the book-chapter offset actually applied in footers is repo ch − 1
(ch02 → book Ch. 1 … ch13 → book Ch. 12), consistent with the ch02–07
commits and the ch08–13 reports; the "N−2" in AGENTS.md and this file
is stale (corrected in the front-matter pass).

**Session handoff (2026-08-18, ch16 closed):** ch16 is fully applied and
committed ("Editorial pass ch16: apply discussed fixes"): A.1 "positive" →
"nonnegative", A.2 fractional-seconds `:02d` caveat sentence (option a),
A.3 demo stray f-string prefix, all 16 two-fence blocks → G1 single
`text` fences (only `def`/`class` blocks remain `python`), B.2 footer →
book Ch. 15, B.3 Code Exploration (with solutions warning), B.4 demo
`# NOTE` solution markers (ex01 `Date` class + per-method ex02
`add_time`/`__add__`), B.5/D.1 G3 VA subsection (3 topics 1:1 with
instructions, incl. the previously missing decorators topic; "class
method" → "method"). **New Exercise 2**
(`exercises/ex02_add_time_as_method.py` — `add_time` + `__add__` on
working `Time` helpers; doctests verified achievable in `/tmp`, reading +
instructions + demo all updated to keep the 1:1 mapping). Also deleted
the untracked `chapter15/images/` SVG leftovers from the ch15 Mermaid
conversion (never committed).

**Ch17 report filed 2026-08-18** (`editorial-pass/reports/chapter17.md`):
technically clean — full transcript sequence re-run and matching incl. the
shallow-copy bug; all 4 doctested scaffolds achievable (11/11, 9/9, 4/4,
5/5), demo runs exit 0. Findings: one 🔴 (demo tells learner to run
nonexistent `draw_axes.py`), 9 two-fence blocks (G1), 4 SVGs → Mermaid
(G2 — last big batch), no Code Exploration section and neither demo linked
from the reading (G5), footer → book Ch. 16 (G6), VA subsection (G3),
Decision-11 NOTE markers for 5 embedded solutions, `Rectangle.__init__`
annotations missing (reading + demo), "line" vs `line1` prose nit.
Open questions: (1) add note that reading's turtle code uses raw coords
while `draw_shapes.py` flips y (editor leans yes)? (2) demo's `isinstance`
guard in `Point.__eq__` — leave as-is or add to reading (editor leans
leave)?: author rulings go in a new Decisions Log item 16.

**Session handoff (2026-08-18, ch17 closed):** ch17 is fully applied and
committed ("Editorial pass ch17: apply discussed fixes"): A.1 dropped the
dangling `draw_axes.py` from the demo's final print (and aligned the demo
module docstring, which said "turtle scripts" plural), A.3 `Rectangle.__init__`
annotations added to the reading (the demo already had them — A.2 needed no
change), A.4 `line` → `line1` (×3), all 9 two-fence pairs → single `text`
`>>>` fences plus the no-output statement blocks (`p1`/`p2`, `from copy import
depcopy`, `box3.translate`/`box4.grow`, `shapes = …`) converted the same way
so only `def`/`class`/turtle blocks stay `python` (ch16 precedent), B.2 footer
→ book Ch. 16, B.3 new Code Exploration section (both demos linked; complete-
solutions warning on `demo_classes_and_objects.py`; B.7 coordinate-flip note
ruled yes lives here), B.4 five `# NOTE` solution markers in the demo (`Line.__eq__`,
`Line.midpoint`, `Rectangle.midpoint`, `Rectangle.make_cross`, whole `Circle`
class), B.5 VA subsection (2 topics 1:1 with instructions), B.6 all 4 SVGs →
Mermaid `flowchart LR` and `images/` deleted (last G2 batch — repo is now
SVG-free for state/object/stack/call diagrams). C.3 left as-is per ruling
16; D.1 skipped (optional). Demo re-ran exit 0, 52/52 doctests, all links
resolve.

**Ch18 report filed 2026-08-18**
(`editorial-pass/reports/chapter18.md`): technically the cleanest chapter
of the set — the full transcript re-runs and matches **exactly**, including
both `random.seed(3)` sequences and the pre-`__lt__` `TypeError` message
verbatim on 3.14; all six doctested scaffolds achievable (reference
solutions in `/tmp`), ex07 runs and reproduces the shared-pouch bug with
the mutable-default intact; demo runs exit 0, 104/104 doctests. Findings:
no blockers; one 🟡 defect (demo's **duplicated `@staticmethod`** on
`make_cards`), 18 two-fence pairs + 2 bare statement blocks (G1 — largest
yet), 2 unannotated params (`move_cards`' `other` reading+demo,
`Kangaroo.put_in_pouch`' `item` demo+ex07), no Code Exploration + demo
never linked (G5, demo carries all 7 solutions), no `# NOTE` markers
(Decision 11), VA one-liner → 3-topic subsection (G3), footer → book
Ch. 17 (G6), demo Kangaroo fix-vs-bug wording nit, ex03 "reading's
outline" phrasing nit, optional `check_sets` greedy/descending note, and
the wrapped `mro()` transcript line (book typesetting; leave?).
Open questions: (1) add the Decision-12 "seeded values vary by Python
version" half-sentence anyway? (editor leans yes-minimal) (2) `other: Deck`
annotation or leave bare like the book? (editor leans `Deck`).

**Resolved 2026-08-18:** both approved (and the full findings list) — see
Decisions Log item 17.

**Ch19 report filed 2026-08-18**
(`editorial-pass/reports/chapter19.md`): one 🔴 transcript error —
`mean(1, 2, start=3)` with the `print(kwargs)` version shows `2.0`, actual
is **`1.5`** (verified; kwargs are ignored in that version). Plus: new
Decision-12-class finding — **string-set display order varies run to run**
(hash randomization; verified across 4 `PYTHONHASHSEED` values; 5 affected
lines), **wrong cross-chapter ref** (the `subtract` passage points to ch12
but the function + exercise live in ch13), **largest G1 batch of the pass**
(50 two-fence pairs + 1 mixed def+call + 11 bare statement blocks = 62
conversions; note this chapter's `text` fences are all output-only, no
`>>>` yet), bare `list` vs `list["Card"]` annotations (reading/demo/
scaffolds), `signature` vs ch12's `sort_word` naming drift, no Code
Exploration (G5, demo carries all 6 solutions), no `# NOTE` markers
(Decision 11), VA one-liner → 2-topic subsection (G3 — the instructions'
VA 2 on `unittest.main` is absent from the reading), footer → book
Ch. 18 (G6), demo "Chapter 17" comment (should be 18), demo verbosity=2
vs reading/instructions verbosity=0, `add_card`/`pop_card` rename from
ch18 unflagged (💡), bare `open()` vs ch14's `with` idiom (💡 optional).
Rest of the transcript re-runs and matches verbatim on 3.14 — including
3.14's count-ordered `Counter` repr, `defaultdict(<class 'list'>, {})`,
both namedtuple error messages, the `Point.__new__()` TypeError, and both
unittest transcripts (modulo `<string>`/`<stdin>` + timing). 43/43 demo
doctests, demo exit 0, all 6 scaffolds achievable, `words.txt` = 113783,
`palindromes[:10]` matches. Open questions: (1) add the set-order note? (editor leans yes) (2) `list`
→ `list["Card"]`? (editor leans yes; keep consistent with the ch18 OQ2
annotation ruling) (3) rename `signature` → `sort_word` to match ch12?
(editor leans rename).

**Resolved 2026-08-18:** all three approved — see Decisions Log item 18.

**Session handoff (2026-08-18, ch18 closed):** ch18 is fully applied and
committed ("Editorial pass ch18: apply discussed fixes"): A.1 duplicated
`@staticmethod` on `Deck.make_cards` deleted, A.2 `move_cards(self, other: Deck, …)`
(reading + demo), A.3 `put_in_pouch(self, item: object)` (demo + ex07 — the
buggy `contents=[]` default in the scaffold is intentionally preserved),
A.4 Kangaroo section reworded as the *fix* for Exercise 7's bug (section
header, class docstring, module docstring), B.1 all 18 two-fence pairs + 2
bare statement blocks merged into single `text` `>>>` fences, B.2 footer →
book Ch. 17, B.3 new Code Exploration section (demo linked with the
work-the-exercises-first warning), B.4 `# NOTE` markers above the
exercise-solutions section and the Kangaroo section, B.5/D.1 VA subsection
(3 topics 1:1 with instructions), B.6 seeded-random version caveat added
after the first shuffle block (Decisions Log 17 OQ1), B.7 ex03 "reading's
outline" → "an outline with the Ace-counting lines already in place". Demo
re-ran exit 0, doctests pass, all links resolve.

**Session handoff (2026-08-18, ch19 closed):** ch19 is fully applied and
committed ("Editorial pass ch19: apply discussed fixes"): A.1 🔴 `mean(1, 2,
start=3)` transcript `2.0` → `1.5`, A.2 set display-order note after the
first multi-element display (shown orderings kept), A.3 `list["Card"]`
annotations in the reading (2×), the demo (2×), and the ex03/ex06 scaffold
`Deck` helpers, B.1 all 62 G1 fence conversions (50 two-fence pairs + 11
bare statement blocks; the `pack_and_print` mixed block keeps its `def` in
`python` and moves call + output to one `text` fence), B.2 `subtract` ref
repointed ch12 → ch13, B.3 new Code Exploration section (demo linked with
the work-the-exercises-first warning), B.4 `# NOTE` markers (exercise-
solutions section, `PokerHand.partition`, `Deck.__str__`), B.5 VA
subsection (2 topics 1:1 with instructions, incl. the previously missing
`unittest.main` topic), B.6 footer → book Ch. 18, B.7 `signature` →
`sort_word` in both reading `all_anagrams` blocks + the demo (demo helper
renamed too, so the section is pasteable against ch12's code), C.2
`pop_card`/`add_card` rename one-liner after the class blocks, D.1 demo
comment "Chapter 17" → "Chapter 18", D.2 demo `verbosity=2` → `0`. Skipped
per ruling 18: B.8 `run_doctests` annotation, C.3 `with open`, D.3
`<string>`/`<stdin>` note. Demo re-ran exit 0, 43/43 doctests, all links
resolve.

**Ch20 report filed 2026-08-18**
(`editorial-pass/reports/chapter20.md`): the lightest chapter of the pass —
prose-only reading, no code/demos/exercises to verify; all four cross-
chapter links resolve. Findings: 🟡 **wrong chapter ref** (`isinstance`/
`hasattr`/`vars` were introduced in **ch15**, not the ch16 the reading
links — grep-verified `hasattr`/`vars` absent from ch16), 🟡 **"Six R's"
ref to ch13 whose Debugging section lists only 3½ of the R's**
(rubber-ducking/resting appear nowhere else in the book), 🟡 **stale
pre-Decision-1 footer** (→ book Ch. 19, the last G6 in the set), 🟡
**"AI Tools" drift** (reading says the author "did not recommend" AI tools
initially and presents Copilot as unfamiliar — this edition made the
learner sign up for Copilot in ch01), 🔵 instructions "00–19" →
01–19, 💡 VS Code filed under "Other IDEs" despite being the book's editor,
💡 optional capstone-project section, 💡 optional ch19 ref for `unittest`.
Open questions: (1) Six R's — reword ch20 (editor leans) / extend ch13 /
leave? (2) AI Tools — minimal fix (editor leans) vs fuller reframe? (3) add
capstone section? (editor leans no).

**Resolved 2026-08-18:** all three approved per the editor's leans — see
Decisions Log item 19.

**Session handoff (2026-08-18, ch20 closed):** ch20 is fully applied and
committed ("Editorial pass ch20: apply discussed fixes"): A.1 `isinstance`/
`hasattr`/`vars` ref ch16 → ch15 (+ `type` added to the list — ch15's
Debugging section teaches all four), A.2 Six R's sentence reworded (three
ch13 R's linked, rubber-ducking + resting introduced as "the two R's that
round them out" with glosses; ch13 untouched), B.1 footer → book Ch. 19
(last G6 — all footers now current), B.2 instructions "00–19" → "01–19",
C.1 AI Tools minimal rewrite (Copilot-aware; no "did not recommend"),
C.2 VS Code one-liner, D.1 ch19 pointer for testing modules. Skipped per
ruling 19 OQ3: capstone section. All cross-chapter links verified.

**Final Step-0 re-sweep (2026-08-18, post-fix):** all green — py_compile
on all `.py`; no syntax/import failures in scaffold as-shipped runs; 0
broken markdown links + `File:` refs repo-wide; no `python` fence with
`>>>`; no `data/`/ipynb/`thinkpython` content refs (only the AGENTS.md
checklist's own mention); **repo is SVG-free**; 0 two-fence anti-patterns;
all 20 readings have Attribution, all 19 book-derived use the approved
"Adapted from Chapter N−1" first line (ch01 adaptation-only); bare data
filenames all resolve in-chapter; all referenced images exist; README
exercise counts all match the filesystem (75 scaffolds); `git status`
clean. **Editorial pass complete (items 0–21 all ✅).**

**Front-matter report filed 2026-08-18**
(`editorial-pass/reports/front-matter.md`): one 🔴 slipped past the ch14
pass — the shelve transcript still uses the Jupyter `config['data_dir']`
idom (`'photo_info'`, undefined in bare REPL, contradicts the
bare-filename convention; the ch14 pass re-ran it with a stand-in
`config`, so it never surfaced). Plus: stale "offset by 2" ×3 (AGENTS,
global instructions, CHANGELOG — actual offset is repo ch − 1; AGENTS is
self-contradictory: N−2 formula vs ch02=Ch.1 example), README exercise
counts stale for ch15 (3→4) and ch16 (1→2), CHANGELOG Graphics line stale
(SVGs → mostly Mermaid), malformed date "2026-06–08", two untracked
`dr_jekyll.txt` (root + ch13), .gitignore gaps (`captions`,
`anagram_map`), Decision-11 wording nudge for the global instructions,
README doctest-tip nit (11/75 scaffolds are visual by design), missing
dated CHANGELOG entry for the whole editorial pass. Open questions: (1)
ch04 stack PNG → Mermaid? (editor leans yes) (2) ch09 slice SVG — keep
under the Decision-6 exception? (editor leans keep) (3) ship
`.vscode/ThinkPython.code-workspace` or leave local? (editor leans
local). Overall verdicts on the two design questions recorded (both
affirm the earlier rulings: no nav links, no examples/ dirs).

**Lessons learned (avoid re-litigating):**
- ch04's "ex01 column 44" finding was a FALSE POSITIVE (doctest strips
  the 4-space docstring margin) — annotated in that report.
- When counting doctest output columns, always verify by running a
  reference solution in `/tmp`, not by counting raw docstring spaces.
- `.vscode/` is gitignored but `.vscode/extensions.json` is tracked —
  use `git add -f` for it.
- Consecutive single `>>>` text fences are fine (not the two-fence
  anti-pattern); the anti-pattern is a `python` fence for input +
  separate `text` fence for output.
- `shelve`/`dbm` physical file layout depends on the dbm backend: on
  Python 3.14 the default is `dbm.sqlite3` → a single file with no suffix
  (the book's `.dat`/`.dir` pair is the gdbm/ndbm layout). Always verify
  db/shelve transcripts by running them, not from the book.
| 12 | chapter12 — Tuples | `reading-12-*.md`, `demo_tuples.py`, 6 exercises | ✅ |
| 13 | chapter13 — Text Analysis and Generation | `reading-13-*.md`, `demo_text_analysis.py`, 3 exercises, 2 txt | ✅ |
| 14 | chapter14 — Files and Databases | `reading-14-*.md`, `demo_files_and_databases.py`, 3 exercises, `photos/` | ✅ |
| 15 | chapter15 — Classes and Functions | `reading-15-*.md`, `demo_classes_and_functions.py`, 4 exercises | ✅ |
| 16 | chapter16 — Classes and Methods | `reading-16-*.md`, `demo_classes_and_methods.py`, 2 exercises | ✅ |
| 17 | chapter17 — Classes and Objects | `reading-17-*.md`, 2 demos, 5 exercises | ✅ |
| 18 | chapter18 — Inheritance | `reading-18-*.md`, `demo_inheritance.py`, 7 exercises | ✅ |
| 19 | chapter19 — Python Extras | `reading-19-*.md`, `demo_python_extras.py`, 6 exercises, `words.txt` | ✅ |
| 20 | chapter20 — Final Thoughts | `reading-20-final-thoughts.md` | ✅ |
| 21 | Front matter | `README.md`, `CHANGELOG.md`, `AGENTS.md`, `.github/copilot-instructions.md`, `.gitignore`, `.vscode/` | ✅ |

## Step 0 — Automated Pre-Pass Sweep

Run once up front so per-chapter passes can focus on judgment calls rather
than mechanical failures. Results recorded in `editorial-pass/reports/pre-pass.md`:

1. `python3 -m py_compile` on every `.py` in the repo
2. Run every scaffold's doctests as-shipped (expect failures at `YOUR CODE HERE`
   is fine — but the *failure mode* should be the stub, not a syntax/import error)
3. Link check: every relative markdown link and `File:` reference resolves
4. Convention greps:
   - `python`-fenced blocks containing `>>>` (should be `text` fences)
   - references to `data/`, `*.ipynb`, `thinkpython/` package, Jupyter magics
   - bare-filename data references resolve to a file in the same chapter dir
   - image/SVG references resolve to existing files
5. Attribution footer present and standard in every chapter reading
6. Exercise-count cross-check: numbered exercises in reading == entries in
   `.github/instructions/chapterXX.instructions.md` == scaffold files

## Per-Chapter Checklist (the fine-toothed comb)

Each chapter pass works through these lenses, in order:

**A. Technical accuracy**
- Every code example, demo, and scaffold is correct and would run as shown
- REPL transcripts (`>>>` blocks): spot-check output by running the suspicious
  or load-bearing ones
- Type annotations are complete and modern (`list[str]`, `-> None`)
- Concepts are explained correctly; no drift from the book's intent
- Doctests are achievable: a correct reference solution passes (verify via
  throwaway script in `/tmp`, never in the repo)

**B. Consistency & conventions** (per AGENTS.md)
- Code fence types correct (`python` / `text` / `bash`)
- Cross-chapter references use repo numbering with working links
- Scaffold shape: docstring = exercise text, helper-marker comment, doctests,
  `doctest.testmod(verbose=True)` runner (or visual `__main__` for turtle)
- Doctests mutate shared state (`.clear()`), never rebind
- No solution code leaked into scaffold files
- Terminology and voice consistent within and across chapters

**C. Pedagogical quality** (expert-editor lens)
- Exercise numbering is sequential and matches the instructions file 1:1
- Exercises build in difficulty; hints/scaffolds are appropriately sized
- Instructions file is Socratic and its `File:` refs point to real files
- Reading flow: no orphaned examples, no gaps between sections
- Data files are chapter-local and actually used by the code shown
- **Improvement opportunities:** missing/weak exercises worth adding or
  replacing, wording that could be sharper, explanations that are missing or
  muddled, pacing issues, examples that would land better in a different form
  (e.g., a runnable script vs. a transcript)
- **Author's open questions:** does this chapter benefit from next-chapter
  navigation links? Would any of its demos be better as an `examples/` script?

**D. Prose & presentation**
- Typos, grammar, punctuation
- Headings hierarchy and formatting consistent
- Attribution footer follows the **Decisions Log policy** (book-derived
  chapters reference the actual book chapter; original-copyright line only
  where derived)
- Images/SVGs: referenced, present, correctly captioned/described

**E. Verification** (before closing the chapter)
- `py_compile` on every touched file
- Doctest achievability spot-checked
- All links/refs in the chapter resolve

## Per-Chapter Report Format

`editorial-pass/reports/chapterXX.md` contains one section per lens:

1. **Summary** — overall condition, effort estimate to fix
2. **A. Technical accuracy** — findings table
3. **B. Consistency & conventions** — findings table
4. **C. Pedagogical quality & improvements** — findings table (defects *and*
   improvement suggestions: exercises, wording, explanations, structure)
5. **D. Prose & presentation** — findings table
6. **Verified clean** — what was checked and found fine (so we don't re-litigate)
7. **Open questions** — anything needing the author's judgment (incl. the
   author's open design questions, where relevant to this chapter)

Each findings row: severity (🔴 blocker / 🟡 should-fix / 🔵 nice-to-have /
💡 improvement idea), location (file + line/section), issue, suggested fix.

**Report-only:** nothing is fixed during the pass — we discuss each chapter's
report before deciding what to change.

## Front-Matter Pass (Item 21)

- **README.md:** chapter table accuracy (files, exercise counts), links,
  first-impression quality for a prospective learner, setup claims match ch. 1
- **CHANGELOG.md:** dates, factual accuracy of each entry against the repo,
  placeholder/stale entries, "What This Adaptation Changes" still true
- **AGENTS.md:** conventions still match reality after all edits
- **`.github/copilot-instructions.md`:** consistent with per-chapter files
- `.gitignore`, `.vscode/`: nothing stale or missing for publishing

## Process

1. Run Step 0; file `pre-pass.md`
2. For each chapter 1→20: pass → write report → **stop and discuss** →
   author decides on fixes → mark `✅` when closed
3. Front-matter pass → report → discuss → close out (includes overall verdicts
   on the author's two open design questions)
4. Final (after fixes are applied in a later pass): re-run Step 0 sweep to
   confirm zero regressions; update CHANGELOG with a dated entry
