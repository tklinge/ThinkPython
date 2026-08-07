# Think Python, 3rd edition

Jupyter notebooks and other material for the 3rd edition of *Think Python: How to Think Like a Computer Scientist*

by Allen B. Downey

## Local Adaptation Notice

This repository contains local adaptations by Titus Klinge.

- Adapter: [Titus Klinge](https://titusklinge.com)
- Upstream source: [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)
- Original work: *Think Python, 3rd edition* by Allen B. Downey
- Attribution: Original author and license notices are preserved in adapted notebooks.
- Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- Code license: Follow the code-license notice in each file or notebook (for example, MIT where indicated).
- Note: Adaptations do not imply endorsement by the original author.

## Adaptation Log

Use this section to record substantial notebook changes.

| Date | Notebook | Summary |
| --- | --- | --- |
| 2026-06-20 | `chap00.ipynb`, `jupyter_intro.ipynb` | Added local adaptation notices and standardized attribution footers. |
| 2026-06-20 | `chap01.ipynb` through `chap19.ipynb` | Standardized chapter footer attribution blocks and added placeholder adaptation notes for future chapter-specific updates. |
| 2026-06-26 | `chap01.ipynb` -> `chapter02/reading-02-programming-as-a-way-of-thinking.md` | Migrated Chapter 1 notebook content into the new chapter-folder markdown layout and renumbered it as Chapter 2 after adding the setup chapter. |
| 2026-06-26 | `chap02.ipynb` -> `chapter03/reading-03-variables-and-statements.md` | Migrated notebook content into chapter-folder markdown and added chapter-specific Copilot guidance at `.github/instructions/chapter03.instructions.md`. |
| 2026-06-26 | `chapter02/reading-02-programming-as-a-way-of-thinking.md`, `chapter02/chaos.py`, `.github/instructions/chapter02.instructions.md` | Expanded Chapter 2 with a conceptual intro, REPL transcript-style examples, integrated exercises, and a new `chaos.py` full-program exploration with aligned Copilot exercise guidance. |
| 2026-06-26 | `chapter03/reading-03-variables-and-statements.md`, `.github/instructions/chapter03.instructions.md`, `chapter03/print_test.py`, `chapter03/input_test.py` | Aligned Chapter 3 with lab-informed exercises, added runnable script-mode/input examples, and synchronized chapter-specific Copilot coaching flow with the visible exercise set. |
| 2026-08-03 | `chap04.ipynb` -> `chapter05/reading-05-functions-and-interfaces.md` | Migrated Chapter 4 notebook (Functions and Interfaces/jupyturtle) to chapter-folder markdown; converted jupyturtle to standard turtle module; replaced Jupyter diagram magics with static SVG; added `draw_square.py`, `draw_shapes.py`, `draw_snail.py`; created chapter05 Copilot exercise instructions. |
| 2026-07-10 | `chap05.ipynb` -> `chapter06/reading-06-conditionals-and-recursion.md` | Migrated Chapter 5 notebook (Conditionals and Recursion) to chapter-folder markdown; replaced `%%expect`, `%%expect_error`, and `%xmode` magics with transcript examples; replaced `thinkpython.diagram` stack diagrams with text-based diagrams; converted `jupyturtle` references to standard `turtle` module; added `countdown.py` and `draw_tree.py` supporting scripts. |
| 2026-07-10 | `chap06.ipynb` -> `chapter07/reading-07-return-values.md` | Migrated Chapter 6 notebook (Return Values) to chapter-folder markdown; replaced `%%expect` magics with transcript error examples; replaced `thinkpython.diagram` stack diagram with static SVG; removed `%xmode` magic and solution placeholder cells; added `test_return_values.py` supporting script; created chapter07 Copilot exercise instructions. |
| 2026-07-21 | `chap07.ipynb` -> `chapter08/reading-08-iteration-and-search.md` | Migrated Chapter 7 notebook (Iteration and Search) to chapter-folder markdown; removed `%%expect` and `%xmode` magics; replaced `thinkpython.diagram` state diagram with static SVG; removed solution placeholder cells; added `demo_iteration_search.py` with all exercise functions and doctests; created chapter08 Copilot exercise instructions. |
| 2026-07-23 | `chap08.ipynb` -> `chapter09/reading-09-strings-and-regular-expressions.md` | Migrated Chapter 8 notebook (Strings and Regular Expressions) to chapter-folder markdown; removed `%%expect`, `%%expect_error`, `%xmode` magics; replaced `thinkpython.diagram` slice diagram with static SVG; converted shell commands (`!head`, `!tail`) to terminal examples; removed solution placeholder cells; added `demo_strings_re.py` supporting script; created chapter09 Copilot exercise instructions. |
| 2026-07-24 | `chap09.ipynb` -> `chapter10/reading-10-lists.md` | Migrated Chapter 9 notebook (Lists) to chapter-folder markdown; removed `%%expect`, `%xmode` magics; replaced `thinkpython.diagram` state diagrams with static SVG; removed solution placeholder cells; added `demo_lists.py` with all exercise functions and doctests; created chapter10 Copilot exercise instructions. |
| 2026-07-27 | `chap10.ipynb` -> `chapter11/reading-11-dictionaries.md` | Migrated Chapter 10 notebook (Dictionaries) to chapter-folder markdown; removed `%%expect`, `%%expect_error`, `%xmode`, `%time` magics; replaced `thinkpython.diagram` state diagram and call graph with static SVGs; removed solution placeholder cells; added `demo_dictionaries.py` with all exercise functions and doctests; created chapter11 Copilot exercise instructions. |
| 2026-08-04 | `chap11.ipynb` -> `chapter12/reading-12-tuples.md` | Migrated Chapter 11 notebook (Tuples) to chapter-folder markdown; removed `%%expect`, `%xmode` magics; replaced `thinkpython.structshape` with inline description; removed solution placeholder cells; added `demo_tuples.py` with all exercise functions and doctests; created chapter12 Copilot exercise instructions. |
| 2026-06-27 | `chap12.ipynb` -> `chapter13/reading-13-text-analysis-and-generation.md` | Migrated Chapter 12 notebook (Text Analysis and Generation) to chapter-folder markdown; removed `%%expect` magics (SyntaxError for bad parameter order, KeyError for `random.choice` on dict) and `%xmode Verbose` magic; removed solution placeholder cells; added `demo_text_analysis.py` with all chapter functions and exercise solutions (trigram counting, bigram-keyed Markov, text generation); created chapter13 Copilot exercise instructions. |
| 2026-07-28 | `chap13.ipynb` -> `chapter14/reading-14-files-and-databases.md` | Migrated Chapter 13 notebook (Files and Databases) to chapter-folder markdown; removed `%%expect`, `%xmode` magics and Jupyter shell commands (`!unzip`, `!rm`); removed fake `os.getcwd` monkeypatch and `pip install` cell magic; removed solution placeholder cells; added `demo_files_and_databases.py` with all chapter functions and exercise solutions (replace_all, add_word, duplicate finder); created chapter14 Copilot exercise instructions. |
| 2026-07-28 | `chap14.ipynb` -> `chapter15/reading-15-classes-and-functions.md` | Migrated Chapter 14 notebook (Classes and Functions) to chapter-folder markdown; replaced `thinkpython.diagram` stack diagram and object diagram with static SVGs; removed `thinkpython.structshape` reference, `%xmode` magic, and solution placeholder cells; added `demo_classes_and_functions.py` with all chapter functions and exercise solutions (subtract_time, is_after, Date class); created chapter15 Copilot exercise instructions. |
| 2026-08-06 | `chap15.ipynb` -> `chapter16/reading-16-classes-and-methods.md` | Migrated Chapter 15 notebook (Classes and Methods) to chapter-folder markdown; removed `%%add_method_to` Jupyter magic (showing complete class definitions instead); removed `%%expect AssertionError` magic and `%xmode` magic; removed solution placeholder cells; added "Complete Time class" reference section; added `demo_classes_and_methods.py` with all methods and exercise solutions; created chapter16 Copilot exercise instructions. |
| 2026-08-09 | `chap16.ipynb` -> `chapter17/reading-17-classes-and-objects.md` | Migrated Chapter 16 notebook (Classes and Objects) to chapter-folder markdown; removed `%%add_method_to` Jupyter magic (showing complete class definitions instead); replaced `thinkpython.diagram` state/object diagrams with static SVGs; converted `jupyturtle` references to standard `turtle` module; removed `%xmode` magic and solution placeholder cells; added `demo_classes_and_objects.py` with all chapter classes and exercise solutions; created chapter17 Copilot exercise instructions. |
| 2026-07-26 | `chap17.ipynb` -> `chapter18/reading-18-inheritance.md` | Migrated Chapter 17 notebook (Inheritance) to chapter-folder markdown; removed `%%add_method_to` Jupyter magic (showing complete class/method definitions instead); removed `%%expect TypeError` magic (showing error as code + text output); removed `%xmode Verbose` magic and solution placeholder cells; replaced `thinkpython.diagram` diagram code with inline descriptions; added `demo_inheritance.py` with all chapter classes and exercise solutions (Card, Deck, Hand, BridgeHand, PokerHand, Trick, Kangaroo); created chapter18 Copilot exercise instructions. |
| 2026-07-27 | `chap18.ipynb` -> `chapter19/reading-19-python-extras.md` | Migrated Chapter 18 notebook (Python Extras) to chapter-folder markdown; removed `%%expect`, `%%expect_error`, `%%add_method_to`, and `%xmode` magics; converted to transcript-style error examples and complete class definitions; removed solution placeholder cells; added `demo_python_extras.py` with all chapter functions and exercise solutions (set-based uses_none, can_spell, defaultdict partition, fibonacci conditional, memoized binomial_coeff, Deck list comprehension __str__); created chapter19 Copilot exercise instructions. |
| 2026-08-11 | `chap19.ipynb` -> `chapter20/reading-20-final-thoughts.md` | Migrated Chapter 19 notebook (Final Thoughts) to chapter-folder markdown; converted book chapter cross-references to repo chapter numbers; removed Jupyter banner links. No code, exercises, or glossary in this wrap-up chapter. Created chapter20 Copilot instructions for reflective wrap-up. |

## Local Learning Workflow

This branch is configured for local use in VS Code (no website publishing workflow).

- Canonical notebooks live in the repository root (`chap00.ipynb` through `chap19.ipynb`, plus `jupyter_intro.ipynb`).
- Migrated chapter content lives in `chapterXX/` directories as markdown readings with supporting scripts.
- Helper modules are packaged in `thinkpython/`.
- Shared data files used by notebooks live in `data/`.
- AI agent development instructions are in [AGENTS.md](AGENTS.md).

If you are learning with an AI pair-programming assistant, use `chapterXX/reading-XX-*.md` for migrated chapters and `chapXX.ipynb` for chapters not yet migrated.

## Migration Progress

| Status | Repo Chapter | Book Chapter | Topic |
|---|---|---|---|
| ✅ Done | `chapter00` | Preface | Introduction |
| ✅ Done | `chapter01` | New | Setup |
| ✅ Done | `chapter02` | Ch. 1 | Programming as a Way of Thinking |
| ✅ Done | `chapter03` | Ch. 2 | Variables and Statements |
| ✅ Done | `chapter04` | Ch. 3 | Functions |
| ✅ Done | `chapter05` | Ch. 4 | Functions and Interfaces (turtle) |
| ✅ Done | `chapter06` | Ch. 5 | Conditionals and Recursion |
| ✅ Done | `chapter07` | Ch. 6 | Return Values |
| ✅ Done | `chapter08` | Ch. 7 | Iteration and Search |
| ✅ Done | `chapter09` | Ch. 8 | Strings and Regular Expressions |
| ✅ Done | `chapter10` | Ch. 9 | Lists |
| ✅ Done | `chapter11` | Ch. 10 | Dictionaries |
| ✅ Done | `chapter12` | Ch. 11 | Tuples |
| ✅ Done | `chapter13` | Ch. 12 | Text Analysis and Generation |
| ✅ Done | `chapter14` | Ch. 13 | Files and Databases |
| ✅ Done | `chapter15` | Ch. 14 | Classes and Functions |
| ✅ Done | `chapter16` | Ch. 15 | Classes and Methods |
| ✅ Done | `chapter17` | Ch. 16 | Classes and Objects |
| ✅ Done | `chapter18` | Ch. 17 | Inheritance |
| ✅ Done | `chapter19` | Ch. 18 | Python Extras |
| ✅ Done | `chapter20` | Ch. 19 | Final Thoughts |

## Common Commands

No packaging/build command is currently maintained in this local-learning branch.

You can order print and electronic versions of *Think Python 3e* from 
[Bookshop.org](https://bookshop.org/a/98697/9781098155438) and
[Amazon](https://www.amazon.com/_/dp/1098155432?smid=ATVPDKIKX0DER&_encoding=UTF8&tag=oreilly20-20&_encoding=UTF8&tag=greenteapre01-20&linkCode=ur2&linkId=e2a529f94920295d27ec8a06e757dc7c&camp=1789&creative=9325).

The home page for the book is at [Green Tea Press](http://thinkpython.com).

