# Chapter 14 — Files and Databases (report-only)

**Scope:** `reading-14-files-and-databases.md`, `demo_files_and_databases.py`,
`exercises/ex01_replace_all.py`, `exercises/ex02_add_word.py`,
`exercises/ex03_duplicate_files.py`, `words.txt`, `photos/`,
`.github/instructions/chapter14.instructions.md`.

**Verified against:** Python 3.14.4, pyyaml installed, default dbm backend
`dbm.sqlite3` on this system. All transcripts spot-checked by running
reference code in `/tmp` (never in the repo); the demo was run end-to-end
in the chapter dir and left no artifacts behind.

## Summary

The chapter is in good shape: all three exercises are achievable (verified
with reference solutions), the demo runs cleanly, data files are correct
(exactly one duplicate photo pair, as promised), and the f-string/YAML
transcripts reproduce exactly. The main problems are: (1) the shelve
file-layout transcript (`.dat`/`.dir`) no longer matches current Python,
which now uses an sqlite3 backend and creates a **single** file — a
load-bearing transcript the learner cannot reproduce; (2) the whole
reading still uses the two-fence `python`+`text` transcript style that
G1/Decision 7 requires converting to single `text` `>>>` fences; and
(3) the standard ch13-style retrofit items are missing (footer book-chapter
reference, Code Exploration section, demo solutions NOTE marker, VA
subsection). Effort: moderate — mostly mechanical (G1 conversion +
footnote fixes) plus a small rewrite of the shelve file-layout passage.

## A. Technical accuracy

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| A.1 | 🔴 | Reading, "Shelve" — `os.listdir(config['data_dir'])` transcript + following prose ("we see two files… `captions.dat` contains… `captions.dir` contains…") | On Python 3.14 (default dbm backend `dbm.sqlite3`), `shelve.open` creates a **single file** named `captions` — verified: listdir returns `['captions']`. The `.dat`/`.dir` transcript and both explanatory sentences are unreproducible on current Python. | Re-run and show the single-file result; replace the two-sentence `.dat`/`.dir` explanation with a short note that the physical file layout depends on the dbm backend (sqlite3 → one file; older gdbm/ndbm backends → `.dat`/`.dir` pairs, which is what the book showed). Keep the "the suffix `dir` has nothing to do with directories" aside only if we keep the legacy mention. |
| A.2 | 🟡 | Reading, "Filenames and paths" — `os.listdir('photos')` → `['feb-2023', 'jan-2023', 'mar-2023', 'notes.txt']` and `os.listdir('photos/jan-2023')` → `['photo1.jpg', 'photo2.jpg', 'photo3.jpg']` | Actual order on this system: `['notes.txt', 'feb-2023', 'mar-2023', 'jan-2023']` and `['photo3.jpg', 'photo1.jpg', 'photo2.jpg']`. The chapter only warns about order later, in "Walking directories". | Add a one-line note after the first listdir transcript: "The order of the results depends on details of the operating system, so your list may be in a different order." (Then the walk-section sentence can stay or be trimmed.) |
| A.3 | 🔵 | Reading, "Checking for equivalent files" | `md5` is presented without noting it is not cryptographically secure. Fine for duplicate detection, but a learner who copies `md5_digest` elsewhere may over-trust it. | Optional one sentence: "MD5 is not cryptographically secure, but for detecting duplicate files it is more than good enough." |
| A.4 | 🔵 | Demo, module docstring | Says "Requires: pyyaml package" but the demo explicitly degrades gracefully when pyyaml is missing ("YAML examples will be skipped"). | Soften to "Uses the pyyaml package for the YAML section (that section is skipped if it is not installed)." |

## B. Consistency & conventions

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| B.1 | 🟡 | Reading, all REPL sessions | Entire reading uses the two-fence style (separate `python` fence for input, `text` fence for output) — the anti-pattern G1 / Decision 7 batch-converts away (ch07–12 done; ch13 done). ~30 sessions affected. | Convert REPL sessions to single `text` fences with `>>>`/`...`; keep `def` blocks and non-REPL code in `python` fences (ch13 style). |
| B.2 | 🟡 | Reading, Attribution footer | Still the old "Original copyright: Copyright 2024…" phrasing — Decision Log item 1 requires the book-chapter reference (repo ch14 → **book Chapter 13**; the instructions file already says "Book Ch. 13"). | Replace with the approved phrasing: "Adapted from Chapter 13 of *Think Python: How to Think Like a Computer Scientist*, 3rd edition, by Allen B. Downey ([CC BY-NC-SA 4.0](…))." Keep remaining footer lines. |
| B.3 | 🟡 | Reading, Exercises section | No "Code Exploration" section (G5): the demo is only discoverable via the agent. The demo contains **complete solutions to all three exercises**, so the solutions warning is required. | Add a "## Code Exploration" section before "## Exercises" (ch13 wording): link `demo_files_and_databases.py`, summarize what it shows, and warn that it contains complete exercise solutions — work the exercises first. |
| B.4 | 🟡 | Demo | No `# NOTE: … complete solutions to Exercises … — coach with hints, don't paste these in.` marker (Decision Log item 11; ch09/ch13 pattern). The demo's `replace_all`, `add_word`, `is_image`, `add_path`, `walk_images` are the solutions to Exercises 1–3. | Add the NOTE marker above the first solution function (the instructions file already carries the do-not-provide warning — that half is done). |
| B.5 | 🟡 | Reading, Exercises intro | VA topics appear only as a one-sentence list (ch12 style), while the instructions file lists 10 topics and G3 (ch13 retrofit) established the named "Virtual assistant exercises" subsection. Reading lists 6 of the 10 instruction topics. | See Open question 1 — if retrofitting, add the subsection and align the topic list with the instructions file (1:1 mapping). |
| B.6 | 🔵 | `ex01_replace_all.py`, `ex02_add_word.py` | Scaffold shape drift: no `# YOUR CODE HERE` markers (plain `pass` + comment stubs, unlike ex03) and no doctests (the spec lives in the reading's test code). ex03 follows the standard shape. | Either (a) accept file-I/O exercises as the "visual capstone" variant of the scaffold shape (then make all three consistent, e.g. keep comment stubs) or (b) add doctests: ex01 can doctest `replace_all` against temp paths; ex02 can doctest `add_word` with a shelf opened in a temp dir. Leaning (a) — doctests that write files into the chapter dir are messier than the REPL capstones the reading already shows. |
| B.7 | 🔵 | Demo `add_word(word: str, db)` vs scaffold `add_word(word: str, db: object)` | Annotation inconsistency for the shelf parameter. | Use `shelve.Shelf` in both (demo: `import shelve` already present; scaffold ex02: add `import shelve`). `object` is legal but uninformative. |

## C. Pedagogical quality & improvements

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| C.1 | 🟡 | Reading (whole chapter) + instructions | The chapter never mentions the `with` statement, and the instructions' Common Pitfalls reinforces the manual pattern ("This chapter opens and closes files (and shelves) explicitly"). `with open(…)` is the idiomatic, exception-safe pattern learners will meet everywhere else; teaching only open/close leaves a gap. | Add a short passage (end of "Shelve" or in "Debugging") introducing `with` as the preferred idiom — e.g. show `with open('camel-spotting-book.txt') as reader: data = reader.read()` — and note that the chapter used explicit `close()` to keep the mechanics visible. Optionally soften the instructions pitfall to "prefer `with`; if opening manually, remember to close". |
| C.2 | 🟡 | Instructions file | Learning outcomes and Common Pitfalls promise `pickle` ("Persist Python objects using `pickle` and `shelve`", "`pickle` security", "Shelve uses pickle internally"), but the reading never mentions pickle at all. | Either add 2–3 sentences to the reading (e.g. in "Shelve" or "Storing data structures": shelve uses pickle under the hood; never unpickle untrusted data) or trim pickle from the instructions. Leaning: add the short note — the security warning is worth teaching. |
| C.3 | 💡 | Reading, "f-strings" | Strong section; the invalid-expression example is good. Could add one line that f-strings can contain any expression (format specs like `{x:.2f}` exist) to prevent "f-strings are just variable insertion" mental models. | Optional one sentence + example. |
| C.4 | 💡 | Reading, Exercise 3 | The capstone pseudocode `paths = # the list from the previous step` is slightly awkward as a fenced code block. | Could reword as prose: "take the `paths` list your loop just printed and pass its two elements to `same_contents`". |
| C.5 | 🔵 | `ex03` doctests vs demo `is_image` doctests | Scaffold has 3 doctests; demo has 4 (extra `['jpg', 'jpeg']` case). | Add the jpeg case to the scaffold so the spec matches the demo's. |

## D. Prose & presentation

| # | Sev | Location | Issue | Suggested fix |
|---|-----|----------|-------|---------------|
| D.1 | 🟡 | Reading, "f-strings" | "an expression in curly brace is converted" | "curly braces" |
| D.2 | 🟡 | Reading, "Debugging" | "Some systems use a newline, represented `\n`" | "represented by `\n`" |
| D.3 | 🔵 | Reading, Glossary, "binary mode" | "interpreted as sequence of bytes" | "as a sequence of bytes" |
| D.4 | 🔵 | Reading, "Filenames and paths" | `os.getcwd()` transcript shows `/home/dinsdale` (the book's author's home dir) without signaling it's illustrative; the next sentence does explain it ("a user named `dinsdale`"), so this is borderline. | Leave as-is, or add "(an example path)" to the transcript. Not worth changing on its own. |

## Verified clean

- **Compile:** `py_compile` passes on demo + all 3 scaffolds.
- **Exercise achievability (reference solutions run in `/tmp`):**
  - ex01: `replace_all('photos', 'images', …)` → `'These images are from Lorem Picsum at https://picsum.images\n'` — matches reading exactly.
  - ex02: full `words.txt` loop (113,783 words) → `db['opst'] == ['opts', 'post', 'pots', 'spot', 'stop', 'tops']`; the three large-set lines shown in the reading match the actual first three outputs (two more sets follow, covered by the reading's `...`).
  - ex03: all 3 scaffold doctests pass; capstone finds exactly **one** duplicate pair (`photos/jan-2023/photo1.jpg` / `photos/mar-2023/photo2.jpg`, md5 `aa1d2fc2…`) and `same_contents` → `True`, as the reading promises.
- **Transcripts re-run and matching:** f-string examples (incl. `1.523`, `18 months`, list/dict interpolation, `TypeError` message), YAML `dump` output (alphabetical keys, `- jpg` list style) and `safe_load` round-trip, shelve key/value/keys/values/`in`/for-loop outputs, `type(md5_hash)` → `<class '_hashlib.HASH'>`, both md5 digests, `repr` debugging example, walk file set (8 files; order caveat already present).
- **Demo:** runs end-to-end (exit 0); cleans up all its temp artifacts (`demo_captions*`, `demo_anagram*`, `demo_digests*`, `config_demo.yaml`, `photos/new_notes_demo.txt`); doctest-embedded expectations match reality.
- **Data:** `photos/` contains exactly the 7 jpgs + `notes.txt` the chapter references; `words.txt` present; no `data/` refs; no Jupyter artifacts.
- **Links/refs:** cross-chapter links (ch09, ch11, ch12) resolve; `File:` refs in instructions point to real scaffolds; exercise count 3 = 3 = 3 (reading/instructions/scaffolds).
- **Fence types:** no `python` fences containing `>>>` (the issue is the two-fence *style*, B.1, not misplaced prompts).
- **Instructions file:** Socratic tone, anti-spoiler policy present, "Solution awareness" warning present (B.4's in-demo NOTE marker is the missing half).

## Open questions

**Resolved 2026-08-17:** the author approved all five editor leans — see
Decisions Log item 13 in `EDITORIAL_PASS.md` (OQ1 yes incl. ch12 retrofit,
OQ2 sqlite3 rewrite, OQ3 keep stub style, OQ4 yes add `with` passage,
OQ5 delete + gitignore in front-matter pass).

1. **VA subsection (B.5):** retrofit ch14 to the ch13 "Virtual assistant exercises"
   subsection (and align the topic list 1:1 with the 10 instruction topics)?
   Note ch12 was deliberately left with the one-liner — if we retrofit ch14,
   decide whether to retrofit ch12 too for consistency, or accept the
   one-liner as the standard for topic-list chapters.
2. **Shelve file layout (A.1):** rewrite to the sqlite3 single-file reality
   with a legacy-backend footnote (my recommendation), or keep the book's
   `.dat`/`.dir` story and just add a "your system may differ" caveat?
3. **Scaffold shape for file-I/O exercises (B.6):** keep comment-stub +
   REPL-capstone style for ex01/ex02 (my lean), or add doctests?
4. **`with` statement (C.1):** add the short idiom passage to the reading?
   This changes what the chapter teaches, so it's an author call.
5. **Repo hygiene (not ch14 content):** untracked `dr_jekyll.txt` (141 KB)
   sits at the repo root — a learner-generated ch13 artifact. Suggest
   deleting it and/or adding `dr_jekyll.txt` to `.gitignore` during the
   front-matter pass.
