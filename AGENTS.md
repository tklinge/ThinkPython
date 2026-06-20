# AGENTS.md

Instructions for AI coding agents working in this repository.

## Project Scope

This repo contains notebook content and helper modules for *Think Python, 3rd edition*.

Primary areas:
- `chapters/`: chapter notebooks and packaging workflow.
- `blank/`: blank/student notebook versions.
- `jb/`: Jupyter Book build/publish workflow.
- Root Python helpers used by notebooks: `thinkpython.py`, `diagram.py`, `structshape.py`, `Turtle.py`.

See also: [README.md](README.md).

## High-Value Commands

Run commands from the correct directory.

From `jb/`:
- `python prep_notebooks.py`: strips solutions / adjusts notebook cells.
- `jb build .`: builds the Jupyter Book HTML.
- `ghp-import -n -p -f _build/html`: publishes built HTML.

From `chapters/`:
- `bash build.sh`: copies notebooks, strips solutions, and builds notebook zip.

## Known Assumptions / Pitfalls

- Build scripts assume a sibling repo path exists: `../ThinkPythonSolutions/soln/`.
- `chapters/build.sh` calls `python prep_notebooks.py`, but `prep_notebooks.py` is currently present under `jb/`.
- `Turtle.py` requires an IPython/Jupyter display context and `make_turtle()` before movement calls.
- `thinkpython.py` cell magics are only active in IPython/Jupyter.

Before changing build logic, verify referenced paths/scripts still exist.

## Editing Conventions

- Preserve notebook-oriented behavior; avoid changes that break Jupyter execution.
- Keep Python style consistent with existing code (mostly untyped, snake_case, straightforward functions).
- Prefer minimal targeted edits over broad refactors.

## Validation Guidance

No repo-wide lint/test command is defined in this workspace snapshot.

For changes:
- Validate the smallest relevant workflow directly (for example, run `python prep_notebooks.py` in `jb/` when changing notebook prep behavior).
- If editing notebook helper modules, sanity-check in a notebook context when possible.

## Useful File References

- Notebook prep logic: [jb/prep_notebooks.py](jb/prep_notebooks.py)
- Chapter packaging script: [chapters/build.sh](chapters/build.sh)
- Jupyter Book script: [jb/build.sh](jb/build.sh)
- Notebook magics/helpers: [thinkpython.py](thinkpython.py)
- Turtle notebook renderer: [Turtle.py](Turtle.py)
