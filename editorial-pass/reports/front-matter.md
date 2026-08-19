# Front Matter (report-only)

**Scope (tracker item 21):** `README.md`, `CHANGELOG.md`, `AGENTS.md`,
`.github/copilot-instructions.md`, `.gitignore`, `.vscode/` — plus the
final-publish hygiene sweep across the whole repo (this is the last gate,
so cross-cutting findings land here).

**Verified against:** Python 3.14.4. All relative links in the five front
matter files resolve (the two `../chapterXX/reading-XX-topic.md` "hits" are
illustrative patterns inside backticks, not real links). No references to
`data/`, `*.ipynb`, or the `thinkpython/` package remain in any content
file. All 19 book-derived attribution footers are current (ch20 was the
last).

## Summary

The front matter is in good shape and the repo is close to publish-ready.
One **genuine 🔴 slipped past the ch14 pass**: the shelve transcript still
uses the Jupyter `config['data_dir']` idiom (`'photo_info'`) — undefined in
a bare REPL, and at odds with the chapter-local bare-filename convention.
Around it: the **stale "offset by 2"** numbering claim (×3 files — the
actual offset is repo ch − 1; AGENTS.md even contradicts itself, formula
N−2 vs. example ch02 = book Ch. 1), **stale README exercise counts** for
ch15/ch16 (the editorial pass added one exercise to each), a **stale
CHANGELOG "Graphics" line** (diagrams are now mostly Mermaid, not static
SVGs), a **malformed date** ("2026-06–08"), two **untracked
`dr_jekyll.txt` artifacts** (root *and* chapter13), **.gitignore gaps** for
the shelve files readers will create (`captions`, `anagram_map`), and a
global-instructions wording nudge per Decision 11. Plus open questions: the
last non-Mermaid stack diagram (ch04 PNG), the last remaining SVG (ch09
slice diagram), and the untracked `.code-workspace` file. Effort: **low** —
~12 small edits, 2 file deletions, one new CHANGELOG entry.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🔴 | `chapter14/reading-14-files-and-databases.md`, "Shelve" (lines ~286–302, 377–380) | Jupyter leftover missed by the ch14 pass: `>>> config['data_dir']` → `'photo_info'`, `os.makedirs(config['data_dir'], exist_ok=True)`, `db_file = os.path.join(config['data_dir'], 'captions')`, and `os.listdir(config['data_dir'])`. `config` is **undefined** in the bare-REPL context this edition targets (NameError on the first line), and `photo_info/` doesn't exist — the chapter's data lives in `photos/`, and AGENTS.md mandates bare filenames. The ch14 pass fixed the surrounding `.dat`/`.dir` layout (OQ2) but re-ran with a stand-in `config`, so this never surfaced. It's the only `config[` occurrence in the whole repo. | Rebase the transcript on a bare filename: drop the "`config` dictionary" sentence and the `config['data_dir']` block; keep the `os.makedirs` teaching if it earns its place, otherwise fold it into one sentence; `db_file = 'captions'` (created in the chapter dir, matching the rest of the chapter); final check becomes `os.path.exists('captions')` → `True` (or keep an `os.listdir` on `'.'` only if it still reads well). Add `captions` and `anagram_map` to `.gitignore` (B.2). Re-run the whole section in a bare 3.14 REPL to verify. |
| A.2 | 🟡 | `AGENTS.md` line 20; `.github/copilot-instructions.md` line 93; `CHANGELOG.md` line 25 | **Stale offset** (flagged in the tracker + checkpoint note): all three say the repo chapters are "offset by **2**" from the book. Actual offset is **repo ch − 1** (ch02 = book Ch. 1 … ch20 = book Ch. 19 — as the footers, README "Book" column, and instructions files all say). AGENTS.md is self-contradictory: "N = N−2 (e.g., `chapter02` = book Ch. 1)" — the example is N−1. | Change all three to "offset by 1" (AGENTS: "repo chapter N = book chapter N−1"). |
| A.3 | 🟡 | `README.md`, Chapter Guide table | Exercise counts stale after the editorial pass: ch15 says **(3)** but the folder has **4** (Exercise 4 added, Decisions Log 14); ch16 says **(1)** but has **2** (Exercise 2 added, Decisions Log 15). All 15 other counts verified correct against the filesystem (total 75 scaffolds). | Update the two counts to (4) and (2). |
| A.4 | 🟡 | `CHANGELOG.md`, "What This Adaptation Changes", Graphics line | "…replaced dynamic `thinkpython.diagram` diagrams with static SVGs" — since the editorial pass (Decision 6) the state/object/stack/call diagrams are **Mermaid** in 8 readings; the only images left are 3 PNGs (ch04 stack, ch05 turtle screenshots ×2) and 1 SVG (ch09 slice diagram). | "…replaced dynamic `thinkpython.diagram` diagrams with Mermaid flowcharts (plus a few PNGs for program output and figures Mermaid can't represent)." |
| A.5 | 🔵 | `CHANGELOG.md`, release-history header | "**2026-06–08** — Chapter Migration (Incremental)" is malformed (looks like a botched "June–August" range). The 2026-08-13 entry claims the placeholder date was fixed, but this one remains. | "2026-06–2026-08". |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Repo root + `chapter13/` | Two **untracked** `dr_jekyll.txt` files (demo output; both already gitignored, so invisible to `git status`). Decision 13 OQ5 ruled: delete the root copy — the chapter13 copy is the same artifact class. | Delete both; they regenerate on demo run. |
| B.2 | 🟡 | `.gitignore` | The shelve section (post-A.1 fix) and the anagram section make readers create **`captions`** and **`anagram_map`** in the chapter dir — neither is covered (only `*.db*` patterns exist; 3.14's sqlite3 backend creates a single extensionless file, per the ch14 reading's own note). A learner who follows the transcripts gets untracked-file surprise. | Add `captions` and `anagram_map` under the shelve comment (keep the existing `*.db*` lines for legacy backends). |
| B.3 | 🔵 | `.github/copilot-instructions.md`, Project Constraints | "**Demo scripts contain solutions** — never leak solutions…" — stronger than reality (several demos contain none) and missing the marker convention. Decision 11: demos *may* contain complete solutions, marked `# NOTE`. | "**Demo scripts may contain complete exercise solutions** (marked with `# NOTE`) — never leak solutions to learners; coach with hints and use demos for verification." |
| B.4 | 🔵 | `README.md`, Tip box | "scaffold files with doctests you can run to check your work" — 11 of the 75 scaffolds are intentionally *not* doctested (ch05's 5 turtle exercises, ch06 ex05/06, ch13 ex03, ch14 ex01/02, ch17 ex05, ch18 ex07 — runnable/visual by design). | "…as scaffold files you can run to check your work (most include doctests; a few are visual turtle programs)." |
| B.5 | 💡 | `AGENTS.md`, Structure / Key Conventions | AGENTS.md's demo line ("some contain exercise solutions") is already Decision-11-compliant — the tracker's "fix the wording" note is satisfied. But the **`# NOTE` marker convention** itself (Decision 11, now used in ch09–19 demos) is documented nowhere a future editor would find it. | One bullet under Key Conventions: "Demos that contain exercise solutions mark them with a `# NOTE: …` comment (coach with hints, don't paste)." |

## C. Pedagogical quality & improvements (publish-readiness)

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 💡 | `chapter04/images/stack-diagram.png` | The **last non-Mermaid stack diagram**: 8 readings (ch03, 05, 07, 08, 10, 11, 15, 17) now use Mermaid `flowchart TB` frame stacks, ch04 alone keeps a PNG (it wasn't in Decision 6's batch; the ch17 handoff's "repo is SVG-free" claim is technically true — it's a PNG). The ch07 Mermaid style (frame = node, call edges top-down) transfers directly to ch04's `__main__ → cat_twice → print_twice → print` example. | See Open question 1. |
| C.2 | 💡 | `chapter09/images/string-slice-diagram.svg` | The **only remaining SVG** in the repo (survived the ch09 pass — its report accepted it). Its payload is indices pointing *between* characters of `banana`, with a `[3:6]` bracket underneath — geometry Mermaid flowcharts represent awkwardly. Fits Decision 6's "keep an SVG only if Mermaid cannot represent it well" exception. | See Open question 2. |
| C.3 | — | Author's open design questions (1 & 2) | **Overall verdicts** for the record: **Q1 (next-chapter nav links):** ruled SKIPPED (Decision 5) — confirmed as the right call: with 20 short chapters, the README Chapter Guide table serves as the map, and in-reading links already point *back* to referenced material; adding forward links now would touch all 19 readings for marginal benefit. **Q2 (`demo_*.py` → `examples/` dirs):** ruled NO (Decision 9) — confirmed: the demos are small, the flat naming is referenced by name in readings/instructions/CHANGELOG everywhere, and the one real gap (demos undiscoverable from readings) was fixed per-chapter by adding links + Code Exploration sections. | Record verdicts in Decisions Log; no changes. |
| C.4 | 💡 | `.vscode/ThinkPython.code-workspace` | Untracked (`.vscode/` is gitignored; only `extensions.json` is force-tracked). It just opens the parent folder and hides `__pycache__` — opening the repo folder directly already works, and `extensions.json` (Python + Pylance recommendations) applies either way. | See Open question 3. |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🟡 | `CHANGELOG.md`, Release History | No entry for the **expert editorial pass** (20 chapters reported + fixed: transcript corrections, Mermaid conversions, fence normalization, new exercises, footer standardization, VA subsections, Code Exploration sections). The 2026-08-17 entry's "73 scaffold files" and "32 numbered headings" are accurate *for that date* (pre-pass additions brought the counts to 75 and 34) — leave them, but the pass itself needs its dated entry. | New top entry when applying fixes: "2026-08-18 — Expert Editorial Pass" summarizing: per-chapter technical fixes (incl. ch14 shelve rebase), G1 fence normalization, G2 SVG→Mermaid conversions, Decision-1 footers (ch02–20), new exercises (ch15 ex04, ch16 ex02), VA subsections + Code Exploration sections, README count updates, numbering-offset correction. |
| D.2 | 🔵 | `.github/copilot-instructions.md`, Repository Status | "…passed a post-migration editorial quality pass" — true but undersells the now-completed expert pass. | Optional: "…passed a post-migration editorial pass and a full expert editorial review (Aug 2026)." |

## Verified clean

- **Links:** all relative links in README/CHANGELOG/AGENTS/global
  instructions resolve (two pattern-in-backticks "hits" excluded).
- **No forbidden references:** `data/`, `*.ipynb`, `thinkpython.` appear
  only in meta contexts (AGENTS verification checklist, CHANGELOG
  describing the migration — both correct).
- **Footers:** all 19 book-derived chapters carry the approved
  "Adapted from Chapter N−1…" first line; ch01 carries adaptation-only
  attribution. ch20 (book Ch. 19) was the last converted.
- **Images:** all referenced images exist (ch04 `stack-diagram.png`, ch05
  `pie-chart.png`/`flower.png`, ch09 `string-slice-diagram.svg`); no
  orphans; no other SVGs in the repo.
- **Untracked files:** only the two `dr_jekyll.txt` artifacts and
  `.vscode/ThinkPython.code-workspace` — everything else clean.
- **`.gitignore`:** covers `__pycache__`, `*.ipynb`, `dr_jekyll.txt`,
  shelve `*.db*` variants, the three `*_cleaned*.txt` outputs, OS files;
  `extensions.json` correctly force-tracked despite the `.vscode/` ignore.
- **`.vscode/extensions.json`:** valid JSON, recommends
  `ms-python.python` + `ms-python.vscode-pylance` (Copilot deliberately
  absent — bundled in current VS Code per ch01).
- **README chapter table:** all 20 reading links, 18 demo links, and 15
  exercise-folder links resolve; "Book" column correct throughout (1–19);
  difficulty labels match the instructions files.
- **AGENTS.md:** scaffold-shape, doctest-state-reset, fence, annotation,
  and attribution conventions all match repo reality after the pass;
  demo-solutions wording already Decision-11-compliant (B.5 is additive).
- **Global instructions:** fence table, anti-spoiler policy, modes, and
  structure list all consistent with current repo state; `File:` refs in
  all 20 per-chapter instruction files resolve (verified in their passes).

## Open questions

1. **ch04 stack diagram (C.1):** convert the last stack-diagram PNG to
   Mermaid for consistency with the other 8 readings' stacks (ch07's style
   transfers directly)? Editor leans **yes** — one block, one image
   deletion, and "Mermaid for structure diagrams" becomes a blanket rule.
2. **ch09 slice diagram SVG (C.2):** keep as the repo's single SVG under
   Decision 6's "Mermaid can't represent it well" exception, or attempt a
   Mermaid rendering (indices-between-characters geometry)? Editor leans
   **keep** — the SVG is clean, purpose-built, and the exact point of the
   figure (indices point *between* letters) is what Mermaid handles worst.
3. **`.vscode/ThinkPython.code-workspace` (C.4):** force-track it (plus a
   `.gitignore` exception) so fresh clones get the `__pycache__` hide, or
   leave it as a local convenience? Editor leans **leave local** — the
   repo opens fine as a folder and the file changes nothing learner-facing.
