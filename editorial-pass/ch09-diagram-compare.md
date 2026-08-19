# Ch09 slice diagram — comparison (temporary; delete after a decision)

Open this file in VS Code's Markdown preview and compare against the
original SVG: `chapter09/images/string-slice-diagram.svg`.

All options must convey: the indices `0`–`6` point at the gaps *between*
the characters of `banana` — index `n` sits just **before** the nth
character — and (in the marked variants) that `fruit[3:6]` selects `ana`.

---

## Option A: Markdown table — indices row, then characters row

Each index sits at the left edge of the cell above its character, i.e. in
the gap just before that character. `6` has no character after it.

|   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|:-:|:--|:--|:--|:--|:--|:--|:--|
|   | b | a | n | a | n | a |   |

Read with the prose: "Each number marks the gap just before the character
to its right, so `6` marks the position just after the last character."

### Option A2: same, with the `[3:6]` slice marked

The bolded characters are the ones `[3:6]` selects:

|   | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|:-:|:--|:--|:--|:--|:--|:--|:--|
|   | b | a | n | **a** | **n** | **a** |   |

Prose: "The letters between indices `3` and `6` — the bold `ana` — are
what `fruit[3:6]` selects."

---

## Option B: Mermaid `block-beta` (true grid layout)

```mermaid
block-beta
  columns 27
  space:2 i0["0"] space:3 i1["1"] space:3 i2["2"] space:3 i3["3"] space:3 i4["4"] space:3 i5["5"] space:3 i6["6"]
  space:3 c0["b"] space:3 c1["a"] space:3 c2["n"] space:3 c3["a"] space:3 c4["n"] space:3 c5["a"] space:3
```

(If this block fails to render or the columns misalign in your VS Code
version, that's a data point in itself — the grid math above places each
index one unit left of its character.)

---

## Option C: the current `flowchart` attempt (in the reading now)

```mermaid
flowchart TB
    subgraph s["string"]
        direction LR
        c0["b"] --- c1["a"] --- c2["n"] --- c3["a"] --- c4["n"] --- c5["a"]
    end
    subgraph i["indices"]
        direction LR
        i0["0"] ~~~ i1["1"] ~~~ i2["2"] ~~~ i3["3"] ~~~ i4["4"] ~~~ i5["5"] ~~~ i6["6"]
    end
    i0 -.-> c0
    i1 -.-> c0
    i1 -.-> c1
    i2 -.-> c1
    i2 -.-> c2
    i3 -.-> c2
    i3 -.-> c3
    i4 -.-> c3
    i4 -.-> c4
    i5 -.-> c4
    i5 -.-> c5
    i6 -.-> c5
    sl["fruit[3:6] → 'ana'"]
    i3 ==> sl
    i6 ==> sl
```

---

## Option D: the original SVG (reference)

`chapter09/images/string-slice-diagram.svg` — open it next to this preview.

---

## Comparison notes

- **A / A2** render identically in every markdown renderer (including the
  agent-facing plain text), need no prose gymnastics beyond one sentence,
  and survive print. Alignment is approximate (cell width vs. character
  width) but the "index-before-its-character" reading is unambiguous with
  the one explanatory sentence.
- **B** is the only option that places the indices *pixel-accurately* in
  the gaps, but it depends on the renderer's block-beta grid behavior and
  is the most brittle of the Mermaid options.
- **C** is what the author already rejected (spaghetti of edges).
- **D** is pixel-accurate and clean, but it's an image: invisible to text
  search, not agent-readable, and the repo's direction (Decision 6) is
  away from static images where possible.
