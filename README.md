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

Everything in the repository runs. Of the 47 example programs, **44 pass their doctests** (run with `python3 -m doctest` from the chapter folder); the other 3 are `turtle` drawing programs with no pure functions to test — they import cleanly and need a display to draw. On the learner side, **65 of the 80 exercise scaffolds verify against their reference solutions** with zero failures. Of the other 15: 11 are turtle, REPL-only, or print-style exercises whose scaffolds deliberately carry no doctests; 2 are bug-hunt exercises whose reference is the one-line diagnosis; 1 is a project exercise whose reference is the pattern plus the expected count; and 1 is a paste-target meta-exercise where you supply the whole program. `CHANGELOG.md` records what this edition changes in Downey's original; [LICENSE.md](LICENSE.md) records what is covered by which license.

One pass is still in progress: the example programs in **chapters 09, 11–16, and 18–19** are complete, runnable, and built to each chapter's concepts, but still in their original framing — the remaining chapters have been re-themed as small missions (`mission_control.py` in ch02, the treasure hunt in ch10, the arcade world in ch17) and the rest are being brought up to that style one batch at a time.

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

Each chapter has a reading file (`reading-XX-topic.md`) and, in most cases, example programs in an `examples/` folder. Work through them in order.

| # | Book | Topic | Reading | Examples / Scripts | Exercise files | Difficulty |
|---|------|-------|---------|----------------|------------|
| [1](chapter01/reading-01-setup.md) | — | Setup | [reading-01-setup.md](chapter01/reading-01-setup.md) | [test_setup.py](chapter01/test_setup.py) | — | Foundational |
| [2](chapter02/reading-02-programming-as-a-way-of-thinking.md) | 1 | Programming as a Way of Thinking | [reading-02-programming-as-a-way-of-thinking.md](chapter02/reading-02-programming-as-a-way-of-thinking.md) | [mission_control.py](chapter02/examples/mission_control.py) | — | Foundational |
| [3](chapter03/reading-03-variables-and-statements.md) | 2 | Variables and Statements | [reading-03-variables-and-statements.md](chapter03/reading-03-variables-and-statements.md) | [pizza_party_planner.py](chapter03/examples/pizza_party_planner.py) | [exercises/](chapter03/exercises/) (5) | Foundational |
| [4](chapter04/reading-04-functions.md) | 3 | Functions | [reading-04-functions.md](chapter04/reading-04-functions.md) | [tour_poster.py](chapter04/examples/tour_poster.py), [merch_stand.py](chapter04/examples/merch_stand.py), [showtime_countdown.py](chapter04/examples/showtime_countdown.py) | [exercises/](chapter04/exercises/) (6) | Foundational |
| [5](chapter05/reading-05-functions-and-interfaces.md) | 4 | Functions and Interfaces | [reading-05-functions-and-interfaces.md](chapter05/reading-05-functions-and-interfaces.md) | [shapes_kit.py](chapter05/examples/shapes_kit.py), [snail.py](chapter05/examples/snail.py) | [exercises/](chapter05/exercises/) (5) | Foundational |
| [6](chapter06/reading-06-conditionals-and-recursion.md) | 5 | Conditionals and Recursion | [reading-06-conditionals-and-recursion.md](chapter06/reading-06-conditionals-and-recursion.md) | [rocket_launch.py](chapter06/examples/rocket_launch.py), [fractal_tree.py](chapter06/examples/fractal_tree.py), [guess_the_number.py](chapter06/examples/guess_the_number.py) | [exercises/](chapter06/exercises/) (4) | Foundational |
| [7](chapter07/reading-07-return-values.md) | 6 | Return Values | [reading-07-return-values.md](chapter07/reading-07-return-values.md) | [hero_map.py](chapter07/examples/hero_map.py), [recursive_math.py](chapter07/examples/recursive_math.py), [leap_year.py](chapter07/examples/leap_year.py) | [exercises/](chapter07/exercises/) (5) | Intermediate |
| [8](chapter08/reading-08-iteration-and-search.md) | 7 | Iteration and Search | [reading-08-iteration-and-search.md](chapter08/reading-08-iteration-and-search.md) | [word_list_report.py](chapter08/examples/word_list_report.py), [collatz_counter.py](chapter08/examples/collatz_counter.py), [letter_counter.py](chapter08/examples/letter_counter.py) | [exercises/](chapter08/exercises/) (6) | Intermediate |
| [9](chapter09/reading-09-strings-and-regular-expressions.md) | 8 | Strings and Regular Expressions | [reading-09-strings-and-regular-expressions.md](chapter09/reading-09-strings-and-regular-expressions.md) | [dracula_report.py](chapter09/examples/dracula_report.py), [regex_report.py](chapter09/examples/regex_report.py) | [exercises/](chapter09/exercises/) (4) | Intermediate |
| [10](chapter10/reading-10-lists.md) | 9 | Lists | [reading-10-lists.md](chapter10/reading-10-lists.md) | [backpack.py](chapter10/examples/backpack.py), [word_vault.py](chapter10/examples/word_vault.py), [map_sections.py](chapter10/examples/map_sections.py) | [exercises/](chapter10/exercises/) (4) | Intermediate |
| [11](chapter11/reading-11-dictionaries.md) | 10 | Dictionaries | [reading-11-dictionaries.md](chapter11/reading-11-dictionaries.md) | [word_frequency_report.py](chapter11/examples/word_frequency_report.py), [inverted_index.py](chapter11/examples/inverted_index.py), [fibonacci_memo.py](chapter11/examples/fibonacci_memo.py) | [exercises/](chapter11/exercises/) (5) | Intermediate |
| [12](chapter12/reading-12-tuples.md) | 11 | Tuples | [reading-12-tuples.md](chapter12/reading-12-tuples.md) | [stats_summary.py](chapter12/examples/stats_summary.py), [top_letter_report.py](chapter12/examples/top_letter_report.py), [packing_and_zip.py](chapter12/examples/packing_and_zip.py) | [exercises/](chapter12/exercises/) (6) | Intermediate |
| [13](chapter13/reading-13-text-analysis-and-generation.md) | 12 | Text Analysis and Generation | [reading-13-text-analysis-and-generation.md](chapter13/reading-13-text-analysis-and-generation.md) | [top_words_report.py](chapter13/examples/top_words_report.py), [vocabulary_stats.py](chapter13/examples/vocabulary_stats.py), [markov_pipeline.py](chapter13/examples/markov_pipeline.py) | [exercises/](chapter13/exercises/) (3) | Intermediate |
| [14](chapter14/reading-14-files-and-databases.md) | 13 | Files and Databases | [reading-14-files-and-databases.md](chapter14/reading-14-files-and-databases.md) | [find_duplicates.py](chapter14/examples/find_duplicates.py), [load_config.py](chapter14/examples/load_config.py), [word_counter_shelf.py](chapter14/examples/word_counter_shelf.py) | [exercises/](chapter14/exercises/) (3) | Intermediate |
| [15](chapter15/reading-15-classes-and-functions.md) | 14 | Classes and Functions | [reading-15-classes-and-functions.md](chapter15/reading-15-classes-and-functions.md) | [time_library.py](chapter15/examples/time_library.py), [copy_semantics.py](chapter15/examples/copy_semantics.py), [pure_vs_impure.py](chapter15/examples/pure_vs_impure.py) | [exercises/](chapter15/exercises/) (4) | Advanced |
| [16](chapter16/reading-16-classes-and-methods.md) | 15 | Classes and Methods | [reading-16-classes-and-methods.md](chapter16/reading-16-classes-and-methods.md) | [time_methods.py](chapter16/examples/time_methods.py), [money_arithmetic.py](chapter16/examples/money_arithmetic.py) | [exercises/](chapter16/exercises/) (2) | Advanced |
| [17](chapter17/reading-17-classes-and-objects.md) | 16 | Classes and Objects | [reading-17-classes-and-objects.md](chapter17/reading-17-classes-and-objects.md) | [world_builder.py](chapter17/examples/world_builder.py), [arcade_screen.py](chapter17/examples/arcade_screen.py) | [exercises/](chapter17/exercises/) (5) | Advanced |
| [18](chapter18/reading-18-inheritance.md) | 17 | Inheritance | [reading-18-inheritance.md](chapter18/reading-18-inheritance.md) | [deck_report.py](chapter18/examples/deck_report.py), [bridge_hand_deal.py](chapter18/examples/bridge_hand_deal.py), [mro_report.py](chapter18/examples/mro_report.py) | [exercises/](chapter18/exercises/) (7) | Advanced |
| [19](chapter19/reading-19-python-extras.md) | 18 | Python Extras | [reading-19-python-extras.md](chapter19/reading-19-python-extras.md) | [word_extras.py](chapter19/examples/word_extras.py), [invoice_builder.py](chapter19/examples/invoice_builder.py), [poker_card_stats.py](chapter19/examples/poker_card_stats.py), [test_word_extras.py](chapter19/examples/test_word_extras.py) (unittest suite) | [exercises/](chapter19/exercises/) (6) | Advanced |
| [20](chapter20/reading-20-final-thoughts.md) | 19 | Final Thoughts | [reading-20-final-thoughts.md](chapter20/reading-20-final-thoughts.md) | — | — | Foundational |

**Difficulty levels:**
- **Foundational** — core concepts, no prerequisites beyond the previous chapter
- **Intermediate** — builds on earlier material; exercises require combining multiple concepts
- **Advanced** — object-oriented design, class hierarchies, and more abstract thinking

---

## Repository Structure

```
ThinkPython/
├── chapter01/ ... chapter20/     # Migrated chapter folders
│   ├── reading-XX-topic.md       # Main chapter reading
│   ├── examples/                 # Example programs (never exercise solutions)
│   ├── exercises/                # Exercise scaffold files (exNN_name.py, doctests)
│   ├── images/ or photos/        # Chapter-specific figures / data dirs (only where used, e.g. ch05, ch14)
│   └── *.txt                     # Data files (words.txt, etc., where needed)
├── .github/
│   ├── copilot-instructions.md   # Global Copilot agent instructions
│   └── instructions/
│       └── chapterXX.instructions.md  # Per-chapter coaching flows
├── README.md                     # This file
├── LICENSE.md                    # CC BY-NC-SA 4.0 (text) + MIT (code)
├── CHANGELOG.md                  # What this edition changes in the original
└── AGENTS.md                     # Editing conventions (for people and AI assistants)
```

---

## What Comes Next?

After completing Chapter 20, you'll have a solid foundation in Python and experience with AI-assisted programming. Consider:

- **Building projects** — apply what you've learned to your own ideas
- **Reading more** — [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/), [Fluent Python](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056290/)
- **Exploring communities** — Python Discord, r/learnpython, local Python meetups

---

This adaptation does not imply endorsement by the original author.
