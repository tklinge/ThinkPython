# Think Python — Self-Directed Learning Edition

*Think Python: How to Think Like a Computer Scientist* (3rd edition) by Allen B. Downey, adapted for self-directed learning with AI pair-programming assistants.

- **Adapter:** [Titus Klinge](https://titusklinge.com)
- **Original author:** [Allen B. Downey](https://allendowney.com)
- **Upstream source:** [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)
- **Text license:** [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) — see [LICENSE.md](LICENSE.md)
- **Code license:** [MIT](https://opensource.org/license/mit) — see [LICENSE.md](LICENSE.md)

---

## How to Use This Repository

This course is designed for **self-directed learning with GitHub Copilot** (or a compatible AI coding assistant) in VS Code.

1. **Open this repository in VS Code**
2. **Start at Chapter 1** (Setup) and work through chapters in order
3. **Read** each chapter's markdown reading file
4. **Practice** in the VS Code Python REPL, by running the chapter's example programs in its `examples/` folder, or by writing your own scripts
5. **Ask Copilot** for help with exercises — each chapter has tailored coaching instructions

No Jupyter notebooks required. No build step. Just read, code, and practice.

> **Tip:** Code exercises live in `exercises/` folders as scaffold files you can run to check your work — most include doctests, a few are visual turtle programs or runnable scripts. Each chapter's `examples/` folder has practical mini-programs built only from that chapter's concepts — run them to see the pieces fit together. They never contain exercise solutions; ask your AI assistant for hints, not answers.

---

## Try It in 5 Minutes

```bash
# 1. Clone and open the repository in VS Code
git clone https://github.com/tklinge/ThinkPython.git && code ThinkPython
```

```bash
# 2. From the chapter folder, run a worked example (Chapter 4: Functions)
cd ThinkPython/chapter04 && python3 examples/tour_poster.py
```

```bash
# 3. Run that chapter's worked-example doctests — you should see "Test passed."
python3 -m doctest examples/merch_stand.py -v | tail -3
```

```bash
# 4. Now run an exercise scaffold. Its doctests are the spec for code you
#    haven't written yet, so they fail — that red is the thing to fix.
python3 -m doctest exercises/ex01_print_right.py | head -5
```

5. Open `chapter04/exercises/ex01_print_right.py` in the editor, and in Copilot Chat (with the `#file` reference attached) ask: *"Give me a hint for exercise 1, not the solution."* The chapter's coaching instructions tell the assistant to make you predict, run, and explain before it gives anything away.

---

## Design Note: Why the Tutor Won't Give You the Answer

The interesting part of this repository is not the markdown — it is the arrangement that keeps an AI assistant from doing the exercise for you:

- **Reference solutions are agent-only.** Each chapter's `.github/instructions/chapterXX.instructions.md` carries a `## Reference Solutions` section. The coach checks your work against it and never shows or pastes it.
- **Doctests are the executable spec.** The verdict on your code comes from `doctest`, not from a model's opinion. Scaffold doctests are written so that a correct solution passes them.
- **Coaching flows are Socratic and per-exercise.** Each instructions file maps exercises 1:1 to the reading's numbered exercises, with `File:` refs, and escalates to hints only when you ask.
- **Concept boundaries.** Chapter N's examples use only constructs taught through chapter N — no f-strings before chapter 14, no `dict` before chapter 11 — so the assistant cannot solve your exercise in vocabulary you have not met yet.
- **Examples never contain exercise solutions.** They are worked programs in the chapter's own vocabulary, safe to open.

These are **prompt-level guardrails, not enforced sandboxing**: they shape what a well-behaved assistant does, and a determined learner can still ask for the answer. The scaffolds make the honest path the easy one.

---

## Status

All 20 chapters are migrated to markdown and have been through an editorial pass: readings, example programs, exercise scaffolds, coaching instructions, and licensing. Readings follow the upstream content and numbering (repo chapter N = book chapter N−1).

Everything in the repository runs. Of the 46 example programs, **37 carry doctests and all 37 pass** (310 doctests; run with `python3 -m doctest` from the chapter folder). The other 9 carry none by design: 3 are `turtle` drawing programs with no pure functions to test, and 6 are prompt-driven or report-only programs in the earlier chapters whose `main()` is a loop over `input()`. Every example compiles; the interactive ones are meant to be typed into, so they stop with `EOFError` if you close their stdin. On the learner side, **65 of the 80 exercise scaffolds verify against their reference solutions** with zero failures. Of the other 15: 11 are turtle, REPL-only, or print-style exercises whose scaffolds deliberately carry no doctests; 2 are bug-hunt exercises whose reference is the one-line diagnosis; 1 is a project exercise whose reference is the pattern plus the expected count; and 1 is a paste-target meta-exercise where you supply the whole program. `CHANGELOG.md` records what this edition changes in Downey's original; [LICENSE.md](LICENSE.md) records what is covered by which license.

Every example-bearing chapter is themed (the list is in [`CHANGELOG.md`](CHANGELOG.md)); each chapter's theme is chosen so the capability that chapter adds is what the program is doing -- regular expressions drive the newspaper copy desk in ch09, dictionaries fill the lexicographer's drawers in ch11, tuples get unpacked all over the puzzle night in ch12, `shelve` keeps the archive's index alive between runs in ch14, and mutation is the plot of the night depot in ch15.

---

## Course Coverage

This book covers the material typically found in an undergraduate CS1 course, including:

- Programming fundamentals and problem-solving
- Control structures (conditionals, loops)
- Functions and modular programming
- Data structures (lists, dictionaries, tuples)
- Object-oriented programming basics
- File handling and data processing
- Debugging and testing strategies

### Learning Approach

This book is designed for **self-driven learning** without the need for an instructor. You are the primary driver of your learning journey:

- Work through chapters at your own pace
- Pause and reflect on concepts as needed
- Revisit challenging topics without feeling rushed
- Customize your learning path based on your interests

### The Role of GitHub Copilot

Each chapter has tailored Copilot instructions (in `.github/instructions/`) that guide the AI assistant to coach you through exercises using a Socratic approach:

- **Prediction** — try to predict what code should do before running it
- **Experiment** — run your code and observe the actual result
- **Observation** — compare your prediction with what happened
- **Explanation** — ask Copilot for a hint, not the full solution

---

## Chapter Guide

Each chapter's folder holds its reading, an `examples/` folder of worked programs, and an
`exercises/` folder of scaffolds. Work through them in order. The chapter number links to
its reading and the exercise count to its `exercises/` folder; repo chapter N = book chapter
N−1.

| Ch. | Book | Topic | Example programs | Exercises | Level |
|:---:|:----:|-------|--------------------------|:---------:|------|
| [1](chapter01/reading-01-setup.md) | — | Setup | [test_setup.py](chapter01/test_setup.py) | — | Foundational |
| [2](chapter02/reading-02-programming-as-a-way-of-thinking.md) | 1 | Programming as a Way of Thinking | [mission_control.py](chapter02/examples/mission_control.py) | — | Foundational |
| [3](chapter03/reading-03-variables-and-statements.md) | 2 | Variables and Statements | [pizza_party_planner.py](chapter03/examples/pizza_party_planner.py) | [5](chapter03/exercises/) | Foundational |
| [4](chapter04/reading-04-functions.md) | 3 | Functions | [merch_stand.py](chapter04/examples/merch_stand.py), [showtime_countdown.py](chapter04/examples/showtime_countdown.py), [tour_poster.py](chapter04/examples/tour_poster.py) | [6](chapter04/exercises/) | Foundational |
| [5](chapter05/reading-05-functions-and-interfaces.md) | 4 | Functions and Interfaces | [shapes_kit.py](chapter05/examples/shapes_kit.py), [snail.py](chapter05/examples/snail.py) | [5](chapter05/exercises/) | Foundational |
| [6](chapter06/reading-06-conditionals-and-recursion.md) | 5 | Conditionals and Recursion | [fractal_tree.py](chapter06/examples/fractal_tree.py), [guess_the_number.py](chapter06/examples/guess_the_number.py), [rocket_launch.py](chapter06/examples/rocket_launch.py) | [4](chapter06/exercises/) | Foundational |
| [7](chapter07/reading-07-return-values.md) | 6 | Return Values | [hero_map.py](chapter07/examples/hero_map.py), [leap_year.py](chapter07/examples/leap_year.py), [recursive_math.py](chapter07/examples/recursive_math.py) | [5](chapter07/exercises/) | Intermediate |
| [8](chapter08/reading-08-iteration-and-search.md) | 7 | Iteration and Search | [collatz_counter.py](chapter08/examples/collatz_counter.py), [letter_counter.py](chapter08/examples/letter_counter.py), [word_list_report.py](chapter08/examples/word_list_report.py) | [6](chapter08/exercises/) | Intermediate |
| [9](chapter09/reading-09-strings-and-regular-expressions.md) | 8 | Strings and Regular Expressions | [house_style.py](chapter09/examples/house_style.py), [night_desk_report.py](chapter09/examples/night_desk_report.py) | [4](chapter09/exercises/) | Intermediate |
| [10](chapter10/reading-10-lists.md) | 9 | Lists | [backpack.py](chapter10/examples/backpack.py), [map_sections.py](chapter10/examples/map_sections.py), [word_vault.py](chapter10/examples/word_vault.py) | [4](chapter10/exercises/) | Intermediate |
| [11](chapter11/reading-11-dictionaries.md) | 10 | Dictionaries | [answer_box.py](chapter11/examples/answer_box.py), [headword_tally.py](chapter11/examples/headword_tally.py), [letter_index.py](chapter11/examples/letter_index.py) | [5](chapter11/exercises/) | Intermediate |
| [12](chapter12/reading-12-tuples.md) | 11 | Tuples | [cipher_wall.py](chapter12/examples/cipher_wall.py), [judge_scores.py](chapter12/examples/judge_scores.py), [pair_up.py](chapter12/examples/pair_up.py) | [6](chapter12/exercises/) | Intermediate |
| [13](chapter13/reading-13-text-analysis-and-generation.md) | 12 | Text Analysis and Generation | [the_impersonator.py](chapter13/examples/the_impersonator.py), [verbal_fingerprint.py](chapter13/examples/verbal_fingerprint.py), [vocabulary_range.py](chapter13/examples/vocabulary_range.py) | [3](chapter13/exercises/) | Intermediate |
| [14](chapter14/reading-14-files-and-databases.md) | 13 | Files and Databases | [collection_checksums.py](chapter14/examples/collection_checksums.py), [holdings_config.py](chapter14/examples/holdings_config.py), [index_shelf.py](chapter14/examples/index_shelf.py) | [3](chapter14/exercises/) | Intermediate |
| [15](chapter15/reading-15-classes-and-functions.md) | 14 | Classes and Functions | [depot_clocks.py](chapter15/examples/depot_clocks.py), [fare_desk.py](chapter15/examples/fare_desk.py), [shared_probe.py](chapter15/examples/shared_probe.py) | [4](chapter15/exercises/) | Advanced |
| [16](chapter16/reading-16-classes-and-methods.md) | 15 | Classes and Methods | [bakery_clock.py](chapter16/examples/bakery_clock.py), [till_totals.py](chapter16/examples/till_totals.py) | [2](chapter16/exercises/) | Advanced |
| [17](chapter17/reading-17-classes-and-objects.md) | 16 | Classes and Objects | [arcade_screen.py](chapter17/examples/arcade_screen.py), [world_builder.py](chapter17/examples/world_builder.py) | [5](chapter17/exercises/) | Advanced |
| [18](chapter18/reading-18-inheritance.md) | 17 | Inheritance | [four_hands.py](chapter18/examples/four_hands.py), [the_deck.py](chapter18/examples/the_deck.py), [who_says_so.py](chapter18/examples/who_says_so.py) | [7](chapter18/exercises/) | Advanced |
| [19](chapter19/reading-19-python-extras.md) | 18 | Python Extras | [deck_fairness.py](chapter19/examples/deck_fairness.py), [order_form.py](chapter19/examples/order_form.py), [test_word_extras.py](chapter19/examples/test_word_extras.py) (unittest suite), [word_extras.py](chapter19/examples/word_extras.py) | [6](chapter19/exercises/) | Advanced |
| [20](chapter20/reading-20-final-thoughts.md) | 19 | Final Thoughts | — | — | Foundational |

Chapter 2's exercises are REPL drills inside the reading, and Chapter 20 has none, so neither
has an `exercises/` folder.