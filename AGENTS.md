# AGENTS.md

Instructions for AI coding agents working in this repository.

## Project Scope

This repo contains notebook content and helper modules for *Think Python, 3rd edition*.

## Attribution and Licensing

- This repository is an adaptation of *Think Python, 3rd edition* by Allen B. Downey.
- Preserve upstream attribution, copyright, and license notices in notebooks and docs.
- For chapter notebooks, keep original footer notices and append local adaptation notices.
- Current chapter footer adaptation notes may be placeholders; replace them with chapter-specific change summaries as substantial edits are made.
- Text content is licensed under Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International unless a file states otherwise.
- Code in this repository follows the code-license notice in each file or notebook (for example, MIT where indicated).
- For substantial edits, add a dated summary to the adaptation log in `README.md`.

Primary areas:
- Root notebooks: `chap00.ipynb` through `chap19.ipynb`, plus `jupyter_intro.ipynb`.
- `thinkpython/`: packaged helper modules used by notebooks.
- `data/`: local data assets used by notebooks (for example `words.txt`, `photos.zip`, and bundled image/text resources).

See also: [README.md](README.md).

## High-Value Commands

No packaging/build command is currently maintained in this local-learning branch.

## Known Assumptions / Pitfalls

- The canonical notebooks are in the repository root; do not recreate duplicate notebook folders.
- Prefer local files in `data/` over remote `download(...)` calls when notebook assets are already bundled.
- Importing `thinkpython` registers IPython/Jupyter cell magics; this behavior depends on an active IPython kernel.

Before changing build logic, verify referenced paths/scripts still exist.

## Editing Conventions

- Preserve notebook-oriented behavior; avoid changes that break Jupyter execution.
- Keep Python style consistent with existing code (mostly untyped, snake_case, straightforward functions).
- Prefer minimal targeted edits over broad refactors.

## Validation Guidance

No repo-wide lint/test command is defined in this workspace snapshot.

For changes:
- Validate the smallest relevant workflow directly in notebook context when possible.
- If editing notebook helper modules, sanity-check in a notebook context when possible.

## Useful File References

- Notebook magics/helpers: [thinkpython/__init__.py](thinkpython/__init__.py)
- Diagram helpers: [thinkpython/diagram.py](thinkpython/diagram.py)
- Struct shape helpers: [thinkpython/structshape.py](thinkpython/structshape.py)
