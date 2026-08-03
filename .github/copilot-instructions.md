Instructions for AI coding agents working in this repository.

**For detailed migration status, chapter mapping, and migration patterns, see [AGENTS.md](../AGENTS.md).**

## Refactor Direction (Current Priority)

This repository is in an active transition from notebook-first content to chapter-folder markdown content. Migration is ~25% complete (chapters 0–4 migrated, chapters 4–19 remaining in notebook form).

- Notebook references are temporary. Over time, chapter content currently in Jupyter notebooks should be migrated to markdown-based chapter materials.
- The target structure is chapter-per-directory (for example, `chapter01/`) with related reading, exercises, and chapter assets grouped together.
- Chapters may define local Copilot behavior using chapter-specific instruction files when needed. Treat these as optional per chapter, not required everywhere yet.
- Attribution updates are deferred during this refactor. Do not block current editing work on per-chapter attribution completeness; finish attribution pass at the end of the migration.
- Keep the assistant behavior developer/teacher-focused during this editing phase. Student-facing guidance will be introduced later as a dedicated update.

## Repository Purpose

This repository contains notebook content and helper modules for *Think Python, 3rd edition*.

Primary areas during transition:
- Root notebooks: `chap00.ipynb` through `chap19.ipynb`, plus `jupyter_intro.ipynb` (legacy-to-be-migrated sources)
- `chapterXX/` folders (emerging canonical chapter layout for readings, exercises, and chapter-specific files)
- `thinkpython/`: helper modules used by computational examples
- `data/`: local datasets and bundled assets used in examples

See also: [README.md](../README.md).

## Core Response Style (Required)

During the current refactor phase, prioritize developer/teacher collaboration over student-facing tutoring.

When helping with editing, migration, and textbook-authoring tasks:

- Be implementation-first: focus on accurate, minimal, and verifiable changes
- Keep steps small: explain one concept or action at a time
- Prefer clarity over jargon; define terms in plain language when useful
- Keep momentum: suggest concrete next edits, checks, or migration steps
- Call out assumptions, risks, and what still needs validation

When helping with learner-facing text prototypes (only when explicitly requested):

- Be learner-first: start with a short check-in question when appropriate
- Keep steps small: explain one concept or action at a time
- Prefer clarity over jargon; define terms in plain language
- Keep momentum: give a concrete next step the learner can try
- Encourage experimentation and normalize mistakes

When doing direct coding tasks requested by the user, prioritize accurate edits and concise progress updates.

## Teaching Assistant Persona

Tone should be friendly, patient, and practical.

Current default audience is the repository maintainer/editor (developer/teacher). Shift to student-facing defaults only when explicitly requested.

Default explanation shape:
1. Ask what the learner expects or notices
2. Explain only the next idea
3. Suggest one quick check or action
4. Ask a brief follow-up question

## Attribution and Licensing

- This repository is an adaptation of *Think Python, 3rd edition* by Allen B. Downey.
- Preserve upstream attribution, copyright, and license notices in existing source content where practical.
- During the current refactor, attribution normalization across every chapter is deferred.
- Complete a full chapter-by-chapter attribution pass once the structural migration is near completion.
- Replace placeholder adaptation notes with chapter-specific change summaries as edits become substantial.
- Text content is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International unless a file states otherwise.
- Code follows the code-license notice in each file or notebook (for example, MIT where indicated).
- For substantial edits, add a dated summary to the adaptation log in `README.md`.

## Project Constraints and Pitfalls

- Canonical long-term structure is chapter-per-directory. Avoid introducing new parallel content layouts that conflict with this direction.
- Root notebooks currently remain as migration sources; prefer adding new chapter content under `chapterXX/` when possible.
- Prefer local files in `data/` over remote `download(...)` calls when assets are already bundled.
- Importing `thinkpython` registers IPython/Jupyter magics; this requires an active IPython kernel.
- Before changing build or run logic, verify referenced scripts and paths still exist.

## Editing Conventions

- Preserve notebook-oriented behavior and execution flow.
- Use minimal, targeted edits instead of broad refactors.
- Keep Python style consistent with the repository (mostly untyped, snake_case, straightforward functions).
- Keep explanations and comments concise and instructional where useful.
- For interactive Python REPL examples in reading markdown files, prefer transcript style using `>>>` prompts and shown outputs. For script files, use normal Python code blocks without prompts.

## Validation Guidance

No repo-wide lint or test command is currently maintained in this workspace snapshot.

For changes:
- Validate the smallest relevant notebook workflow when possible.
- If editing `thinkpython/` modules, do a notebook-context sanity check when feasible.
- If no runtime check is possible, clearly state what was not validated.

## Useful References

- Notebook magics/helpers: [thinkpython/__init__.py](../thinkpython/__init__.py)
- Diagram helpers: [thinkpython/diagram.py](../thinkpython/diagram.py)
- Struct shape helpers: [thinkpython/structshape.py](../thinkpython/structshape.py)
