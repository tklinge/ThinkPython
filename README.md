# Think Python — Self-Directed Learning Edition

*Think Python: How to Think Like a Computer Scientist* (3rd edition) by Allen B. Downey, adapted for self-directed learning with AI pair-programming assistants.

- **Adapter:** [Titus Klinge](https://titusklinge.com)
- **Original author:** [Allen B. Downey](https://allendowney.com)
- **Upstream source:** [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)
- **Text license:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Code license:** [MIT License](https://mit-license.org/) (per-file)

---

## How to Use This Repository

This repository is designed for **self-directed learning with GitHub Copilot** (or compatible AI coding assistants) in VS Code.

1. Open the repository in VS Code
2. Start with **Chapter 1** (Setup) and work through chapters in order
3. Read each `chapterNN/reading-NN-topic.md` file
4. Practice in the VS Code Python REPL or by running `.py` scripts
5. Ask Copilot for help with exercises (each chapter has tailored Copilot instructions)

No Jupyter notebooks required. No build step. Just read, code, and practice.

---

## Chapters

| # | Reading | Topic |
|---|---------|-------|
| [0](chapter00/reading-00-introduction.md) | Introduction | Course overview and how Copilot fits in |
| [1](chapter01/reading-01-setup.md) | Setup | VS Code, Python REPL, GitHub Copilot |
| [2](chapter02/reading-02-programming-as-a-way-of-thinking.md) | Programming as a Way of Thinking | Numbers, expressions, types, operators |
| [3](chapter03/reading-03-variables-and-statements.md) | Variables and Statements | Assignment, variables, state diagrams |
| [4](chapter04/reading-04-functions.md) | Functions | Defining functions, parameters, `for` loops, type hints |
| [5](chapter05/reading-05-functions-and-interfaces.md) | Functions and Interfaces | Turtle graphics, composition, interfaces |
| [6](chapter06/reading-06-conditionals-and-recursion.md) | Conditionals and Recursion | `if`/`else`, booleans, recursion |
| [7](chapter07/reading-07-return-values.md) | Return Values | `return`, incremental development, `None` |
| [8](chapter08/reading-08-iteration-and-search.md) | Iteration and Search | `while` loops, `break`, `continue`, debugging |
| [9](chapter09/reading-09-strings-and-regular-expressions.md) | Strings and Regular Expressions | Immutability, string methods, `re` module |
| [10](chapter10/reading-10-lists.md) | Lists | Mutable sequences, aliasing, list methods |
| [11](chapter11/reading-11-dictionaries.md) | Dictionaries | Key-value pairs, counting, memoization |
| [12](chapter12/reading-12-tuples.md) | Tuples | Immutable sequences, assignment, comparison |
| [13](chapter13/reading-13-text-analysis-and-generation.md) | Text Analysis and Generation | Word frequencies, Markov analysis |
| [14](chapter14/reading-14-files-and-databases.md) | Files and Databases | File I/O, pickling, persistent storage |
| [15](chapter15/reading-15-classes-and-functions.md) | Classes and Functions | Programmer-defined types, pure functions |
| [16](chapter16/reading-16-classes-and-methods.md) | Classes and Methods | `__init__`, `__str__`, operator overloading |
| [17](chapter17/reading-17-classes-and-objects.md) | Classes and Objects | Objects as data, polymorphism, debugging |
| [18](chapter18/reading-18-inheritance.md) | Inheritance | Class hierarchies, card games, class design |
| [19](chapter19/reading-19-python-extras.md) | Python Extras | Sets, `defaultdict`, list comprehensions, type hints |
| [20](chapter20/reading-20-final-thoughts.md) | Final Thoughts | Next steps, debugging strategies, communities |

---

## Repository Structure

```
ThinkPython/
├── chapter00/ ... chapter20/     # Migrated chapter folders
│   ├── reading-NN-topic.md       # Main chapter reading
│   ├── demo_*.py                 # Supporting scripts with exercises
│   └── images/                   # Chapter-specific diagrams
├── .github/
│   ├── copilot-instructions.md   # Global Copilot agent instructions
│   └── instructions/
│       └── chapterNN.instructions.md  # Per-chapter coaching flows
├── data/                         # Shared data files (words.txt, photos, etc.)
├── AGENTS.md                     # AI agent development instructions
├── README.md                     # This file
├── LEARNING_PATH.md             # Learner entry point and chapter index
```

---

## Adaptation Log

| Date | Chapter | Summary |
|------|---------|---------|
| 2026-06-20 | All notebooks | Added local adaptation notices and standardized attribution footers |
| 2026-06-26 | `chap01` → `chapter02` | Migrated Chapter 1 notebook; added conceptual intro, REPL examples, `chaos.py` |
| 2026-06-26 | `chap02` → `chapter03` | Migrated Chapter 2; added `demo_input.py`, `demo_print.py`, Copilot guidance |
| 2026-08-03 | `chap04` → `chapter05` | Migrated Chapter 4; converted jupyturtle to standard turtle; added `draw_*.py` scripts |
| 2026-07-10 | `chap05` → `chapter06` | Migrated Chapter 5; replaced magics with transcript examples; added `countdown.py`, `draw_tree.py` |
| 2026-07-10 | `chap06` → `chapter07` | Migrated Chapter 6; added `test_return_values.py`; replaced stack diagram with static SVG |
| 2026-07-21 | `chap07` → `chapter08` | Migrated Chapter 7; added `demo_iteration_search.py` with doctests |
| 2026-07-23 | `chap08` → `chapter09` | Migrated Chapter 8; added `demo_strings_re.py`; converted shell commands to terminal examples |
| 2026-07-24 | `chap09` → `chapter10` | Migrated Chapter 9; added `demo_lists.py` with exercise functions and doctests |
| 2026-07-27 | `chap10` → `chapter11` | Migrated Chapter 10; added `demo_dictionaries.py` with doctests |
| 2026-08-04 | `chap11` → `chapter12` | Migrated Chapter 11; added `demo_tuples.py` with doctests |
| 2026-06-27 | `chap12` → `chapter13` | Migrated Chapter 12; added `demo_text_analysis.py` with Markov analysis |
| 2026-07-28 | `chap13` → `chapter14` | Migrated Chapter 13; added `demo_files_and_databases.py` |
| 2026-07-28 | `chap14` → `chapter15` | Migrated Chapter 14; added `demo_classes_and_functions.py`; replaced diagrams with SVGs |
| 2026-08-06 | `chap15` → `chapter16` | Migrated Chapter 15; added `demo_classes_and_methods.py` |
| 2026-08-09 | `chap16` → `chapter17` | Migrated Chapter 16; added `demo_classes_and_objects.py`, `draw_shapes.py` |
| 2026-07-26 | `chap17` → `chapter18` | Migrated Chapter 17; added `demo_inheritance.py` with Card, Deck, Hand classes |
| 2026-07-27 | `chap18` → `chapter19` | Migrated Chapter 18; added `demo_python_extras.py` |
| 2026-08-11 | `chap19` → `chapter20` | Migrated Chapter 19; converted cross-references to repo chapter numbers |
| 2026-08-12 | All | Phase 2 cleanup: removed notebooks, thinkpython/ package, `__pycache__` dirs |

---

This adaptation does not imply endorsement by the original author.
