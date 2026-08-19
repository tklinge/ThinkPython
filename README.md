# Think Python — Self-Directed Learning Edition

*Think Python: How to Think Like a Computer Scientist* (3rd edition) by Allen B. Downey, adapted for self-directed learning with AI pair-programming assistants.

- **Adapter:** [Titus Klinge](https://titusklinge.com)
- **Original author:** [Allen B. Downey](https://allendowney.com)
- **Upstream source:** [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)
- **Text license:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Code license:** [MIT License](https://mit-license.org/) (per-file)

---

## How to Use This Repository

This course is designed for **self-directed learning with GitHub Copilot** (or a compatible AI coding assistant) in VS Code.

1. **Open this repository in VS Code**
2. **Start at Chapter 1** (Setup) and work through chapters in order
3. **Read** each chapter's markdown reading file
4. **Practice** in the VS Code Python REPL or by running demo scripts
5. **Ask Copilot** for help with exercises — each chapter has tailored coaching instructions

No Jupyter notebooks required. No build step. Just read, code, and practice.

> **Tip:** Code exercises live in `exercises/` folders as scaffold files you can run to check your work — most include doctests, a few are visual turtle programs or runnable scripts. The demo scripts may contain complete solutions (marked with `# NOTE`) — use them for verification, not copying.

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

Each chapter has a reading file (`reading-NN-topic.md`) and, in most cases, supporting Python scripts. Work through them in order.

| # | Book | Topic | Reading | Demo Script(s) | Exercises | Difficulty |
|---|------|-------|---------|----------------|------------|
| [1](chapter01/reading-01-setup.md) | — | Setup | [reading-01-setup.md](chapter01/reading-01-setup.md) | [test_setup.py](chapter01/test_setup.py) | — | Foundational |
| [2](chapter02/reading-02-programming-as-a-way-of-thinking.md) | 1 | Programming as a Way of Thinking | [reading-02-programming-as-a-way-of-thinking.md](chapter02/reading-02-programming-as-a-way-of-thinking.md) | [chaos.py](chapter02/chaos.py) | — | Foundational |
| [3](chapter03/reading-03-variables-and-statements.md) | 2 | Variables and Statements | [reading-03-variables-and-statements.md](chapter03/reading-03-variables-and-statements.md) | [demo_input.py](chapter03/demo_input.py), [demo_print.py](chapter03/demo_print.py) | — | Foundational |
| [4](chapter04/reading-04-functions.md) | 3 | Functions | [reading-04-functions.md](chapter04/reading-04-functions.md) | [demo_functions.py](chapter04/demo_functions.py) | [exercises/](chapter04/exercises/) (6) | Foundational |
| [5](chapter05/reading-05-functions-and-interfaces.md) | 4 | Functions and Interfaces | [reading-05-functions-and-interfaces.md](chapter05/reading-05-functions-and-interfaces.md) | [draw_square.py](chapter05/draw_square.py), [draw_shapes.py](chapter05/draw_shapes.py), [draw_snail.py](chapter05/draw_snail.py) | [exercises/](chapter05/exercises/) (5) | Foundational |
| [6](chapter06/reading-06-conditionals-and-recursion.md) | 5 | Conditionals and Recursion | [reading-06-conditionals-and-recursion.md](chapter06/reading-06-conditionals-and-recursion.md) | [countdown.py](chapter06/countdown.py), [draw_tree.py](chapter06/draw_tree.py) | [exercises/](chapter06/exercises/) (4) | Foundational |
| [7](chapter07/reading-07-return-values.md) | 6 | Return Values | [reading-07-return-values.md](chapter07/reading-07-return-values.md) | [demo_return_values.py](chapter07/demo_return_values.py) | [exercises/](chapter07/exercises/) (5) | Intermediate |
| [8](chapter08/reading-08-iteration-and-search.md) | 7 | Iteration and Search | [reading-08-iteration-and-search.md](chapter08/reading-08-iteration-and-search.md) | [demo_iteration_search.py](chapter08/demo_iteration_search.py) | [exercises/](chapter08/exercises/) (6) | Intermediate |
| [9](chapter09/reading-09-strings-and-regular-expressions.md) | 8 | Strings and Regular Expressions | [reading-09-strings-and-regular-expressions.md](chapter09/reading-09-strings-and-regular-expressions.md) | [demo_strings_re.py](chapter09/demo_strings_re.py) | [exercises/](chapter09/exercises/) (4) | Intermediate |
| [10](chapter10/reading-10-lists.md) | 9 | Lists | [reading-10-lists.md](chapter10/reading-10-lists.md) | [demo_lists.py](chapter10/demo_lists.py) | [exercises/](chapter10/exercises/) (4) | Intermediate |
| [11](chapter11/reading-11-dictionaries.md) | 10 | Dictionaries | [reading-11-dictionaries.md](chapter11/reading-11-dictionaries.md) | [demo_dictionaries.py](chapter11/demo_dictionaries.py) | [exercises/](chapter11/exercises/) (5) | Intermediate |
| [12](chapter12/reading-12-tuples.md) | 11 | Tuples | [reading-12-tuples.md](chapter12/reading-12-tuples.md) | [demo_tuples.py](chapter12/demo_tuples.py) | [exercises/](chapter12/exercises/) (6) | Intermediate |
| [13](chapter13/reading-13-text-analysis-and-generation.md) | 12 | Text Analysis and Generation | [reading-13-text-analysis-and-generation.md](chapter13/reading-13-text-analysis-and-generation.md) | [demo_text_analysis.py](chapter13/demo_text_analysis.py) | [exercises/](chapter13/exercises/) (3) | Intermediate |
| [14](chapter14/reading-14-files-and-databases.md) | 13 | Files and Databases | [reading-14-files-and-databases.md](chapter14/reading-14-files-and-databases.md) | [demo_files_and_databases.py](chapter14/demo_files_and_databases.py) | [exercises/](chapter14/exercises/) (3) | Intermediate |
| [15](chapter15/reading-15-classes-and-functions.md) | 14 | Classes and Functions | [reading-15-classes-and-functions.md](chapter15/reading-15-classes-and-functions.md) | [demo_classes_and_functions.py](chapter15/demo_classes_and_functions.py) | [exercises/](chapter15/exercises/) (4) | Advanced |
| [16](chapter16/reading-16-classes-and-methods.md) | 15 | Classes and Methods | [reading-16-classes-and-methods.md](chapter16/reading-16-classes-and-methods.md) | [demo_classes_and_methods.py](chapter16/demo_classes_and_methods.py) | [exercises/](chapter16/exercises/) (2) | Advanced |
| [17](chapter17/reading-17-classes-and-objects.md) | 16 | Classes and Objects | [reading-17-classes-and-objects.md](chapter17/reading-17-classes-and-objects.md) | [demo_classes_and_objects.py](chapter17/demo_classes_and_objects.py), [draw_shapes.py](chapter17/draw_shapes.py) | [exercises/](chapter17/exercises/) (5) | Advanced |
| [18](chapter18/reading-18-inheritance.md) | 17 | Inheritance | [reading-18-inheritance.md](chapter18/reading-18-inheritance.md) | [demo_inheritance.py](chapter18/demo_inheritance.py) | [exercises/](chapter18/exercises/) (7) | Advanced |
| [19](chapter19/reading-19-python-extras.md) | 18 | Python Extras | [reading-19-python-extras.md](chapter19/reading-19-python-extras.md) | [demo_python_extras.py](chapter19/demo_python_extras.py) | [exercises/](chapter19/exercises/) (6) | Advanced |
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
│   ├── reading-NN-topic.md       # Main chapter reading
│   ├── demo_*.py                 # Supporting scripts (some contain exercise solutions)
│   ├── exercises/                # Exercise scaffold files (exNN_name.py, doctests)
│   ├── images/                   # Chapter-specific diagrams
│   └── *.txt                     # Data files (words.txt, etc., where needed)
├── .github/
│   ├── copilot-instructions.md   # Global Copilot agent instructions
│   └── instructions/
│       └── chapterNN.instructions.md  # Per-chapter coaching flows
├── README.md                     # This file
└── CHANGELOG.md                  # Adaptation history
```

---

## What Comes Next?

After completing Chapter 20, you'll have a solid foundation in Python and experience with AI-assisted programming. Consider:

- **Building projects** — apply what you've learned to your own ideas
- **Reading more** — [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/), [Fluent Python](https://www.oreilly.com/library/view/fluent-python-2nd/9781492056290/)
- **Exploring communities** — Python Discord, r/learnpython, local Python meetups

---

This adaptation does not imply endorsement by the original author.
