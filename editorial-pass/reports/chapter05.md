# Chapter 5 Report — Functions and Interfaces

**Files:** `chapter05/reading-05-functions-and-interfaces.md` (409 lines),
`chapter05/draw_square.py`, `draw_shapes.py`, `draw_snail.py`,
5 scaffold files in `chapter05/exercises/`,
`.github/instructions/chapter05.instructions.md`

## Summary

Healthy chapter. No blockers. The reading's code is correct, the three demos
run, all five scaffolds are well-formed visual exercises, and the instructions
map 1:1 (including a nice warm-up/capstone structure). Findings are mostly
conventions and leftovers: Jupyter-era image filenames, an orphaned `jump`
helper, a meta-reference to "the original Jupyter notebooks," and a
non-standard helper-marker comment. Effort to fix: low (~30 min).

## A. Technical accuracy

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| ✅ | Reading code | `square`, `polygon`, `polyline`, `arc`, `circle` all correct; stack-diagram values verified (`circle(30)` → `arc(30, 360)` → `polyline(n=30, length≈6.28, angle=12)`); keyword-argument example correct. | — |
| ✅ | Demos | `draw_square.py`, `draw_shapes.py`, `draw_snail.py` all compile; logic matches the reading's functions; each ends with `exitonclick()`. | — |
| ✅ | Scaffolds | All 5 compile; visual `__main__` blocks per the turtle-exercise convention; no doctests expected; no solution leakage. | — |

## B. Consistency & conventions

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | `images/jupyturtle_pie.png`, `images/jupyturtle_flower.png` | Jupyter-era filenames in a repo whose stated convention is "replaced jupyturtle with standard turtle." The names advertise a dependency the book no longer has (and will confuse anyone grepping the repo). | Rename to `pie-chart.png` / `flower.png` (or similar) and update the two image refs in the reading. |
| 🟡 | reading, "The turtle module": "Unlike the `jupyturtle` module used in the original Jupyter notebooks, the standard `turtle` module draws in a separate window." | Meta-reference: a self-directed learner has never seen the Jupyter notebooks and doesn't need to know jupyturtle exists. This sentence explains a migration decision, not a learning goal. | Replace with something like: "The `turtle` module draws in a separate window that pops up when you run your code." (The migration story belongs in the README/CHANGELOG, where it already is.) |
| 🟡 | reading, Attribution footer | Missing book-chapter reference per Decisions Log. | "Adapted from Chapter 4 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey (CC BY-NC-SA 4.0)." |
| 🔵 | `exercises/ex04_pie_chart.py:14`, `ex05_flower.py:14` | Helper marker is `# Helpers from the chapter (see the "Refactoring" section in the reading)` — non-standard. AGENTS.md specifies `# ---- Working helpers from the chapter's reading (not part of the exercise) ----`, which is what ch15/17/18/19 use. | Standardize to the AGENTS.md marker (or update AGENTS.md if you prefer the shorter form — but pick one). |
| 🔵 | reading, line 209 (stack-diagram text block) | Bare ` ``` ` fence; should be ` ```text `. (Same class of issue as ch04's traceback fence.) | Tag as `text`. |
| 🔵 | reading, first code block | Imports `right` but never uses it in the reading's examples. Harmless, but the reading elsewhere is careful about "only import what you use." | Drop `right` from that first import (it reappears where needed). |

## C. Pedagogical quality & improvements

| Sev | Location | Issue | Suggested fix |
|-----|----------|-------|---------------|
| 🟡 | reading, "Turtle Helpers for Exercises" — defines `jump()` | **Orphaned helper:** none of the six exercises uses `jump` (the flower exercise uses arc-based petals, not the book's jump-based flower). The section says "you'll need a couple more turtle functions" for the exercises, which is no longer true. | Either (a) delete the `jump` section (penup/pendown are still shown in `draw_shapes.py`), or (b) keep it but reframe as "another useful helper" without claiming the exercises need it. I recommend (a) — it also shortens the chapter. |
| 💡 | reading, "Approximating a circle" | The `turtle.speed()` tip is good, but the demos use `speed(0)`/`speed(1)` while the reading's inline snippets don't set speed at all — a learner running the snippets sees a visibly slow turtle and may think something is wrong. | One sentence: "In the REPL the turtle draws at default speed; the provided scripts set `turtle.speed(0)` for faster drawing." |
| 💡 | instructions, structure | The warm-up → VA → exercises → capstone structure is the best exercise flow so far in the book. Consider whether other chapters should adopt the same shape (noted for the global pass). | No ch05 change. |
| — | Author's open question 1 (next-chapter links) | Candidate location: end of chapter, before Attribution. | Pending global decision. |
| — | Author's open question 2 (`examples/` dirs) | Strong candidate chapter: `draw_square.py`, `draw_shapes.py`, `draw_snail.py` are exactly the "runnable examples from the reading" you described — they already exist as flat files. An `examples/` dir here would be `examples/draw_square.py` etc. Note the reading currently doesn't *link* to `draw_shapes.py` or `draw_snail.py` at all (only the instructions' warm-up/capstone mention them) — worth fixing regardless of the directory decision. | See open question 2 below. |
| 🔵 | VA-exercise consistency (cross-chapter) | ch05's VA exercise (spiral) appears in the reading as Exercise 6; ch04's five VA exercises exist *only* in the instructions file. Inconsistent treatment of the same book feature. | Decide globally: VA exercises in readings (visible to all learners) or agent-only (ch04 style)? Then align both chapters. |

## Verified clean

- All reading code verified correct (see A.1).
- All 5 scaffolds compile; visual `__main__` convention followed; `exitonclick()` present.
- All links and images resolve (pre-pass sweep).
- Instructions file maps 1:1 to the reading's 6 exercises; Socratic style intact.
- No doctests expected (visual exercises) — consistent with the scaffold convention.

## Open questions

1. **`jump` helper:** delete (recommended) or reframe?
2. **VA exercises global policy:** in-reading (ch05 style) or agent-only (ch04 style)?
3. **Helper-marker comment:** standardize ch05 to the AGENTS.md form (recommended)?
4. **`draw_shapes.py`/`draw_snail.py` links:** add links from the reading to these demos regardless of the `examples/` decision? (I recommend yes — they're currently discoverable only via the agent.)
