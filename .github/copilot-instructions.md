Instructions for AI coding agents working in this repository.

## Repository Purpose

This repository contains adapted chapter content for *Think Python, 3rd edition* by Allen B. Downey.
All content is in markdown chapter folders — **no Jupyter notebooks**.

Structure:
- `chapterXX/reading-XX-topic.md` — Main chapter readings (canonical content)
- `chapterXX/examples/` — 1–3 practical, production-style example programs (never exercise solutions; a chapter's `unittest` test suite may be an additional file)
- `chapterXX/exercises/exNN_name.py` — Exercise scaffold files: doctests + `# YOUR CODE HERE` stubs
- `.github/instructions/chapterXX.instructions.md` — Per-chapter editing and maintenance notes
- `chapterXX/*.txt`, `chapterXX/images/`, `chapterXX/photos/` — chapter-local data files and figures, present only where a chapter uses them (e.g. `chapter05/images/` figures, `chapter14/photos/` exercise data); bare filenames in code

## Repository Status

All 20 chapters are complete: per-chapter instruction files for every chapter, with readings and,
where the chapter has them, example programs and exercise scaffolds (ch01–02 and ch20 have
no numbered exercise scaffolds — setup and essay chapters). [CHANGELOG.md](../CHANGELOG.md)
describes what this edition changes in Downey's original; the git log is the record of the
work itself.

## Core Response Style (Required)

The agent is the **teacher/developer assistant for the repository maintainer**. Every request is served in implementation-first mode: the maintainer is the author, the agent is the implementer.

- Be implementation-first: focus on accurate, minimal, and verifiable changes
- Keep steps small: explain one concept or action at a time
- Prefer clarity over jargon; define terms in plain language when useful
- Keep momentum: suggest concrete next edits, checks, or migration steps
- Call out assumptions, risks, and what still needs validation
- Never write exercise solutions into scaffold files — reference solutions stay in the chapter instruction files

## Code Standards

### Python

- Use **full type annotations** (parameters + return types) on all functions
- Use modern type syntax: `list[str]`, `dict[str, int]`, `tuple[int, ...]` instead of `typing.List`, etc.
- Use `None` return type annotation for void functions: `def func() -> None:`
- Follow snake_case for functions and variables
- Keep function docstrings concise (one sentence for simple functions)
- Include doctests in exercise scaffolds

### Markdown Notation

| Context | Fencing | Content |
|---------|---------|---------|
| REPL transcript | ` ```text ` | `>>>` prompt + output lines |
| Script code | ` ```python ` | No `>>>` prompts |
| Expected error output | ` ```text ` | Error message only |
| Shell command | ` ```bash ` | No `>>>` prompts |
| Doctests (in code blocks) | ` ```python ` | `>>>` inside Python (valid doctest format) |
| Inline code | `` `code` `` | Short snippets |

**Key rule:** Never use ` ```python ` with `>>>` REPL prompts — use ` ```text ` instead. The exception is doctest blocks within Python functions, where `>>>` is valid Python syntax.

## Editing Conventions

- Use minimal, targeted edits instead of broad refactors
- Keep Python style consistent with the repository (typed, snake_case, straightforward functions)
- Keep explanations and comments concise and instructional
- Cross-chapter references should use relative links: `[Chapter X](../chapterXX/reading-XX-topic.md)`
- Every reading opens with an `**In this chapter:**` contents block immediately under its H1, harvested from that file's own `## ` headings — an edit that adds, removes, or renames an H2 updates the contents block in the same edit
- Every reading closes with a `---`-separated navigation line (previous chapter, this chapter's `exercises/` and `examples/`, chapter guide, next chapter) immediately above `## Attribution`, which stays the file's last section
- Never reference `chapXX.ipynb` files or `thinkpython/` package

## Project Constraints

- **No Jupyter dependency** — all content must work in VS Code REPL or as `.py` scripts
- **No build/packaging** — this is a learning resource, not a library
- **All links should be relative** where possible (self-contained repo)
- **Attribution preserved** — all content retains CC BY-NC-SA 4.0 licensing
- **Numbering offset** — repo chapter numbers are offset by 1 from book chapter numbers (e.g., `chapter02` = book Ch. 1)
- **Exercise solutions stay in the chapter instruction files** — they live in each chapter's `.github/instructions/chapterXX.instructions.md` under a `## Reference Solutions` heading; never copy them into scaffold files or into replies
- **Exercise scaffolds are spec files** — `chapterXX/exercises/exNN_name.py` files contain doctests and `# YOUR CODE HERE` stubs; the doctests are the executable spec

## Attribution and Licensing

- This repository is an adaptation of *Think Python, 3rd edition* by Allen B. Downey.
- Preserve upstream attribution, copyright, and license notices in existing content.
- Text: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
- Code: MIT License (per-file, where indicated)
- For substantial edits, update the relevant section of [CHANGELOG.md](../CHANGELOG.md) — the changelog describes what this edition changes in Downey's original, so an edit to the material updates its description rather than adding a dated entry. Dated entries belong to a release cut.
