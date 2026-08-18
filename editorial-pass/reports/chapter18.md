# Chapter 18 — Inheritance (report-only)

**Scope:** `reading-18-inheritance.md`,
`demo_inheritance.py`,
`exercises/ex01_find_winner.py` … `ex07_kangaroo.py`,
`.github/instructions/chapter18.instructions.md`.

**Verified against:** Python 3.14.4. The full reading transcript
(`Card` → `Deck` → `Hand` → `BridgeHand` → debugging helpers, including
**both** seeded-`random` sequences and the pre-`__lt__` `TypeError`) re-run
with reference code in `/tmp` and matching; the demo ran end-to-end (exit 0,
no artifacts); all six doctested scaffolds verified achievable by injecting
the demo's solutions into copies in `/tmp` (ex07 is the runnable
cautionary-tale file — ran it; it reproduces the shared-pouch bug and the
exact `0x…` reprs from the reading).

## Summary

Technically the chapter is in the best shape of the set so far: every
transcript output — including the two `random.seed(3)` sequences, which
reproduce **exactly** on Python 3.14 with no re-run needed — matches, the
seven scaffolds are well-built and achievable, and the instructions file is
strong (it already carries the "Solution awareness" warning). The work is
the standing retrofit pile, at its largest G1 count yet: **18 two-fence
pairs + 2 bare statement blocks** (G1), the Code Exploration section
(G5 — the demo is not linked from the reading at all, and it contains
solutions to **all seven** exercises, so the warning is mandatory), the VA
subsection (G3 — the instructions list **three** topics, the reading's
one-liner covers only the first), the footer book-chapter reference (G6),
and Decision-11 NOTE markers in the demo. There is one genuine (harmless)
defect: a **duplicated `@staticmethod` decorator** on the demo's
`make_cards`. Plus small annotation gaps and two prose nits. Effort:
**moderate** — mostly the 20 fence conversions.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🟡 | Demo `Deck.make_cards` (~lines 115–116) | `@staticmethod` is written **twice** in a row. Harmless at runtime (doctests pass, demo runs), but it is a visible blemish in the one file the instructions tell learners to copy classes from. | Delete one decorator. |
| A.2 | 🟡 | Reading "Parents and children" (~line 487) + demo `move_cards` | `def move_cards(self, other, num: int) -> None:` — `other` unannotated, against the chapter's own full-annotation convention (every other parameter in the file is annotated). The method docstring says "another deck or hand", and both are `Deck`s. | `other: Deck` in both places. |
| A.3 | 🔵 | Demo `Kangaroo.put_in_pouch` + ex07 scaffold (same signature) | `def put_in_pouch(self, item) -> None:` — `item` unannotated. | `item: object` (it holds strings, `Kangaroo`s, anything). |
| A.4 | 🔵 | Demo `Kangaroo` section | The section header and class docstring say the demo "demonstrates the mutable default argument bug", but the class shown is the **fixed** version (`contents: list | None = None`) — the bug lives in the ex07 scaffold, and `__main__` prints "roo (should be empty)" to show the fix working. A learner comparing the two files may be briefly confused about which is which. | Reword: the demo shows the **fix** (and contrasts with the buggy version in `exercises/ex07_kangaroo.py`); same small touch-up to the module docstring's "Kangaroo bug" phrasing. |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Reading, all "run and show output" blocks | **18 two-fence blocks** (`python` call fence + separate `text` output fence) plus **2 bare `python` statement blocks with no output** — the G1 / Decision 7 anti-pattern. Pairs (python-line / text-line): 113/117, 127/132, 161/166, 189/193, 288/294, 322/326, 332/336, 354/359, 379/384, 399/406, 422/428, 463/468, 474/481, 544/554, 594/599, 659/668, 734/738, 747/751. Bare statements: line 80 (`queen = Card(1, 12)`) and line 316 (`small_deck = Deck([queen, six])`). All existing `text` fences already use `>>>` prompts correctly; `def`/`class` blocks stay `python`. | Merge each pair into a single `text` fence with `>>>` prompts (ch13–17 style); convert the two bare statement blocks to `>>>` text fences. |
| B.2 | 🟡 | Reading, Attribution footer | Bare "Original copyright: Copyright 2024…" — G6 / Decision 1. ch18 → **book Chapter 17** (instructions file already says "Book Ch. 17"). | Approved phrasing: "Adapted from Chapter 17 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey ([CC BY-NC-SA 4.0](…))." Keep the remaining footer lines. |
| B.3 | 🟡 | Reading, Exercises section | No Code Exploration section (G5), and `demo_inheritance.py` is **not discoverable from the reading at all**. It contains complete solutions to all seven exercises (`Trick.find_winner`, the six `PokerHand` methods, and the fixed `Kangaroo`), so the solutions warning is required (Decision 11). The instructions file already scopes the warning correctly. | Add "## Code Exploration" before "## Exercises": link the demo, summarize (class hierarchy `Card` → `Deck` → `Hand` → `BridgeHand`, comparison operators, MRO debugging, plus the exercise solutions), with the work-the-exercises-first warning. |
| B.4 | 🟡 | Demo | Seven complete exercise solutions embedded with **no `# NOTE` solution markers** (Decision 11; ch09/ch13/ch15/16/17 pattern). | Add `# NOTE` markers: above the `# --- Exercise solutions ---` section header (covering `Trick` + `PokerHand`), and above the `Kangaroo` section (worded as the solution to Exercise 7). One per-class marker per the ch16/17 pattern. |
| B.5 | 🟡 | Reading, Exercises intro | The VA material is a prose one-liner naming four prompts about OOP — G3 / Decisions 13–16 require the named "Virtual assistant exercises" subsection with topics aligned 1:1 with the instructions. The instructions list **three** topics: (1) OOP pros and cons (the one-liner's four prompts, incl. "favor composition over inheritance" and LSP), (2) totally ordered sets, (3) debugging the Kangaroo bug. Topic 3 overlaps Exercise 7's own VA prompt ("ask your coding assistant…") — keep both, but the subsection should mirror the instructions. | Retrofit to the ch15–17 subsection format with the three topics, keeping the "Full interactive prompts are in your Copilot instructions" closer. |
| B.6 | 🔵 | Reading, "Add, remove, shuffle and sort" (~line 399) | The `random.seed(3)` transcript output was re-run and **matches exactly** on Python 3.14 (as does the later BridgeHand deal) — no correction needed. Decision 12 nevertheless asks for a short note that exact values vary by Python version. No prior chapter needed one (outputs matched or were already corrected), so no established in-reading precedent. | Optional: half a sentence after the shuffle block ("…the exact order depends on your Python version — the seed makes it repeatable, not universal."). See Open question 1. |
| B.7 | 🔵 | Reading, Exercise 3 (~line 693) | "The file starts from the reading's outline (the Ace-counting lines are already in place)" — the reading no longer *contains* an outline (it lives in the scaffold, per the scaffold convention). | "The file starts from an outline with the Ace-counting lines already in place…". |

**Verified consistent:** all seven `exercises/*.py` links and the ch15 cross-chapter link resolve; no `python` fence contains `>>>` (all `>>>` blocks are already `text`); type annotations complete and modern except A.2/A.3; no images, data files, or Jupyter artifacts in the chapter; glossary entries correct.

## C. Pedagogical quality & improvements

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 💡 | Exercise set | Seven exercises with the best dependency management in the set: ex04 ships a *working* `has_straight` from ex03, ex06 ships a *working* `check_sets` from ex05, and ex07's runnable-file form (no doctests — the *surprise* is the point) is exactly the right shape for a cautionary tale. The ex04 straight-flush counter-example (straight + flush that aren't the same five cards) is the single most valuable test case in the poker arc and is well placed. No gaps worth filling. | — |
| C.2 | 💡 | `check_sets` greedy match | The solution (demo + ex05/ex06 working copies) consumes the *first* rank count ≥ each needed size, which is only correct if `need_list` is passed in **descending** order (`check_sets(2, 3)` on a full house wrongly returns `False`). The demo's docstring documents the descending requirement, but nothing tells the learner why. | Optional: one sentence in the reading's Exercise 5 (or the ex05 docstring) explaining that needs are matched greedily, so request the largest sets first. Low value — ex06's `check_sets(3, 2)` happens to be in the right order. |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🔵 | Reading, "Debugging" (`mro` transcript, ~line 612) | The `mro()` output is wrapped across two lines with a leading space, as in the book. A real 3.14 REPL prints it on one line; the wrapped form is a typesetting convenience, not a transcript. Same style appears elsewhere in the set without complaint. | Leave as-is unless the author wants strict single-line REPL output (would apply to other chapters too — flag for the front-matter verdict if so). |

## Verified clean

- **Compile:** `py_compile` passes on the demo + all 7 scaffolds (Python 3.14.4).
- **Full reading transcript re-run and matching** (reference code in `/tmp`):
  `Card.suit_names`, `suit_names[0]` → `'Clubs'`, `rank_names[11]` → `'Jack'`;
  `queen.suit, queen.rank` → `(1, 12)`; `queen` → `Queen of Diamonds`;
  pre-`__eq__` default comparison is identity (not equivalent);
  `__eq__` → `True`; `six` → `6 of Diamonds`; `queen == six` → `False`;
  `queen != queen2` → `False`, `queen != six` → `True`;
  pre-`__lt__`: `TypeError: '<' not supported between instances of 'Card' and 'Card'`
  (message text verified verbatim on 3.14); `six < queen` → `True`;
  `queen < queen2` / `queen > queen2` → `False`/`False`;
  `queen <= queen2` → `True`, `queen <= six` → `False`, `queen >= six` → `True`;
  `len(deck.cards)` → `52`; `str(small_deck)` →
  `'Queen of Diamonds\n6 of Diamonds'`; printed deck on two lines;
  `take_card` → `Ace of Spades`, `51`; `put_card` → `52`;
  **`random.seed(3)` shuffle → `2 of Diamonds / 4 of Hearts / 5 of Clubs / 8 of Diamonds`
  — exact match on 3.14**; sort → `2/3/4/5 of Clubs`;
  `hand.label` → `'player 1'`; deal → `Ace of Spades`;
  **second `random.seed(3)` + `move_cards(hand, 5)` → `4 of Diamonds / King of Hearts /
  10 of Hearts / 10 of Clubs / Queen of Diamonds`, HCP → 5 — exact match**;
  `find_defining_class(hand, 'shuffle')` → `<class '__main__.Deck'>`;
  `'high_card_point_count'` → `<class '__main__.BridgeHand'>`; `mro()` →
  `[BridgeHand, Hand, Deck, object]`.
- **Demo:** runs end-to-end (exit 0), no artifacts; `python3 -m doctest` →
  **104/104 pass**; the exercise-solution outputs match the scaffolds' doctest
  expectations. Only blemishes: the double `@staticmethod` (A.1) and the
  Kangaroo fix-vs-bug wording (A.4).
- **Scaffold achievability (demo solutions injected, run in `/tmp`):**
  ex01–ex06 all pass their doctests (`Test passed.` ×6).
- **ex07:** runs and reproduces the reading's transcript exactly — both
  pouches print `wallet / car keys / <__main__.Kangaroo object at 0x…>`,
  the shared-list bug intact (the mutable-default bug was preserved through
  the 2026-08-17 restructuring, per the CHANGELOG bug-fix entry).
- **Scaffold shape:** module docstring = exercise text, helper marker
  `# ---- Working helpers … ----` present where helpers exist,
  `doctest.testmod(verbose=True)` runners (ex07: runnable `main` instead —
  correct for a cautionary tale), no solution code leaked.
- **Exercise count:** 7 = 7 = 7 (reading / instructions / scaffolds).
- **Instructions file:** Socratic tone, anti-spoiler policy, "Solution
  awareness" warning (correctly scopes all seven solutions to the demo),
  per-exercise `File:` refs all resolve, three VA topics present, common
  pitfalls cover the mutable default, MRO, `super()` (noted as
  out-of-scope), override-vs-extend, and `isinstance` vs `type`.

## Open questions

**Resolved 2026-08-18:** the author approved both — see Decisions Log
item 17 in `EDITORIAL_PASS.md` (OQ1 yes, add the version caveat;
OQ2 yes, annotate `other: Deck`). The full findings list was approved for
application in the same ruling.

1. **Seeded-random caveat (B.6):** the `random.seed(3)` outputs match
   Python 3.14 exactly, so no correction was needed. Still add the
   Decision-12 half-sentence noting that exact seeded values vary by
   Python version? Editor leans **yes, minimal** — one parenthetical after
   the first shuffle block, for consistency with the ruling (and because a
   learner on 3.13/3.15 who shuffles and gets a different order may doubt
   their code).
2. **`other: Deck` annotation (A.2):** annotate the polymorphic `other`
   parameter as `Deck` (reading + demo), or leave it bare to mirror the
   book and signal "any object with `put_card`"? Editor leans
   **`other: Deck`** (it is accurate — `Hand` *is* a `Deck` — and keeps the
   full-annotation convention the rest of the chapter follows).
