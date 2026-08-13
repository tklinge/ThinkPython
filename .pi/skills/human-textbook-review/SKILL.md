---
name: human-textbook-review
description: Guide for human review of the ThinkPython textbook project. Use when a human is doing a read-through of chapters, exercises, and demo scripts to catch clarity issues, flow problems, and first-time-learner friction that automated checks miss.
---

# Human Textbook Review

## Overview

This skill guides a human reviewer through two passes of the ThinkPython textbook (20 reading chapters, ~24 demo scripts, 20 Copilot instruction files). Automated checks (links, doctests, headings, type annotations, footers) are already handled — you're looking for what machines can't.

## Project Inventory

| Category | Count | Location |
|----------|-------|----------|
| Reading files | 20 | `chapter01/` – `chapter20/`, named `reading-XX-topic.md` |
| Demo scripts | ~24 | `.py` files in chapter directories |
| Copilot instructions | 20 | `.github/instructions/chapterXX.instructions.md` |
| Images | 20 | SVGs in chapter `images/` dirs, 4 PNGs |
| Data files | 5 | `data/words.txt`, `pg345.txt`, `pg1184.txt`, `pg43.txt`, `photos.zip` |

## Pass 1 — Sequential Flow

Read chapters **in order** (01 → 20). For each chapter:

1. Read the full `reading-XX-topic.md` start to finish
2. Check that the opening paragraph hooks the reader and connects to the previous chapter
3. Verify concepts build naturally — no sudden jumps in difficulty or unexplained assumptions
4. Confirm the closing paragraph sets up the next chapter
5. Scan exercises: difficulty should escalate within the chapter
6. Note the transition quality between this chapter and the next

### Red Flags

- **Jargon without explanation** — terms used before being defined
- **Missing bridge** — a concept appears that was never introduced
- **Orphaned exercise** — an exercise uses a technique from a future chapter
- **Abrupt ending** — chapter drops off without wrapping up or previewing what's next
- **Cognitive overload** — too many new concepts crammed into one section

## Pass 2 — First-Time Learner Simulation

After completing all 20 chapters, pick **at least 4 exercises** spread across difficulty levels and **solve them from scratch**.

### Suggested Exercises

| Chapter | Focus | Why |
|---------|-------|-----|
| Ch 04 | Functions | Early procedural thinking |
| Ch 06 | Conditionals & recursion | First recursive exercises |
| Ch 10 | Lists | Data structures introduction |
| Ch 15 | Classes & functions | OOP transition point |

### What to Check

- Can you start working immediately, or do the instructions leave you stuck?
- Can you verify your answer (output shown in reading or instructions)?
- Do the Copilot instructions (`chapterXX.instructions.md`) give helpful hints without spoiling?
- Where did you feel an "aha" moment? Where did you feel "ugh"?

### Code Verification

For each chapter, **copy-paste at least one code example into a terminal and run it**. Even if doctests pass, real execution surfaces:
- Environment-specific issues
- Output that doesn't match described output
- Import paths that don't resolve from the chapter directory

## What to Skip (Already Automated)

These were handled in the automated editing pass — **don't re-check**:

- Internal link resolution (all verified)
- Heading hierarchy (h1 → h2 → h3 pattern confirmed)
- Code block language tags (`python`, `text`, `bash` conventions)
- Doctest compilation (23/23 files pass)
- Type annotation completeness
- Attribution footer formatting
- Cross-chapter reference alignment
- CHANGELOG entries

## Severity Guide

When logging issues, classify them:

| Severity | Meaning | Examples |
|----------|---------|----------|
| **High** | Blocks understanding — a beginner would get stuck | Missing prerequisite explanation, exercise impossible with introduced tools |
| **Medium** | Awkward phrasing, minor gap, needed hint | Unclear variable name, confusing paragraph transition |
| **Low** | Style preference, minor typo, nice-to-have | Inconsistent adjective, "nice to have" code comment |

## Tips

1. **Read at least one chapter aloud** — catches awkward phrasing silently missed on screen
2. **Log issues immediately** — don't hold them in your head
3. **Note the "aha" and "ugh" moments** — those are the most valuable data points for improving flow
4. **Check image rendering** — SVGs look different in GitHub vs VS Code vs a browser

## Progress Tracking

Maintain a log as you review. Use this format:

### Per-Chapter Checklist

```
| Chapter | Read | Flow OK | Issues | Notes |
|---------|------|---------|--------|-------|
| Ch 01 — Setup | ☐ | ☐ | | |
| Ch 02 — Programming as Thinking | ☐ | ☐ | | |
| Ch 03 — Variables & Statements | ☐ | ☐ | | |
| Ch 04 — Functions | ☐ | ☐ | | |
| Ch 05 — Functions & Interfaces | ☐ | ☐ | | |
| Ch 06 — Conditionals & Recursion | ☐ | ☐ | | |
| Ch 07 — Return Values | ☐ | ☐ | | |
| Ch 08 — Iteration & Search | ☐ | ☐ | | |
| Ch 09 — Strings & Regex | ☐ | ☐ | | |
| Ch 10 — Lists | ☐ | ☐ | | |
| Ch 11 — Dictionaries | ☐ | ☐ | | |
| Ch 12 — Tuples | ☐ | ☐ | | |
| Ch 13 — Text Analysis | ☐ | ☐ | | |
| Ch 14 — Files & Databases | ☐ | ☐ | | |
| Ch 15 — Classes & Functions | ☐ | ☐ | | |
| Ch 16 — Classes & Methods | ☐ | ☐ | | |
| Ch 17 — Classes & Objects | ☐ | ☐ | | |
| Ch 18 — Inheritance | ☐ | ☐ | | |
| Ch 19 — Python Extras | ☐ | ☐ | | |
| Ch 20 — Final Thoughts | ☐ | ☐ | | |
```

### Issues Log

Number each issue for easy reference when filing PRs:

```
| # | Chapter | Type | Severity | Description |
|---|---------|------|----------|-------------|
| 1 | Ch XX | clarity | high | ... |
```

Issue types: `clarity`, `flow`, `code`, `image`, `exercise`, `consistency`

### Simulation Log

```
| Chapter | Exercise | Solvable? | Frustrated? | Notes |
|---------|----------|-----------|-------------|-------|
| Ch 04 | Ex 2 | ☐ | ☐ | |
| Ch 06 | Ex 3 | ☐ | ☐ | |
| Ch 10 | Ex 2 | ☐ | ☐ | |
| Ch 15 | Ex 1 | ☐ | ☐ | |
```

## Reporting

When the review is complete, append findings to `AGENTS.md` under a new "## Human Review Results" section, or file individual issues/PRs referencing the issue numbers from the log.
