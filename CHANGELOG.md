# Changelog — what this edition changes

**Release 1 — 2026-11-21.**

Nothing in this repository was published before today, so there is no earlier release to
diff against. This file is therefore not a timeline: it is the **delta between the material
here and Allen B. Downey's original** *Think Python: How to Think Like a Computer Scientist*,
3rd edition ([upstream source](https://github.com/AllenDowney/ThinkPython)). Everything the
209 commits that built this edition spent five months deciding is already folded into the
description below; the working record — review passes, verification runs, decisions that were
reversed — stays in the git log (`git log --oneline`).

Chapter numbers below are **repository** numbers, which run one ahead of the book
(`chapter04` = book Ch. 3).

## Format and tooling

| In the original | In this edition |
|---|---|
| Jupyter notebooks (`.ipynb`) + a `thinkpython` package | One markdown reading per chapter; no Jupyter, no build step, no install |
| `jupyturtle` for graphics | Standard library `turtle` |
| `thinkpython.diagram` dynamic diagrams, and state/stack/call graphs as SVG | Mermaid flowcharts, plus a few PNGs for figures Mermaid cannot represent |
| Jupyter magics: `%%expect`, `%xmode`, `%%add_method_to` | Plain-text REPL transcripts in `text` fences (`>>>`), re-verified against Python 3.14; `%%add_method_to` replaced by a class-header convention (see below) |
| Jupyter shell commands (`!head`, `!tail`) | VS Code terminal examples |
| `structshape` for inspecting data | Inline descriptions |
| Shared `data/` folder at the repository root | Each chapter holds the data files it uses (`words.txt`, the Gutenberg texts, `photos/`), so a chapter's code runs from that chapter's folder with bare filenames |
| No type annotations | Full modern annotations throughout (`list[str]`, `-> None`), including in the reading's code |

Added: **Chapter 1 (Setup)** — VS Code, Python, and assistant configuration. It has no
counterpart in the book; every other reading maps to a book chapter.

**Every reading opens with a contents block.** Immediately under its title, an
`**In this chapter:**` line links that file's own `## ` headings — H2s only, `## Attribution`
included, no H3 subsections — to their anchors in the same file. The block is harvested from the
headings rather than hand-written, which makes a heading rename a two-site edit: contents and
headings must agree in both directions and in order, and that agreement is checked whenever a
reading is edited.

**Every reading closes the same way.** One `---`-separated line sits immediately above
`## Attribution` — the previous chapter, this chapter's `exercises/` and `examples/` folders
(whichever exist), the [chapter guide](README.md#chapter-guide), and the next chapter — and
`## Attribution` stays the file's last section. Chapter 1 has no previous link; Chapter 20 has
no next link and no `exercises/` or `examples/` folder to link.

**Methods are shown in the class they belong to.** A notebook could add a method to an
existing class with `%%add_method_to`; a markdown reading has no equivalent, and dropping the
magic left Chapters 17–18 printing bare `def translate(self, ...)` blocks that a reader cannot
attach to `Point` by typing them in, and Chapter 16 reprinting `class Time:` with one method in
it — which, typed into a REPL, replaces the class and quietly loses `__str__`. Now every such
listing in Chapters 16–19 shows the new method indented inside a `class X:` header whose first
body line is a comment standing in for the code you already have:

```python
class Point:
    # ... __init__ and __str__ from earlier in this chapter ...

    def translate(self, dx: float, dy: float) -> None:
        ...
```

Chapters 16, 17, and 18 all say so, each in its own words (Chapter 16 labels it "Following
along"): add each method to your own copy of the class and run the file — that is how the
transcripts in those chapters were produced.

## Exercises

The book's exercises are prose prompts with code to be typed in. Here each one is a file:

- **80 exercise scaffolds** (`chapterXX/exercises/exNN_name.py`): the exercise text as the
  module docstring, **doctests as the executable spec**, and a `# YOUR CODE HERE` stub. The
  doctests are the verdict — they are written so that a correct solution passes them, so you
  learn from a red `doctest` run rather than from an assistant's opinion.
- Exercises the book left unnumbered are numbered (Ch. 9, 10, 12, 13, 15, 16, 17, 18, 19), and
  each chapter's coaching instructions map 1:1 onto that numbering with `File:` references.
- **Chapter 3 had no scaffolded exercises at all**; it now has five files covering its seven
  numbered exercises, including three written for this edition (`total_bill`, `make_greeting`,
  `celsius_to_fahrenheit`).
- **Two new exercises:** Chapter 15 Exercise 4 (`make_copy` / `add_seconds`) and Chapter 16
  Exercise 2 (`add_time` as a method).
- **Chapter 4 Exercise 9** (`compute_elapsed`) returns seconds — `-> int`, not
  `tuple[int, int]` — with the `// 60` / `% 60` step in a second graded function
  `minutes_and_seconds`. Tuples are not taught until Chapter 12, and Downey's Ch. 3 has no
  elapsed-time exercise to be faithful to, so the pair was this edition's own addition; his own
  time arithmetic lives in the classes chapters, and Chapter 15's `subtract_time` here returns
  seconds too. Plurals stay ungrammatical ("1 minutes") on purpose: choosing "minute" vs
  "minutes" needs `if`, which is Chapter 6.
- **Chapter 4 Exercise 4** (`bottle_verse`) keeps an `n = 1` doctest that Chapter 4 vocabulary
  cannot satisfy — `1 bottle` / `No more bottles` needs `if`, which is Chapter 6. The scaffold
  says so, and the coach sequences it: get `n = 3` green now, revisit after Chapter 6.
- Where the book printed a worked answer inside a chapter, it is now a hint (Chapter 11
  Exercise 1), and where a later chapter re-uses an earlier exercise's solution, the reading
  says so and lets you skip (Chapter 16's `is_after`, which displays the Chapter 15 Exercise 2
  answer).
- Not every numbered exercise has a scaffold file — the numbering skips where the exercise is a
  REPL or turtle drill rather than a function to write — and the reading says so where the
  omission could puzzle you: Chapter 8's Exercise 6 states plainly that it has no scaffold,
  because it is the REPL route to Exercise 5.

## Worked examples

46 example programs (plus Chapter 19's `unittest` suite), 1–3 per content chapter — small runnable programs rather than in-text
snippets, each with a module docstring, type annotations, and an `if __name__ == "__main__":`
demo. None contains an exercise solution.

Two rules shape them, and both are load-bearing:

- **Concept boundaries.** A chapter's examples use only constructs that chapter and earlier ones
  have taught: no f-strings before Chapter 14, no `dict` before Chapter 11, no `set` before
  Chapter 19, no `turtle` before Chapter 5. So an example can't solve your exercise in
  vocabulary you haven't met. Where the reading's own code needed those constructs, the example
  uses concatenation and `str()` instead, with output checked byte-for-byte against the original.
- **Each chapter has a theme**, so the program is something you might want to run rather than a
  demonstration of syntax — and the theme is chosen so that the capability the chapter *adds* is
  what the program is doing, not a costume over generic code: a space launch (Ch. 2), a pizza party
  (Ch. 3), a band on tour (Ch. 4), a small space scene drawn from a generalization chain (Ch. 5), a
  launch countdown and a guessing game (Ch. 6), a quest map (Ch. 7), a detective's case file (Ch. 8),
  a night at the newspaper's copy desk (Ch. 9), a treasure hunt (Ch. 10), a lexicographer's desk and
  its drawers of slips (Ch. 11), puzzle night at the Anagram Club (Ch. 12), a stylometry bench that
  measures — and then impersonates — a book's vocabulary (Ch. 13), the archive basement of a
  historical society (Ch. 14), the night shift at a bus depot (Ch. 15), a bakery's front of house
  (Ch. 16), an arcade world (Ch. 17), the weekly card table (Ch. 18), and the escape-room designer's
  workbench (Ch. 19).

Chapter 19 also carries the book's classic `unittest` suite as a runnable file
(`test_word_extras.py`, 18 tests), and Chapter 1's `test_setup.py` checks your install.

## Coaching by an AI assistant

This is the part with no counterpart in the original, and the reason the edition exists.

- Each chapter has a coaching file (`.github/instructions/chapterXX.instructions.md`) that maps
  its exercises 1:1 to the reading and escalates to hints only when you ask: predict, run,
  observe, explain.
- **Reference solutions are agent-only.** They live in a `## Reference Solutions` section the
  coach may read and may check your work against, but never show or paste. Chapters 4, 5, 6, and
  7 previously had none — Chapter 4's coach could only eyeball your `bottle_verse`; now it
  checks it.
- **A reference solution has to run.** Several composed an earlier exercise's helper by name,
  which runs only if something else already defined it; Chapter 9 Exercise 4, Chapter 12
  Exercise 6, and Chapter 14 Exercise 3 now carry standalone copies of the helpers they call
  (`check_word`, `word_distance` and `build_anagram_dict`, `md5_digest`) so the coach can run a
  block on its own before judging your code against it. And a note that had told the coach the
  Chapter 8 `uses_only` / `uses_all` copies were case-sensitive was wrong — they `.lower()` both
  sides — so the coaching notes now describe what the shipped code actually does.
- **Doctests, not the model, render the verdict** on your code.
- These are prompt-level guardrails, not enforced sandboxing — they shape what a well-behaved
  assistant does. A determined learner can still ask for the answer; the scaffolds just make the
  honest path the easiest one.
- Coaching now tracks the reading it belongs to: Chapter 8's outcomes, vocabulary, and pitfalls
  still carried the book's `while`-loop chapter, which this reading does not cover; Chapter 19
  now distinguishes `word_extras.uses_none` (the `any()` version the reading teaches) from
  Exercise 1's set-based answer; Chapter 20 agrees with its reading on the three R's.
- One word for the tool: the abbreviation `coding agent (the "VA")` is gone from the readings,
  which now introduce it as a **coding assistant**; Downey's own "virtual assistant" — his name
  for the same tool in the exercises he wrote — stays as he wrote it.

## Corrections to the original's listings and claims

Every code block and REPL transcript was executed and the quoted output compared with what
current Python prints. The text changed where they disagreed:

- **Ch. 3:** the claim that in a script "only the value of the last expression is displayed" was
  wrong in both modes — a REPL prints every bare expression, a script prints none. Replaced with
  the true script-mode behavior, which is also the premise of Exercise 3. And the illegal-name
  transcripts now quote current messages (`invalid decimal literal` for `76trombones`), with a
  note that the wording after `SyntaxError:` depends on your Python version.
- **Ch. 4:** `math.sqrt(5)` printed the pre-3.11 17-digit repr (`2.2360679774997898`); current
  Python shows `2.23606797749979`. The block now opens with the `import math` it needs, so it
  runs as printed.
- **Ch. 6:** `math.log10(0)` now reports `ValueError: expected a positive input`; the
  `IndentationError` transcript no longer shows a `^` caret or an indented `File` line; and
  "almost 3000 frames" on the stack became the default limit of ~1000.
- **Ch. 7:** the incremental-development transcripts for `distance` now show the `0.0` a REPL
  displays for the placeholder return value; the original showed the `print` output only, so the
  session a learner typed did not match the page. The `factorial(3)` transcript now shows the `6`
  the REPL echoes back once the trace finishes printing, and a note tells the reader that a
  traceback's `File "..."` line depends on how the code was run.
- **Ch. 9:** the find-and-replace transcript closes the writer before counting names in the new
  file. Without `writer.close()` the buffer is not flushed and the count that follows is
  unreachable — the page says 207, an unclosed file yields 160. Also `fruit[1.5]` now quotes the
  Python 3.11+ message (`string indices must be integers, not 'float'`).
- **Ch. 10:** `''.join(reversed('parrot'))` returns `'torrap'`, not the `'torrpa'` the original
  prints.
- **Ch. 10:** the opening preview linked "objects" to Chapter 9, which has no objects section;
  the link is gone, since Chapter 10 covers objects and aliasing itself.
- **Ch. 13:** the `random.choice` transcript on a dictionary now shows a real
  `KeyError: 3341` rather than a bare `KeyError`.
- **Ch. 14:** the f-string transcript that interpolates a list and a dictionary now shows what
  Python 3.12+ prints — a double-quoted repr, because the string contains single quotes.
- **Ch. 9:** `check_word2` enforced the wrong constraint — it duplicated `check_word`'s "E not at
  index 2" instead of TOTEM's actual new rule ("E not at index 3"), so it wrongly accepted words
  like `BEGEM`.
- **Ch. 11:** the list-as-key `TypeError` updated to the Python 3.11+ wording
  (`cannot use 'list' as a dict key (unhashable type: 'list')`), flagged as version-dependent.
- **Ch. 12:** the quoted `t.remove('l')` error message brought up to date.
- **Ch. 13:** `print(punctuation)` is one character shorter than the book's transcript, because
  this edition's local copy of the book (`pg43.txt`) contains no straight apostrophes.
- **Ch. 16:** the "Complete Time class" example called an undefined `make_time`; it calls
  `Time(...)`.
- **Ch. 17:** the opening cited a nonexistent "day of the year" class. The coaching note about
  turtle coordinates was also wrong (the origin is the window center with y up, not the upper-left
  with y down) — which is why the raw-coordinate calls draw flipped relative to the diagrams.
- **Ch. 18:** the Kangaroo exercise had lost the mutable-default bug it exists to teach, an
  casualty of adding annotations. Restored.
- **Ch. 19:** the failing-`unittest` traceback shows `File "<stdin>"`, which is what a piped run
  reports (a current interactive REPL names the input differently — the readings now say so);
  and the argument-packing `mean` cross-reference points at Chapter 12, where it is
  defined.
- **Ch. 19:** three back-references named chapters that do not teach what they are cited for —
  the classic survivor of the book-vs-repository numbering offset. "Chapter 9" stood for the
  word-list `append` loop, which is Chapter 10's "Making a word list", and twice for `uses_none`,
  which is Chapter 8 Exercise 1; each now names the chapter that teaches it.
- **Ch. 6 and Ch. 10:** exercise headings mislabeled relative to their content, and
  `pop_first`'s parameter now annotated `list[str]`.
- Cross-references corrected throughout (Ch. 19's `subtract` → Ch. 13, Ch. 20's debugging tools →
  Ch. 15, Ch. 9/10 chapter links), and the Chapter 14 `shelve` transcript rebased from the
  Jupyter `config['data_dir']` idiom to the bare `captions` filename this edition uses.

Verified rather than changed: 113,783 words in `words.txt`, the `pg345_cleaned.txt` regeneration
and its 15,475 lines, the Jonathan 199/200 and Thomas 207 mention counts, the seeded deck
shuffles, the seeded five-card bridge hand and its 5 high-card points, the *Count of Monte
Cristo* pale/pallor tally (223 lines case-sensitive, 226 with `re.IGNORECASE`), and the
reducible-word and anagram capstones.

## Chapter by chapter

| Repo | Book | Topic | What this edition adds or changes |
|---|---|---|---|
| 1 | — | Setup | Written for this edition: VS Code, Python, assistant configuration, `test_setup.py` |
| 2 | 1 | Programming as a Way of Thinking | Conceptual intro and REPL examples; `mission_control.py`, which previews each ingredient the chapter names, once, in context |
| 3 | 2 | Variables and Statements | Worked example; five exercise scaffolds where the book had none; script-mode behavior corrected |
| 4 | 3 | Functions | Type conversion, fruitful/void functions, floor division and modulus; three examples; 9 exercises incl. new ones; transcripts re-verified |
| 5 | 4 | Functions and Interfaces | `jupyturtle` → `turtle`; two drawing examples that compose the generalization chain; exercise figures kept |
| 6 | 5 | Conditionals and Recursion | Stack diagrams to text; three examples; three transcript corrections; exercise headings fixed |
| 7 | 6 | Return Values | Diagram converted; `hero_map.py`, the reading's incremental development as pure doctested functions |
| 8 | 7 | Iteration and Search | State diagram converted; three examples; coaching realigned to what this reading actually teaches |
| 9 | 8 | Strings and Regular Expressions | Slice diagram converted; shell → terminal; two examples; `check_word2` bug fixed |
| 10 | 9 | Lists | State diagrams converted; three examples (the treasure hunt) |
| 11 | 10 | Dictionaries | Diagrams and call graphs converted; three examples; inline solution replaced by a hint; `TypeError` wording updated |
| 12 | 11 | Tuples | `structshape` → inline descriptions; three examples showcasing packing, unpacking, and `zip` |
| 13 | 12 | Text Analysis and Generation | Three examples incl. the Markov pipeline; punctuation transcript corrected for the local text |
| 14 | 13 | Files and Databases | Three examples (`os.walk` + MD5, YAML config, `shelve`); `shelve` transcript rebased; scaffolds converted to doctest spec |
| 15 | 14 | Classes and Functions | Diagrams converted; three examples; new Exercise 4 |
| 16 | 15 | Classes and Methods | Two examples, incl. a new `Money` class for operator overloading in a fresh domain; new Exercise 2; two reading errors fixed |
| 17 | 16 | Classes and Objects | Diagrams converted; two examples (the arcade world); two errors fixed |
| 18 | 17 | Inheritance | Three examples over the Card/Deck/Hand hierarchy; Kangaroo's bug restored |
| 19 | 18 | Python Extras | Three examples plus the runnable `unittest` suite; transcript and cross-reference fixes |
| 20 | 19 | Final Thoughts | Cross-references to repository numbering; debugging-strategy list made to match Ch. 13 |

## Attribution

- **Original work:** *Think Python: How to Think Like a Computer Scientist*,
  3rd edition by [Allen B. Downey](https://allendowney.com),
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Adaptation:** [Titus Klinge](https://titusklinge.com), 2026
- **Adaptation license:**
  [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- **Code license:** [MIT](https://mit-license.org/) — see [LICENSE.md](LICENSE.md)
- **Upstream source:** [AllenDowney/ThinkPython](https://github.com/AllenDowney/ThinkPython)

This adaptation does not imply endorsement by the original author.
