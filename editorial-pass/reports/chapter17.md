# Chapter 17 — Classes and Objects (report-only)

**Scope:** `reading-17-classes-and-objects.md`,
`demo_classes_and_objects.py`, `draw_shapes.py`,
`exercises/ex01_line_eq.py` … `ex05_circle_class.py`,
`images/` (4 SVGs), `.github/instructions/chapter17.instructions.md`.

**Verified against:** Python 3.14.4. The full reading transcript sequence
re-run with reference code in `/tmp` (never in the repo); the demo ran
end-to-end in the chapter dir (exit 0) and left no artifacts; all four
doctested scaffolds verified achievable with reference solutions in `/tmp`
(ex05 is the visual capstone — compiles, stub shape checked by inspection).

## Summary

The chapter is technically clean — the entire Point/Line/Rectangle/copy
transcript sequence re-runs and matches, including the load-bearing shallow-copy
bug (`box1` silently moves with `box2`, verified). The five scaffolds are
well-built and achievable, and the instructions file is thorough (it is one of
the strongest in the set). The work here is the standard retrofit pile: 9
two-fence blocks (G1), **4 SVGs → Mermaid** (G2 — the largest SVG batch
remaining, all deferred to this pass by Decision 6), a missing Code
Exploration section (G5 — notably, **neither demo is linked from the
reading at all**), the footer book-chapter reference (G6), the VA subsection
(G3), and Decision-11 solution markers in the demo. Plus one real defect: the
demo's closing message tells the learner to run `draw_axes.py`, which does
not exist. Effort: **moderate** — mostly the four diagram rewrites.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🔴 | Demo `__main__`, final print (~line 423) | `print('For visual output, run draw_shapes.py or draw_axes.py in this folder.')` — **`draw_axes.py` does not exist** (the only turtle script in the chapter is `draw_shapes.py`). A learner who follows the message gets a file-not-found. | Drop `or draw_axes.py`. |
| A.2 | 🟡 | Demo `Rectangle.__init__` | `def __init__(self, width, height, corner) -> None:` — no parameter annotations, unlike every other constructor in the demo (and the scaffolds). Carried over from the reading, where the same gap exists (A.3). | `width: float, height: float, corner: Point`. |
| A.3 | 🟡 | Reading, "Creating a Rectangle" class block | `def __init__(self, width, height, corner):` — bare parameters, while `Point.__init__`/`Line.__init__` in the same chapter carry `float`/`Point` annotations. Breaks the chapter's own "full, modern annotations" convention. | `def __init__(self, width: float, height: float, corner: Point) -> None:`. |
| A.4 | 🔵 | Reading, "Creating a Line" (~line 130) | "When we call `print` and pass **`line`** as a parameter, `print` invokes `__str__` on `line`… string representation of the `line`." — the variable in the transcript is `line1`. | Say `line1` (three places in that paragraph). |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Reading, all "run and show output" blocks | **9 two-fence blocks** (`python` call fence + separate `text` output fence) — the G1 / Decision 7 anti-pattern. Representative lines: 43/48, 69/77, 94/99, 122/127, 165/170, 261/267, 332/338, 364/369, 418/424. The six turtle blocks are single `python` fences with no output — already correct, matching ch05's turtle style. | Merge each pair into a single `text` fence with `>>>` prompts; keep `def`/`class` blocks and turtle scripts in `python` fences. |
| B.2 | 🟡 | Reading, Attribution footer | Bare "Original copyright: Copyright 2024…" — G6 / Decision 1 requires the book-chapter reference. ch17 → **book Chapter 16** (instructions file already says "Book Ch. 16"). | Replace with the approved phrasing: "Adapted from Chapter 16 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey ([CC BY-NC-SA 4.0](…))." Keep the remaining footer lines. |
| B.3 | 🟡 | Reading, Exercises section | No Code Exploration section (G5), and **neither demo is discoverable from the reading** (Decision 9: link demos that are only discoverable via the agent). `demo_classes_and_objects.py` contains **solutions to all five exercises**, so the solutions warning is required (Decision 11); `draw_shapes.py` contains no solutions. | Add "## Code Exploration" before "## Exercises": link `demo_classes_and_objects.py` (geometric classes, shallow vs. deep copy, equivalence vs. identity, polymorphism — with the complete-solutions warning) and `draw_shapes.py` (visual turtle version of the reading's axes + rectangle; no exercise solutions). |
| B.4 | 🟡 | Demo | Five complete exercise solutions embedded (`Line.__eq__`, `Line.midpoint`, `Rectangle.midpoint`, `Rectangle.make_cross`, and the whole `Circle` class) with **no `# NOTE` solution markers** (Decision 11; ch09/ch13/ch15/ch16 pattern). The instructions file already carries the "Solution awareness" warning. | Add `# NOTE: … complete solution to Exercise N … — coach with hints, don't paste this in.` above each of the five solution members (or one per-class marker covering `Circle`). |
| B.5 | 🟡 | Reading, Exercises intro | The VA topic is a prose one-liner ("For these exercises, consider asking your coding assistant for help…") — G3 / Decisions 13–14 require the named "Virtual assistant exercises" subsection with a topic list aligned 1:1 with the instructions. Instructions list two VA topics: (1) making objects immutable, (2) getting help with the Point/Line/Rectangle exercises (include the class definitions in the prompt). | Retrofit to the ch15/16 subsection format with the two topics verbatim-mapped, keeping the "Full interactive prompts are in your Copilot instructions" closer. (Note the reading's Debugging section already plants topic 1 with "ask your coding assistant" — the subsection makes it a proper exercise.) |
| B.6 | 🔵 | `images/`: `state-diagram-point.svg`, `object-diagram-line.svg`, `object-diagram-rectangle.svg`, `shallow-copy-diagram.svg` | **4 SVG diagrams** — the largest remaining G2 / Decision 6 batch, explicitly deferred to ch17's pass. All four are simple reference/attribute diagrams, fully representable in the `flowchart LR` style already used in ch10/ch11/ch15. | Convert each in place (alt text already present) and delete the SVGs + `images/` dir. Shapes: (1) `start --> Point(x=0, y=0)`; (2) `line1 --> Line(p1→, p2→)` → `Point(0,0)` / `Point(300,0)`; (3) `box1 --> Rectangle(width=100, height=50, corner→)` → `Point(30, 20)`; (4) `box1 --> Rectangle(100, 50, corner→)` and `box2 --> Rectangle(160, 90, corner→)`, both arrows to the **same** `Point(60, 40)` node, caption "shared by both — shallow copy". |
| B.7 | 🔵 | `draw_shapes.py` | The script flips the y-axis (`setpos(self.p1.x, -self.p1.y)` with a negative corner, `Point(30, -20)`) to implement the chapter's stated convention ("(0, 0) upper-left, y grows **down**"), whereas the reading's inline `draw` methods use raw coordinates — so a learner who runs the reading's turtle code verbatim sees an upside-down picture of the diagrams. The script is the *correct* adaptation; the prose doesn't flag the discrepancy. | Optional one-sentence note (in Code Exploration or the "Creating a Line" turtle intro): the reading's turtle calls use raw coordinates for simplicity, while `draw_shapes.py` flips the y-axis to match the screen convention. See Open question 1. |

**Verified consistent:** both `images/*.svg` refs and all five `exercises/*.py` links resolve (until B.6 deletes the SVGs); cross-chapter links (ch05 ×2) resolve; the glossary is minimal but correct; no `python` fence contains `>>>`; no data files or Jupyter artifacts; demo docstrings/doctests all pass (`python3 -m doctest` clean — the demo runs, and the class doctests were re-checked in the run).

## C. Pedagogical quality & improvements

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 💡 | Reading, "Creating a Line" → `draw` | The prose explains `__str__` composition (`Line.__str__` invoking `Point.__str__`) beautifully — the best "delegation by stringification" moment in the book's OOP arc. No change; noted so it isn't disturbed in the fence conversion. | — |
| C.2 | 💡 | Exercise set | Five exercises, good spread (equality, geometry ×2, composition, new-class capstone), 1:1 with instructions and scaffolds. `Line.__eq__`'s transitivity caveat is well placed. `ex04`'s embedded "working `Line.midpoint` from Exercise 2" and `ex05`'s embedded "working `Rectangle.midpoint` from Exercise 3" are the right dependency management. No gaps worth filling — this is the strongest exercise set in the OOP part. | — |
| C.3 | 💡 | `demo_classes_and_objects.py` vs. reading | The demo's `Point.__eq__` adds an `isinstance` guard the reading's version omits. Pedagogically fine (the demo is reference code) and invisible to the scaffolds, but it means "copy the demo" and "copy the reading" diverge for that one method. | Leave as-is (noted in Verified clean); if the author wants byte-parity, add the guard to the reading's `__eq__` and the ex01 helper. |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🔵 | Reading, "Equivalence and identity" | "the default behavior for programmer-defined types — the result is `True` only if they are the same object, which they are not." Correct but dense in one sentence for readers meeting `is`/`==` semantics here. The chapter never actually names the phrase *default identity comparison*. | Optional: name it — "…they are the same object (the default **identity** behavior; `==` and `is` agree until you define `__eq__`)." Low value on its own; fold into any edit to the section. |

## Verified clean

- **Compile:** `py_compile` passes on both demos + all 5 scaffolds (Python 3.14.4).
- **Full reading transcript sequence re-run and matching** (reference code in `/tmp`): `Point(0, 0)`; `copy` + `translate` → `Point(300, 0)`; `translated` → `Point(0, 150)`; `Line` prints → `Line(Point(0, 0), Point(300, 0))` / `Line(Point(0, 0), Point(0, 150))`; before `__eq__` `p1 == p2` → `False`, after → `True`, `p1 is p2` → `False` throughout; `box1` → `Rectangle(100, 50, Point(30, 20))`; `box2.grow` → `Rectangle(160, 90, Point(30, 20))` with `box1` unchanged; **the shallow-copy bug reproduces**: after `box2.translate(30, 20)` → `Rectangle(160, 90, Point(60, 40))` and `box1` → `Rectangle(100, 50, Point(60, 40))` (moved!); `box1 is box2` → `False`, `box1.corner is box2.corner` → `True`; `deepcopy` → `box3.corner is box4.corner` → `False`; after `box3.translate(50, 30)` / `box4.grow(100, 60)` → `Rectangle(100, 50, Point(70, 50))` / `Rectangle(200, 110, Point(20, 20))`.
- **Demo:** runs end-to-end (exit 0), no artifacts, all printed values correct; the embedded exercise-solution outputs match the scaffolds' doctest expectations (`Point(150.0, 0.0)`, `Point(0.0, 75.0)`, `Point(80.0, 60.0)`, cross lines `Line(Point(80.0, 20.0), Point(80.0, 100.0))` / `Line(Point(130.0, 60.0), Point(30.0, 60.0))`). Only blemish: the dangling `draw_axes.py` mention (A.1).
- **Exercise achievability (reference solutions in `/tmp`):** ex01 11/11, ex02 9/9, ex03 4/4, ex04 5/5 doctests pass. ex05 (visual capstone) compiles; stub shape verified by inspection (helper marker, `Circle` stubs with docstring, `main()` capstone, no doctest runner — matches the turtle-scaffold convention).
- **Scaffold shape:** all five have module docstring = exercise text, `# ---- Working helpers ----` marker where helpers exist, `doctest.testmod(verbose=True)` runner (ex05: visual `main` instead), no solution code leaked.
- **Exercise count:** 5 = 5 = 5 (reading / instructions / scaffolds).
- **Instructions file:** Socratic tone, anti-spoiler policy, "Solution awareness" warning (correctly scopes which file carries solutions), per-exercise `File:` refs all resolve, VA topics (2) present, common pitfalls include the shallow-copy and turtle-coordinate traps.
- **Data:** none needed/used; no `data/` refs; no Jupyter artifacts.

## Open questions

**Resolved 2026-08-18:** the author approved both — see Decisions Log
item 16 in `EDITORIAL_PASS.md` (OQ1 yes, add the coordinate-flip note;
OQ2 leave the demo's `isinstance` guard as-is).

1. **Turtle coordinate flip (B.7):** add the one-sentence note that the
   reading's inline turtle calls use raw coordinates for simplicity while
   `draw_shapes.py` flips the y-axis to match the "y grows down" screen
   convention? Editor leans **yes** — otherwise a learner who runs the
   reading's code sees a picture mirrored against the diagrams and may
   think their `draw` method is wrong. (No code changes either way.)
2. **Demo `__eq__` parity (C.3):** leave the demo's `isinstance` guard as-is
   (editor's lean), or add the guard to the reading's `__eq__` + the ex01
   helper so "copy the reading" and "copy the demo" agree? Author call —
   the editor leans **leave as-is** (the guard is defensible reference code
   and the reading mirrors the book).
