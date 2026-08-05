# AGENTS.md — Repository Instructions for AI Coding Agents

## Role and Context

You are assisting **Titus Klinge** in adapting *Think Python, 3rd Edition* (by Allen B. Downey) from Jupyter notebooks into a **self-directed learning methodology** designed for use with **GitHub Copilot** (and compatible AI coding assistants) in VS Code.

The learner works through markdown readings and exercises in VS Code, guided by Copilot's chat/agent features — **not** by running Jupyter notebooks.

## Current Migration Status

### Completed chapters (migrated to `chapterXX/` markdown)

| Repo chapter | Book chapter | Topic | Reading file | Copilot instructions | Supporting files |
|---|---|---|---|---|---|
| `chapter00` | Preface | Introduction | `reading-00-introduction.md` | None | None |
| `chapter01` | New (local) | Setup | `reading-01-setup.md` | `chapter01.instructions.md` | `test_setup.py` |
| `chapter02` | Book Ch. 1 | Programming as a Way of Thinking | `reading-02-programming-as-a-way-of-thinking.md` | `chapter02.instructions.md` | `chaos.py` |
| `chapter03` | Book Ch. 2 | Variables and Statements | `reading-03-variables-and-statements.md` | `chapter03.instructions.md` | `print_test.py`, `input_test.py` |
| `chapter04` | Book Ch. 3 | Functions | `reading-04-functions.md` | `chapter04.instructions.md` | `test_functions.py`, `images/stack-diagram.png` |
| `chapter05` | Book Ch. 4 | Functions and Interfaces (turtle) | `reading-05-functions-and-interfaces.md` | `chapter05.instructions.md` | `draw_square.py`, `draw_shapes.py`, `draw_snail.py` |
| `chapter06` | Book Ch. 5 | Conditionals and Recursion | `reading-06-conditionals-and-recursion.md` | `chapter06.instructions.md` | `countdown.py`, `draw_tree.py` |
| `chapter07` | Book Ch. 6 | Return Values | `reading-07-return-values.md` | `chapter07.instructions.md` | `test_return_values.py`, `images/stack-diagram.svg` |
| `chapter08` | Book Ch. 7 | Iteration and Search | `reading-08-iteration-and-search.md` | `chapter08.instructions.md` | `demo_iteration_search.py`, `images/state-diagram-update.svg` |
| `chapter09` | Book Ch. 8 | Strings and Regular Expressions | `reading-09-strings-and-regular-expressions.md` | `chapter09.instructions.md` | `demo_strings_re.py`, `images/string-slice-diagram.svg` |
| `chapter10` | Book Ch. 9 | Lists | `reading-10-lists.md` | `chapter10.instructions.md` | `demo_lists.py`, `images/state-diagram-lists.svg` |
| `chapter11` | Book Ch. 10 | Dictionaries | `reading-11-dictionaries.md` | `chapter11.instructions.md` | `demo_dictionaries.py`, `images/state-diagram-dict.svg`, `images/call-graph-fibonacci.svg` |
| `chapter12` | Book Ch. 11 | Tuples | `reading-12-tuples.md` | `chapter12.instructions.md` | `demo_tuples.py` |
| `chapter13` | Book Ch. 12 | Text Analysis and Generation | `reading-13-text-analysis-and-generation.md` | `chapter13.instructions.md` | `demo_text_analysis.py` |
| `chapter14` | Book Ch. 13 | Files and Databases | `reading-14-files-and-databases.md` | `chapter14.instructions.md` | `demo_files_and_databases.py` |
| `chapter15` | Book Ch. 14 | Classes and Functions | `reading-15-classes-and-functions.md` | `chapter15.instructions.md` | `demo_classes_and_functions.py`, `images/object-diagram.svg`, `images/stack-diagram-increment.svg` |
| `chapter16` | Book Ch. 15 | Classes and Methods | `reading-16-classes-and-methods.md` | `chapter16.instructions.md` | `demo_classes_and_methods.py` |
| `chapter17` | Book Ch. 16 | Classes and Objects | `reading-17-classes-and-objects.md` | `chapter17.instructions.md` | `demo_classes_and_objects.py`, `draw_shapes.py`, `images/state-diagram-point.svg`, `images/object-diagram-line.svg`, `images/object-diagram-rectangle.svg`, `images/shallow-copy-diagram.svg` |
| `chapter18` | Book Ch. 17 | Inheritance | `reading-18-inheritance.md` | `chapter18.instructions.md` | `demo_inheritance.py` |
| `chapter19` | Book Ch. 18 | Python Extras | `reading-19-python-extras.md` | `chapter19.instructions.md` | `demo_python_extras.py` |

### Remaining notebooks (pending migration)

| Notebook | Book chapter | Topic | Cells (code/markdown) | Notes |
|---|---|---|---|---|
| `chap19.ipynb` | Ch. 19 | Final Thoughts | 1/11 | Wrap-up, short chapter |

**Numbering note:** Repo `chapterXX` corresponds to book chapter `XX - 1` after the setup chapter (e.g., `chapter02` = book Ch. 1, `chapter09` = book Ch. 8, `chapter11` = book Ch. 10, `chapter13` = book Ch. 12). The **next** chapter to migrate is `chap19.ipynb` (book Ch. 19) → `chapter20/`.

## Migration Pattern (per chapter)

Each chapter migration produces:

1. **`chapterXX/reading-XX-TOPIC.md`** — The main reading, converted from notebook markdown cells into a coherent markdown document. REPL-style examples use `>>>` prompts. Code examples that are scripts use normal ` ```python ` blocks.

2. **`.github/instructions/chapterXX.instructions.md`** — Copilot agent instructions for that chapter: teaching persona, exercise flow, environment defaults (VS Code REPL, not Jupyter).

3. **Supporting files** — Any `.py` scripts, images, or data referenced by the reading. Placed in the chapter folder.

4. **README.md adaptation log entry** — A dated row summarizing the migration.

### Migration checklist (for each notebook → chapter)

- [ ] Create `chapterXX/` directory
- [ ] Extract and restructure notebook markdown into `reading-XX-TOPIC.md`
- [ ] Convert Jupyter-specific elements:
  - Replace `%%expect`, `%%expect_error`, `%xmode` magics with REPL transcript examples
  - Replace `jupyturtle` inline rendering with turtle script references (or adapt)
  - Replace `thinkpython.structshape` output with inline descriptions
  - Replace mermaid/diagram references with static images where needed
- [ ] Extract supporting code into standalone `.py` files in the chapter folder
- [ ] Extract diagrams/images into `chapterXX/images/`
- [ ] Create `.github/instructions/chapterXX.instructions.md` with exercise coaching flow
- [ ] Add attribution footer matching existing chapters
- [ ] Add entry to README.md adaptation log
- [ ] Verify all internal links resolve correctly

### Content conversion rules

- **REPL examples**: Use `>>>` transcript style with expected output shown on the next line, in ` ```text ` blocks.
- **Script code**: Use ` ```python ` blocks without `>>>` prompts.
- **Expected errors**: Show the code in ` ```python ` and the error output in ` ```text ` with a comment noting the error type.
- **State/stack diagrams**: Use mermaid for simple state diagrams. Use static PNG for complex diagrams (place in `images/`).
- **Jupyter magics**: Never include `%%expect`, `%%expect_error`, `%xmode` in migrated markdown. These require IPython kernel.
- **`jupyturtle`**: This is a Jupyter-specific turtle module. For migrated chapters, write turtle code as standalone scripts using `turtle` or note the jupyturtle dependency.
- **Glossaries and exercises**: Preserve from notebook. Exercises should be framed for self-directed Copilot-assisted practice.

## Repository Structure Conventions

```
ThinkPython/
├── AGENTS.md                          # This file
├── README.md                          # Public-facing readme with adaptation log
├── chap04.ipynb ... chap19.ipynb     # Source notebooks (migration sources)
├── chapter00/ ... chapter05/         # Migrated chapter folders
│   ├── reading-XX-TOPIC.md            # Main chapter reading
│   ├── *.py                          # Supporting scripts
│   └── images/                       # Chapter-specific images
├── .github/
│   ├── copilot-instructions.md        # Global Copilot agent instructions
│   ├── instructions/
│   │   ├── chapter01.instructions.md  # Per-chapter Copilot coaching flows
│   │   └── ...
│   └── agents/                       # (currently empty)
├── thinkpython/                       # Helper package (notebook magics, diagram tools)
│   ├── __init__.py
│   ├── diagram.py
│   └── structshape.py
└── data/                              # Shared data files
    ├── words.txt
    ├── pg43.txt, pg345.txt, pg1184.txt
    ├── photos.zip
    ├── jupyturtle_*.png
    └── ...
```

## Teaching Methodology

The target learning model is **self-directed with AI assistance**:

- **Learner reads** the markdown chapter in VS Code
- **Learner practices** in VS Code's Python REPL or by running `.py` scripts
- **Copilot coaches** through exercises using per-chapter instruction files
- **Socratic style**: prediction → experiment → observation → explanation
- **Anti-spoiler**: hints before solutions
- **One concept at a time**: avoid information overload

## Key Constraints

- **No Jupyter dependency** in migrated content. The learner should not need to run notebooks.
- **No build/packaging** — this is a learning resource, not a library.
- **`thinkpython/` requires IPython** — do not import it in standalone scripts. Only reference it when explaining notebook content.
- **Attribution preserved** — All content adapted from Allen B. Downey's work retains CC BY-NC-SA 4.0 licensing.
- **Numbering offset** — Remember that repo chapter numbers are offset by 2 from book chapter numbers.

## Current Priority

Migrate remaining notebooks (`chap05.ipynb` through `chap19.ipynb`) to the chapter-folder markdown format, following the established pattern. Each migration should produce a reading file, supporting scripts, and a Copilot instruction file. The **next** chapter to migrate is `chap18.ipynb` (book Ch. 18) → `chapter19/`.
