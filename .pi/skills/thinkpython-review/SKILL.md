---
name: thinkpython-review
description: Reviews migrated Think Python chapters for pedagogical quality, translation fidelity, Copilot instruction completeness, and cross-cutting consistency. Use after migrating a chapXX.ipynb notebook to chapterNN/ markdown format, or when auditing existing chapters.
---

# Think Python Chapter Review

This skill guides a thorough review of migrated Think Python chapters. It catches the same categories of issues every time: translation leaks, pedagogical gaps, instruction depth mismatches, and cross-cutting inconsistencies.

## Repository Context

- **Project:** Think Python 3rd Edition adaptation for Copilot-assisted learning
- **Author:** Titus Klinge (adapted from Allen B. Downey)
- **Migration skill:** [thinkpython-migration/SKILL.md](../thinkpython-migration/SKILL.md)
- **Main agent instructions:** [AGENTS.md](../../AGENTS.md)

## Review Method

For each chapter under review, follow these phases in order. Produce a prioritized issue list (High / Medium / Low) after completing all phases.

---

## Phase 1: Deliverables Completeness

Verify the chapter has all required artifacts.

- [ ] `chapterNN/` directory exists
- [ ] `chapterNN/reading-NN-TOPIC.md` exists and is complete (no truncated sentences)
- [ ] `.github/instructions/chapterNN.instructions.md` exists with `applyTo` frontmatter
- [ ] Supporting `.py` scripts referenced by the reading actually exist
- [ ] Images referenced by the reading actually exist and render
- [ ] README.md adaptation log has an entry for this chapter
- [ ] README.md migration progress table is up to date

**Red flags:**
- Missing Copilot instructions file (breaks the coaching model)
- Truncated sentences or cut-off sections (migration artifact)
- Dead links (broken `](filename)` references)

---

## Phase 2: Translation Fidelity

Check for Jupyter artifacts that survived the migration and for content lost in translation.

### Jupyter leak check

Run these commands to find leaked artifacts:

```bash
grep -n '%xmode\|%%expect\|%%expect_error\|%load_ext\|jupyturtle\|thinkpython\.diagram\|thinkpython\.structshape' chapterNN/reading-NN-*.md
```

Any hits **outside the attribution footer** are bugs — they reference Jupyter/IPython features unavailable in VS Code REPL. Hits in the adaptation notes footer are metadata (e.g. "converted `jupyturtle` references") and are expected.

### Content conversion rules

| Original (Notebook) | Must become | Notes |
|---|---|---|
| `%%expect TypeError` | Code block + expected error in `text` block | No magics |
| `%xmode Verbose` | Remove; show actual traceback output instead | Not relevant outside Jupyter |
| `jupyturtle` | Standard `turtle` module | Add `exitonclick()` |
| `thinkpython.diagram` | Static SVG/PNG or text diagram | No IPython dependency |
| `thinkpython.structshape(...)` | Inline text description | |
| `# Solution goes here` | Exercise description only | No code placeholders |

### LaTeX math note

LaTeX math (`$$...$$` and `$...$`) is preserved from the notebook when present. VS Code's markdown preview renders it, so it is acceptable in the reading. However, check **consistency across chapters** — if other migrated chapters use plain text/Unicode instead, flag the discrepancy (Medium) so the repo settles on one convention.

### Content loss check

- [ ] All exercises from the original notebook are present
- [ ] All glossary terms from the original notebook are present
- [ ] Key examples and code snippets are preserved (not just described)
- [ ] Attribution footer is present with specific adaptation notes (not "pending")
- [ ] Forward references to future chapters (e.g. "you'll learn `for` loops later") explicitly say the concept comes later, not that it exists in the current chapter

### Cross-chapter reference conversion (common migration leak)

Notebooks naturally use **book chapter numbers** ("In Chapter 3 we saw..."). Migrated readings **must use repo chapter numbers** (book Ch 3 = repo Ch 4). This is the most common numbering bug — always check.

Run this to find book-style chapter references, then verify each against the completed-chapters table in AGENTS.md:

```bash
grep -n 'In Chapter [0-9]\|Chapter [0-9]' chapterNN/reading-NN-*.md | grep -v 'Chapter NN\|Adaptation notes\|^# Chapter'
```

**Red flag:** Any "Chapter N" reference that doesn't match the repo chapter number for that concept.

---

## Phase 3: Pedagogical Quality

Assess the teaching flow, not just the content.

### Concept ordering

- [ ] Concepts are introduced before they're used in exercises
- [ ] If a concept is previewed early (e.g., `chaos.py` in chapter 02), the reading explicitly says "you'll learn this later" so learners don't feel lost
- [ ] Topics re-introduced from earlier chapters use "recall" framing instead of treating them as new

### Exercise design

- [ ] Exercises are achievable with the concepts taught in this and prior chapters
- [ ] Exercises progress from simple → complex
- [ ] Each exercise has a clear success criterion (the learner can tell when they're done)
- [ ] No exercise requires knowledge from future chapters
- [ ] **Exercise headings use consistent format** — all exercises use `### Exercise: <name>` (not bare headings like `### Ask a virtual assistant`); headings should match the corresponding Copilot instruction entry

### Clarity

- [ ] Code examples use ` ```python ` for runnable code, ` ```text ` for REPL transcripts
- [ ] All code fences are balanced (even number of ` ``` ` markers — verify with the command below)

```bash
count=$(grep -c '```' chapterNN/reading-NN-*.md); echo "Code fence markers: $count (should be even)"
```
- [ ] REPL transcripts show `>>>` prompts and expected output
- [ ] Error examples show the code that causes the error AND the error output
- [ ] Diagrams (mermaid, SVG, PNG) are referenced with alt text
- [ ] Vocabulary terms are defined when first introduced, then added to glossary

### Tone

- [ ] Writing is approachable for a complete beginner
- [ ] Mistakes are normalized ("this is a common pitfall")
- [ ] No condescension or assumption of prior knowledge

---

## Phase 4: Copilot Instruction Quality

The per-chapter instruction file is what makes this approach work. Review it carefully.

### Required sections (all must be present)

- [ ] `applyTo` frontmatter pointing to `chapterNN/**`
- [ ] Chapter Purpose (6-8 learning objectives)
- [ ] Core Response Style (required response rules)
- [ ] Environment Defaults (VS Code + REPL/turtle, not Jupyter)
- [ ] Teaching Persona
- [ ] Anti-Spoiler Policy
- [ ] Chapter NN Exercise Handling (detailed prompt sequences)
- [ ] Good Prompting Moves
- [ ] Out-of-Scope Handling

### Exercise coaching depth

Compare against chapters 02, 03, and 05 (which are well-developed benchmarks). Each exercise should have:

- [ ] A goal statement ("Guide the learner to write a `rectangle()` function")
- [ ] A prompt sequence (numbered steps: Ask → Guide → Test → Follow-up)
- [ ] Interaction requirements (how the agent should behave)
- [ ] **Accurate trace guidance** — step-by-step reasoning in prompt sequences must be factually correct (no self-correcting confusion like "...wait, that should work. Then... wait")

**Red flags:**
- "Do not provide solutions" with no coaching framework (useless)
- Generic instructions that could apply to any chapter
- Exercises in the reading that have no corresponding coaching entry
- Trace steps that contradict themselves or misidentify the bug

### Consistency with reading

- [ ] Exercises listed in instructions match exercises in the reading
- [ ] File paths in instructions match actual filenames
- [ ] No stale references to renamed or removed files

---

## Phase 5: Supporting Files

Review `.py` scripts and images.

### Script quality

- [ ] Scripts are runnable as-is (no missing imports, no syntax errors)
- [ ] Scripts have a docstring explaining what they do and how to run them
- [ ] Turtle scripts include `turtle.screen.exitonclick()` to keep the window open
- [ ] Scripts use consistent naming (`demo_*.py` for demonstrations, not `test_*.py` which implies pytest)
- [ ] Scripts are referenced from the reading file
- [ ] **Comments match the code** — inline comments that explain function logic (e.g. "E at index 2 from CLERK") are factually correct and match the actual code, not just plausible-sounding
- [ ] **No redundant dead code** — `return` statements after early-exit guards should be simple (`return True`/`return False`), not duplicated logic that repeats a check already made above (doctests pass on dead code, so this requires visual inspection)
- [ ] **No premature use of future features** — demo scripts should only use concepts taught up to the current chapter. List comprehensions (Ch. 18), generators, `set`, etc. in a Ch. 10 demo script will confuse learners. Flag any construct not covered in prior chapters.
- [ ] **No unused advanced syntax** — if the script uses `[x for x in y if z]` where a `for` loop + `append` works, prefer the loop to model what learners know

### Script-reading consistency

- [ ] Example calls in the reading (e.g. `countdown(3)`, `print_n_times('Spam', 4)`) match the calls in the supporting script
- [ ] String literals, numeric arguments, and function names are identical between reading transcripts and runnable scripts
- [ ] **Numeric output values** in the reading match what the code actually produces — **run every inline code block that produces numeric output against the current data files** (not just the demo script). Stale notebook output is the #1 migration artifact: word counts, string lengths, `len()` results, and even `sorted('letters')` output can drift as data files change. Copy-pasted notebook output is never trusted without verification.
- [ ] Imports in inline code blocks are used (no unused imports like importing `Turtle` but never calling it)

### Turtle script consistency

- [ ] All turtle scripts in the chapter use the same speed pattern
- [ ] All turtle scripts include `exitonclick()` or equivalent
- [ ] Code duplication across scripts is intentional (learning context) and noted

### Image quality

- [ ] Images referenced in reading exist at the path
- [ ] Images have reasonable filenames (no stale `jupyturtle_` prefix on converted assets)
- [ ] SVG diagrams are valid XML
- [ ] Complex diagrams are SVG/PNG, not mermaid (mermaid is for simple state diagrams only)
- [ ] **Diagram state matches reading position** — state diagrams show the state at the point they appear in the reading, not the final state from the notebook. A diagram shown before `numbers[1] = 17` must show `numbers = [42, 123]`, not `[42, 17]`. Verify by scanning the reading for mutation operations that come AFTER the diagram reference.

---

## Phase 6: Cross-Cutting Consistency

Check issues that span multiple chapters.

### Attribution

- [ ] Every chapter has an attribution footer
- [ ] Adaptation notes are specific (not "chapter-specific modifications pending")
- [ ] Dates in adaptation footers are plausible
- [ ] License references are consistent across chapters

### File naming conventions

- [ ] Demonstration scripts use `demo_*.py` (not `test_*.py` or `*_test.py`)
- [ ] Reading files use `reading-NN-TOPIC.md` format
- [ ] Instruction files use `chapterNN.instructions.md` format

### Reference integrity

Run this to find broken links:

```bash
# Find all local markdown links in the reading and instructions
grep -rn '\]\(' chapterNN/ .github/instructions/chapterNN.instructions.md --include="*.md" 2>/dev/null | grep -v 'http' | while IFS= read -r line; do
    file=$(echo "$line" | cut -d: -f1)
    link=$(echo "$line" | sed 's/.*](\([^)]*\)).*/\1/')
    dir=$(dirname "$file")
    if [ -n "$link" ] && [ ! -f "$dir/$link" ]; then
        echo "BROKEN: $link (from $file)"
    fi
done
```

**Note:** The `\]\(` pattern uses escaped brackets and parenthesis for POSIX `grep`. If your shell still errors on the parenthesis, wrap it in single quotes: `'\]\('`.

### Global config sync

- [ ] `.github/copilot-instructions.md` migration progress matches README.md
- [ ] AGENTS.md "Current Migration Status" table matches README.md
- [ ] `.vscode/extensions.json` lists required extensions
- [ ] `.gitignore` includes `__pycache__/`

### Cross-chapter references

**Convention:** Readings use **repo chapter numbers**, not book chapter numbers. The offset is +1 for the added setup chapter (e.g., book Chapter 3 = repo Chapter 4, book Chapter 5 = repo Chapter 6). Verify references against the completed-chapters table in AGENTS.md.

- [ ] References like "described in Chapter N" resolve to the correct migrated chapter using repo numbering
- [ ] "Recall" and "see Chapter N" references point to already-migrated chapters, not pending ones
- [ ] Section structure (glossary, exercises, code exploration) is consistent with prior chapters or differences are intentional

---

## Phase 7: Approach Viability (whole-repo assessment)

When reviewing multiple chapters, assess the overall learning model:

### Does the approach work?

- [ ] **REPL-first learning** — Can a learner follow examples in VS Code REPL without Jupyter?
- [ ] **Copilot coaching** — Do instruction files give the AI enough guidance to be useful?
- [ ] **Self-contained** — Can a learner complete a chapter without external resources?
- [ ] **Pacing** — Does each chapter introduce ~6-10 concepts (not 20, not 2)?
- [ ] **Scaffolding** — Do later chapters build on earlier ones without gaps?

### Risks to flag

- **Copilot dependency** — If the AI fails, does the learner have no fallback?
- **No automated validation** — Is there any way to verify answers besides asking Copilot?
- **Learner must initiate Copilot** — Will beginners actually open Chat, or just silently read?

---

## Output Format

After completing all phases, produce:

### Summary paragraph

One paragraph assessing whether the chapter(s) are ready for learners.

### Prioritized issue table

| Priority | Issue | Location | Fix |
|---|---|---|---|
| High/Medium/Low | Description | `file:line` or section | Concrete fix |

High = breaks the chapter (missing content, leaked magic, broken link)
Medium = degrades the experience (inconsistent naming, missing recall framing, shallow instructions)
Low = polish (filename cleanup, attribution pending, minor wording)

### Recommendation

One sentence on whether to merge, fix first, or reconsider the approach.
