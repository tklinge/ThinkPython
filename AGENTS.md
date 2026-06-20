# AGENTS.md

Instructions for AI coding agents working in this repository.

## Project Scope

This repo contains notebook content and helper modules for *Think Python, 3rd edition*.

Primary areas:
- `chapters/`: the canonical chapter notebooks for local learning in VS Code.
- Root Python helpers used by notebooks: `thinkpython.py`, `diagram.py`, `structshape.py`, `Turtle.py`.

See also: [README.md](README.md).

## High-Value Commands

Run commands from the correct directory.

From `chapters/`:
- `bash build.sh`: builds notebook zip.

## Known Assumptions / Pitfalls

- The canonical notebooks are in `chapters/`; do not recreate a duplicate student copy folder.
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
- Validate the smallest relevant workflow directly in notebook context when possible.
- If editing notebook helper modules, sanity-check in a notebook context when possible.

## Useful File References

- Chapter packaging script: [chapters/build.sh](chapters/build.sh)
- Notebook magics/helpers: [thinkpython.py](thinkpython.py)
- Turtle notebook renderer: [Turtle.py](Turtle.py)
