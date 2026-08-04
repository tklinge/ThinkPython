---
name: thinkpython-migration
description: Migrates Think Python Jupyter notebooks to markdown chapter folders with Copilot instructions. Use when migrating chapXX.ipynb notebooks to chapterNN/ markdown format for self-directed AI-assisted learning.
---

# Think Python Notebook-to-Chapter Migration

This skill guides the migration of Think Python Jupyter notebooks (`chapXX.ipynb`) to the chapter-folder markdown format (`chapterNN/`) used in this repository.

## Repository Context

- **Project:** Think Python 3rd Edition adaptation for Copilot-assisted learning
- **Author:** Titus Klinge (adapted from Allen B. Downey)
- **Main agent instructions:** [AGENTS.md](../../AGENTS.md)
- **Copilot global instructions:** [.github/copilot-instructions.md](../../.github/copilot-instructions.md)

## Chapter Numbering

**Important:** Repo chapter numbers are offset by 1 from book chapter numbers (due to added setup chapter as `chapter01`).

| Book Chapter | Repo Chapter | Naming |
|---|---|---|
| Preface | `chapter00` | `reading-00-*.md` |
| New: Setup | `chapter01` | `reading-01-*.md` |
| Book Ch. 1 | `chapter02` | `reading-02-*.md` |
| Book Ch. 2 | `chapter03` | `reading-03-*.md` |
| Book Ch. 3 | `chapter04` | `reading-04-*.md` |
| Book Ch. 4 | `chapter05` | `reading-05-*.md` |

**Formula:** `repo_chapter = book_chapter + 1`

## Migration Steps

### Step 1: Analyze the source notebook

```python
import json
with open('chapNN.ipynb') as f:
    nb = json.load(f)
# Count cells, identify key sections
for cell in nb['cells']:
    text = ''.join(cell['source'])
    # Identify: headings, code cells, magics, imports, image references
```

Key things to identify:
- Chapter title and sections (markdown cells starting with `#`)
- Code cells using Jupyter magics (`%%expect`, `%%expect_error`, `%xmode`)
- Imports from `jupyturtle`, `thinkpython.diagram`, `thinkpython.structshape`
- Image references (`![](data/...)` or `![](images/...)`)
- Exercise sections
- Glossary section
- Attribution footer

**Diagram extraction:** When `thinkpython.diagram` is used, parse the notebook code to extract:
- **Stack diagrams** (function calls): Each `Frame`'s `name`, its `make_binding` entries (variable → value), and its `value` (return value). Frame order from the `Stack` (first frame = top of stack / caller). Build SVG with `<rect>` + `<text>` blocks per frame, with call arrows between frames and dashed return arrows for return values.
- **State diagrams** (variable bindings): `Binding` objects map variable names to `Value` objects or list objects (via `make_list`). Build SVG with variable labels on the left, connecting lines, and list boxes showing indexed elements. See `chapter10/images/state-diagram-lists.svg` for the pattern.
- **Call graphs** (recursive call trees): Shows every function frame created during execution, with arrows from each caller to each callee. Build SVG with frames arranged in a tree layout (caller above callee), and arrows connecting each call. See `chapter11/images/call-graph-fibonacci.svg` for the pattern.

### Step 2: Create the chapter directory

```bash
mkdir -p chapterNN/images
```

### Step 3: Write the reading file

Create `chapterNN/reading-NN-TOPIC.md` with this structure:

```markdown
# Chapter NN: Chapter Title

[Opening paragraph matching the original notebook]

## Section Headings
[Content converted from notebook markdown cells]

## Glossary
[Preserved from original, formatted as bold terms with colon definitions]

## Exercises
[Adapted for Copilot-assisted practice]

---
[Attribution footer]
```

**Cell merging:** Notebooks often alternate short markdown/code cells (1–3 lines each). Merge these into coherent flows within each section rather than treating every cell as a standalone block. A code cell followed by its output should appear as a ` ```python ` block immediately followed by a ` ```text ` output block.

### Step 4: Apply content conversion rules

| Original (Notebook) | Converted (Markdown) | Notes |
|---|---|---|
| `from jupyturtle import ...` | `from turtle import ...` | Use standard turtle module |
| `jupyturtle.make_turtle()` | `turtle = Turtle()` | Create Turtle instance |
| `make_turtle(delay=0.02)` | `turtle = Turtle()` + `turtle.speed(N)` | Map speed: 0→fast, 1→slow |
| `%%expect TypeError` | Show code + expected error in text block | No magics |
| `%xmode Verbose` | Omit entirely | Not relevant outside Jupyter |
| `%%expect_error` | Omit, show error in text block | |
| `!command` (Jupyter shell) | Convert to ` ```bash ` block with VS Code terminal context | `!head`, `!tail`, `!ls` → show as terminal commands |
| `thinkpython.diagram` | Static SVG/PNG image | Create in `images/` |
| `thinkpython.structshape(...)` | Describe output as text | |
| `# Solution goes here` | Exercise description only | No placeholder cells |
| `![](data/jupyturtle_*.png)` | `![](images/jupyturtle_*.png)` | Copy to chapter images |
| `>>> ` REPL examples | Keep `>>>` in ` ```text ` blocks | Standard style |
| `<object at 0x...>` output | Show as `<type object at 0x...>` | Memory addresses vary at runtime; use `0x...` placeholder |
| `%time function()` | Omit or note timing in text | Jupyter-specific timing; keep qualitative comparisons |
| Book chapter references (e.g. "see Chapter 5") | Convert to repo chapter numbers | repo_chapter = book_chapter + 1; verify against AGENTS.md completed-chapters table |
| Notebook attribution footer | Standardized footer block | See template below |

### Step 5: Create supporting scripts

For turtle graphics chapters, create standalone `.py` scripts.

**Template for turtle scripts:**
```python
"""Description of what this script draws.

Run this script in VS Code to see the turtle draw [shape].
Close the turtle window when done.
"""
from turtle import forward, left, Turtle


def function_name(param):
    """Brief docstring."""
    # implementation


turtle = Turtle()
turtle.speed(1)  # Adjust speed: 0=fast, 1=normal, visible

# Drawing code
function_name(value)

# Keep window open
turtle.screen.exitonclick()
```

For non-turtle chapters, create a **demo script** that exercises the chapter's key functions:

**Template for demo scripts:**
```python
"""Demonstrate key concepts from Chapter NN: Topic.

Run this script in VS Code to see examples of [concepts].
"""
import math


def function_one(...):
    """Brief docstring."""
    # implementation


def function_two(...):
    """Brief docstring."""
    # implementation


if __name__ == '__main__':
    # Demonstrate each function with representative inputs
    print('=== Chapter NN Demo ===')
    # ... calls and output
```

Include all functions from the chapter that are non-trivial (more than one line). The script should run without errors and produce output that matches the reading file's examples.

**Carry-over utility functions:** If exercises depend on utility functions defined in the reading (e.g., `is_special_line`, `clean_file`, `uses_any`), include those in the demo script so exercises can be tested without copying code from the reading.

**Exercise solutions in demo scripts:** Include complete, working solutions for all exercises alongside their doctests. This gives learners a reference implementation to compare against. Ensure solutions use only concepts covered in the current or prior chapters — do not sneak in features from later chapters (e.g., list comprehensions before Chapter 18).

**Keep demo code clean:** Demo script implementations should be polished, not first drafts. If you generate a messy solution during writing, refactor it before committing. Run `python3 chapterNN/demo_*.py` and verify output matches the reading file.

**Doctest caveat:** Avoid doctests that depend on intermediate files created by running reading code (e.g., `pg345_cleaned.txt` doesn't exist until the reader runs the cleaning code). For such functions, use docstring usage examples (`Usage:`) instead of `>>>` doctests, and document the file prerequisite in the docstring.

### Step 6: Create the Copilot instruction file

Create `.github/instructions/chapterNN.instructions.md`:

```markdown
---
applyTo: "chapterNN/**"
---

Instructions for AI coding agents working in this chapter.

## Chapter Purpose

This is **Chapter NN: Topic**. The purpose is to:

1. [List 6-8 learning objectives]

## Core Response Style (Required)

[Standard response style block]

## Environment Defaults

Assume the learner is using **VS Code + Python REPL** (or turtle scripts), not Jupyter notebooks.

## Teaching Persona

Tone: patient, practical, and encouraging.

## Anti-Spoiler Policy for Exercises

- For exercises, prefer hints before full solutions.

## Chapter NN Exercise Handling

[List each exercise with prompt sequence]

### Exercise N: Name

Guide the learner to [goal].

Prompt sequence:
1. Ask: "[Socratic question]"
2. Guide them to [action]
3. Ask them to test with [example]
4. Ask: "[Follow-up]"

## Good Prompting Moves

[4-5 short prompt examples]

## Out-of-Scope Handling

[Standard out-of-scope guidance]
```

### Step 7: Copy or create images

- Copy exercise images from `data/` to `chapterNN/images/`
- **Prefer `.svg`** for diagrams the agent creates (scalable, inline-editable)
- **Use `.png`** only when copying images from `data/` that are already raster
- For simple diagrams, consider mermaid syntax in the markdown

**SVG frame template for stack diagrams:**
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}">
  <style>
    text { font-family: monospace; font-size: 14px; }
    .frame-label { font-weight: bold; }
  </style>
  <!-- Per frame: -->
  <rect x="{x}" y="{y}" width="130" height="{h}" rx="3"
        fill="#f0f0f0" stroke="#333" stroke-width="1.5"/>
  <text x="{x+5}" y="{y+20}" class="frame-label">{frame_name}</text>
  <text x="{x+15}" y="{y+40}">{var_name}: {value}</text>
</svg>
```

### Step 8: Write the attribution footer

```markdown
---

*Think Python*, 3rd edition (original work) by [Allen B. Downey](https://allendowney.com)

Original source: [Think Python: 3rd Edition](https://allendowney.github.io/ThinkPython/index.html)

Original copyright: Copyright 2024 [Allen B. Downey](https://allendowney.com)

Code license: [MIT License](https://mit-license.org/)

Text license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)

Adaptation copyright 2026 [Titus Klinge](https://titusklinge.com)
Adaptation notes: [specific changes for this chapter]
Adaptation license: [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
Updated: [date]
```

**Date rule:** Use today's date for the `Updated:` field. If multiple chapters are migrated in the same commit, use the same date across all of them.

### Step 9: Update README.md and AGENTS.md

**README.md** — add to adaptation log table:
```markdown
| YYYY-MM-DD | `chapNN.ipynb` -> `chapterXX/reading-XX-TOPIC.md` | [Summary of changes] |
```

Update migration progress table: change `⏳ Pending` → `✅ Done` and add `chapterXX` reference.

**AGENTS.md** — move the chapter from the "Remaining notebooks (pending migration)" table to the "Completed chapters" table. Add the reading file, Copilot instruction file, and supporting files to the completed chapters row.

### Step 10: Verify

- [ ] All code blocks use ` ```python ` (not ` ```text `) for runnable code
- [ ] REPL transcript examples use `>>>` in ` ```text ` blocks
- [ ] No Jupyter magics remain (`%%`, `%xmode`, `%load_ext`)
- [ ] No `jupyturtle` references (converted to `turtle`)
- [ ] No `thinkpython.diagram` or `thinkpython.structshape` calls
- [ ] All image references resolve to `images/` subdirectory
- [ ] Exercises reference Copilot coaching flow
- [ ] Attribution footer is present
- [ ] Copilot instruction file has `applyTo` frontmatter
- [ ] **Run the supporting script** (`chapterNN/demo_*.py`) in a clean REPL and verify it produces output matching the reading file
- [ ] **Run each "expected error" code snippet** and verify the error type matches what's shown in the reading
- [ ] **Verify exercise solution doctests** — run exercise solutions through the stated constraints manually before writing doctests. A word that seems valid (e.g., "BEACH") may fail a constraint you forgot (e.g., eliminated letter 'C').

## Common Pitfalls

1. **Numbering offset**: Always remember `repo_chapter = book_chapter + 1`. Check AGENTS.md for the current next-chapter mapping.

2. **Demo script doctests**: Doctests run automatically with `python3 -m doctest`. If a function depends on intermediate files (e.g., `pg345_cleaned.txt`), use `Usage:` examples in docstrings instead of `>>>` doctests — the file won't exist until the learner runs reading code first.

3. **Exercise solution correctness**: Before writing doctests for exercise solutions, verify the test inputs satisfy all stated constraints. A seemingly valid word may fail an eliminated-letter check, wrong-position check, etc.

4. **Jupyter shell commands**: Cells with `!head`, `!tail`, `!ls` etc. are Jupyter-specific shell magic. Convert to ` ```bash ` blocks and note they run in VS Code's integrated terminal.

5. **jupyturtle vs turtle**: `jupyturtle` renders inline in Jupyter. Standard `turtle` opens a window. Always convert to `turtle` and add `turtle.screen.exitonclick()` to scripts.

6. **Cell magic `%%expect`**: This is Jupyter-specific for showing expected errors. Convert to: show the code in a `python` block, then show the expected error in a `text` block with a comment.

7. **Diagram types**: `thinkpython.diagram` creates both stack diagrams (function call frames) and state diagrams (variable bindings). Each needs a different SVG layout. The skill's SVG template covers stack diagrams; state diagrams use variable labels with connecting lines to list/variable boxes.

8. **Exercise placeholder cells**: Notebook cells with `# Solution goes here` should be removed — exercises are described in markdown, not left as code placeholders.

9. **Glossary format**: Keep the `**term**:\ndefinition` format. Do not convert to lists or other formats.

10. **Memory addresses**: Notebook output like `<reversed object at 0x7f123abc>` uses runtime memory addresses. In the reading, show `<reversed object at 0x...>` to indicate the address varies.

11. **Verify outputs before writing**: Run code cells that produce collection outputs (lists of palindromes, word counts, etc.) in a Python REPL *before* writing the reading file. Notebook output may differ from standalone Python (different word list versions, dict iteration order, etc.). Hard-coded counts (e.g., palindrome count = 91) and example lists in the reading must match actual output from `data/words.txt`.

12. **Dict iteration order is non-deterministic**: When showing outputs from `for key in dict:` loops or `list(dict.keys())`, note that dictionary iteration order is insertion-based in Python 3.7+. The reading can show representative output, but doctests and scripts should not depend on specific ordering unless explicitly sorted.

13. **Test doctest examples before writing them**: Doctest examples must use inputs that actually produce the stated outputs. For functions involving string slicing (e.g., `word[0::2]`), verify the split values by hand or in a REPL before writing the doctest. A guessed example like `is_interlocking('hello', {'hel': 1})` may fail because `'hello'[0::2]` is `'hlo'`, not `'hel'`.

14. **Cross-chapter function reuse**: When a chapter references functions from earlier chapters (e.g., `reverse_word` from Chapter 9 used in Chapter 11), check the demo script of the earlier chapter for the canonical implementation before re-defining it.

## Deliverables Checklist

Each migration produces:
- [ ] `chapterNN/` directory
- [ ] `chapterNN/reading-NN-TOPIC.md` (main reading)
- [ ] `chapterNN/*.py` (supporting scripts, if applicable)
- [ ] `chapterNN/images/` (diagrams, exercise images)
- [ ] `.github/instructions/chapterNN.instructions.md` (Copilot coaching)
- [ ] README.md adaptation log entry
- [ ] README.md migration progress update
- [ ] AGENTS.md completed/pending tables updated
