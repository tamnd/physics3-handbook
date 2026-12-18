# The content format

This file fixes the source format of physics3-handbook. It covers the folders, the YAML files, the Markdown forms, the math and the blocks. It also covers the links to Lean, the concepts, the quantities and the references. The toolchain `phb` of tamnd/physics3-agent parses this format and nothing else. A form that is not in this file is a fault. The format is that of Math 3.0 with the physics blocks and the units added. The reasons are in [plan/40-the-chapter.md](plan/40-the-chapter.md), [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md) and [plan/45-architecture.md](plan/45-architecture.md).

## 1. The repository

```
physics3-handbook/            content only; the tooling is in physics3-agent (P1)
  content/
    series.yaml               the series: title, author, licence, the list of volumes
    <code>-<slug>/            one folder for each volume, as M1-mechanics/
      volume.yaml             code, title, level, budget, prerequisites, chapters
      00-front/               preface, how to use the volume, the kit, the constants version
      01-<slug>/              one folder for each chapter
        chapter.yaml
        index.md              opening, goals, "Are you ready?", "Predict"
        01-<slug>.md          one file for each section
        ...
        08-lab.md             the lab of the chapter, a section file after the last section
        09-misconceptions.md  the misconceptions, the last section file
        summary.md
        exercises.md          the problems
        solutions.md          answers, solutions and hints
        notes.md              history, uses today, other books, "Talk about it"
      99-back/                appendices written by hand
  roadmap.yaml                the catalogue of volumes, generated from docs/plan/roadmap/ (docs/roadmap.md)
  concepts/<shelf>.yaml       the concept registry (P6)
  quantities.yaml             each quantity with its symbol, dimension, SI unit and home
  constants.yaml              the constants with value, uncertainty, unit, source and version
  notation/<shelf>.yaml       the symbols and conventions of each shelf
  refs/<key>.yaml             one file for each work cited (refs/README.md)
  style/banned.yaml           the banned list (docs/writing.md, section 2)
  i18n/<lang>/                translations, with the same paths as content/ (docs/languages.md)
  figs/<code>/                one program for each figure
  sims/<code>/<name>/         Go simulations, each with a test
  examples/<code>/            Go code that the text prints, with tests
  data/<code>/<name>/         fetch script, checksums, licence, citation, extract
  labs/<code>/                microcontroller sketches and phyphox configurations
  EDITION                     the pins: physics3-lean, Mathlib, Physlib, Lean, phb, Python, Math 3.0
  lean/book.json              the copy of book.json at the pinned commit of physics3-lean
  docs/                       the docs for writers and the plan
  tools/                      small scripts for the data of this repository
  scripts/ci.sh               the checks, with the pinned phb
```

File and folder names use lower case ASCII, digits and hyphens. The number prefix fixes the order. The slug of a chapter folder is one to three words.

## 2. The YAML files

### series.yaml

```yaml
title: Physics 3.0
author: Duc-Tam Nguyen
license: CC BY-NC-SA 4.0
volumes: [S1, S2, ...]       # the codes, in the order of roadmap.yaml
slugs:                       # the folder slug of each volume, as in roadmap.yaml
  S1: pushes-and-pulls
  ...
```

`volumes` is the list of codes that `phb` reads, as in Math 3.0. `slugs` gives the slug of each code, so that the folder of a volume is `<code>-<slug>`.

### volume.yaml

```yaml
code: M1
title: Mechanics
description: >-       # optional: one paragraph on why to read the volume
  At school you used Newton's laws for constant forces ...
slug: mechanics
level: undergraduate  # one of the six levels of plan/roadmap/levels.md
year: 1               # undergraduate only
budget: 480           # pages
prerequisites: [S15]  # physics volume codes, as in roadmap.yaml
math3: [N1]           # Math 3.0 volume codes, checked against the pinned roadmap of Math 3.0
units: SI             # SI, or natural with the table of section 6
state: 2026-12        # graduate and research only: the month the survey closed (P19)
lean_lib: M1          # the lean_lib in physics3-lean
chapters:
  - 01-describing-motion
  ...
```

Without `description`, the English page of the volume uses the paragraph "Why read it" of the volume in `docs/plan/roadmap/`.

### chapter.yaml

```yaml
title: Orbits
budget: 36            # pages
concepts: [effective-potential, escape-speed, ...]
figures: [m1-orbits-opening, ...]
sims: [orbit]
data: [horizons-mars]
sources: [kleppner2014, ...]
```

`concepts` lists the concepts whose home is in this chapter. The check compares it with the registry and with the bold terms in the text.

## 3. Markdown files

Each `.md` file starts with a front matter block with `title`. Then CommonMark with these limits:

- **Headings.** The file title is the section heading. Inside a file, use only `##` and `###`.
- **No raw HTML and no raw LaTeX outside math.**
- **Emphasis.** `*italic*` for stress and titles of works. `**bold**` only for a term at its home (section 8).
- **Lists, pipe tables with a header, block quotes with a source, and fenced code with a language** (`go`, `lean`, `text`).
- **One paragraph is one line.** A line break inside a paragraph is a fault.
- **No footnotes, no tabs, no trailing spaces, and a final newline.**

## 4. Math

- **Inline math is `$...$`.** Display math is `$$...$$` on lines of its own.
- **A numbered display has a label** after it on the same line: `$$ \mathbf{F} = m\mathbf{a} $$ {#eq:newton-second}`.
- **Allowed environments inside math:** `aligned`, `cases`, `matrix`, `pmatrix`, `bmatrix`, `vmatrix`, `array`, `gathered`, `split`.
- **Only the commands of the math table of `phb`,** so that the PDF and the EPUB agree. The macros of the notation registry are in the table.
- **No `\text{}` with math inside.** No `\left` and `\right` pairs that span lines.

## 5. Block forms

Blocks use fenced divs with three colons. The first word is the kind, then an optional label, then an optional name in brackets, then optional attributes in braces.

```markdown
::: law law:gravitation (Newton's law of gravitation) {evidence=xp:cavendish}
Two point masses $m_1$ and $m_2$ at a distance $r$ attract each other with a force of size $F = G m_1 m_2 / r^2$.
:::
```

| Kind | Label prefix | Numbered | Lean tie expected | What `phb` checks |
| --- | --- | --- | --- | --- |
| `law` | `law:` | yes | where one exists | Units of each side; `evidence` names an experiment, a lab or a data lab |
| `model` | `mod:` | yes | where one exists | Assumptions listed; a section tests it |
| `definition` | `def:` | yes | where one exists | Symbol and unit match `quantities.yaml` |
| `derivation` | `der:` | yes | where one exists | Dimensions of each step |
| `theorem`, `proposition`, `lemma`, `corollary` | `thm:`, `prop:`, `lem:`, `cor:` | yes | yes | As in Math 3.0 |
| `proof` | none | no | no | As in Math 3.0 |
| `example` | `ex:` | yes | no | Each result recomputed from its inputs; units on every number |
| `estimate` | `est:` | yes | no | Arithmetic and units; within a factor of 3 of the stated value |
| `experiment` | `xp:` | yes | no | Source cited; data source named when the reader uses it |
| `lab` | `lab:` | yes | no | A `safety` block in each home lab; data, licence and citation in each data lab |
| `safety` | none | no | no | Inside a lab; required in each home lab |
| `simulation` | `sim:` | yes | no | The program exists in `sims/` and its test passes |
| `misconception` | `mis:` | no | no | Linked to a section or a lab |
| `state` | `state:` | no | no | Research volumes only; has a date and sources |
| `remark` | `rem:` | yes | no | |
| `check` | `chk:` | no | no | Each has an `answer` |
| `answer` | refers to `chk:` or `exr:` | no | no | |
| `note` | none | no | no | Takes `for=parents`, `for=teachers` or `for=history` |
| `exercise` | `exr:` | yes | optional | Printed as "Problem" |
| `solution`, `hint` | refer to `exr:` | no | no | |
| `figure` | `fig:` | yes | no | The program exists |
| `lean` | refers to a label | no | generated | The label has a tie |

The kinds of Math 3.0 work in `phb` from the start. The physics kinds and their checks arrive in phb v0.2.0 ([plan/45-architecture.md](plan/45-architecture.md)).

Statements, laws, models, derivations, examples, estimates, experiments, labs and simulations share one counter for each chapter: Law 12.1, Example 12.2, Lab 12.3. Figures, tables, equations and problems have their own counters.

### Labs and safety

```markdown
::: lab lab:pendulum-g (g from a phone pendulum) {kind=home kit=phone}
Goal, kit, method, analysis and comparison with the accepted value.

::: safety
Hang the phone from a fixed point at most 1 m above a soft floor. Check the knot before each run.
:::
:::
```

`kind` is `activity`, `home`, `data` or `reproduction`. `kit` is `kitchen`, `phone`, `maker`, `optics` or `extras` ([plan/41-experiments.md](plan/41-experiments.md)). A data lab names its data set: `data=horizons-mars`. An activity for children with heat, sharp tools, small parts or water near electricity has `adult=true`.

### Examples and estimates

An `example` or `estimate` block gives its inputs and its formula, so that `phb` can compute the result. The check fails when the printed result does not match the computed one at the printed precision. physics3-agent fixes the form of the inputs with this check in v0.2.0, and this file then shows it.

### Problems

```markdown
::: exercise exr:mars-period {level=1 kind=data}
...
:::
```

Attributes:

- `level`: 1 to 3, printed as ★ to ★★★ (required);
- `kind`: `estimation`, `derivation`, `computation`, `data` or `context` (required);
- `lean`: true for a Lean problem;
- `sim`: the simulation that the problem uses;
- `source`: a reference key.

Each problem has an `answer` in `solutions.md`. Levels 1 and 2 have a `solution`, level 3 has a `hint`:

```markdown
::: answer exr:mars-period
About 1.88 years.
:::

::: solution exr:mars-period
...
:::
```

`phb check` gives S004 for a missing or wrong `level` or `kind`, E005 for a problem with no solution (levels 1 and 2) or no hint (level 3), E005 for a problem with no answer (a warning until phb v0.2.0 is released, then a fault), E002 for a second answer, solution or hint, and E006 for a `sim=` with no folder `sims/<code>/<name>/`.

### Figures

```markdown
::: figure fig:mars-ellipse {fig=m1-mars-ellipse width=0.8}
The measured positions of Mars lie on an ellipse with the Sun at one focus.
:::
```

`fig` names the figure program in `figs/<code>/`. The body is the caption.

Each figure has alt text, for readers who cannot see the picture. `phb` takes it from `alt="..."` on the block when it is there, else from `ALT` in the figure program, `@figure(..., alt=ALT)`. Put `ALT` in each new figure program. In a translation, the file of labels of the program, `i18n/<lang>/figs/<code>/<name>.yaml`, translates `ALT` as it translates the other words of the figure: the English text is the key, the translation is the value. A translated page may also put its own `alt="..."` on the block; the structure check (I001) does not compare `alt=`. A figure with no alt text is F006. It is a warning in phb v0.2.0 and becomes a fault when M1 is released (v0.5.0).

### A statement without Lean

A statement that has no Lean tie on purpose carries the reason:

```markdown
::: law law:hubble (Hubble law) {evidence=lab:hubble-diagram lean="none: an empirical law; the evidence is the data lab"}
```

## 6. Units, quantities and constants

- **`\qty{value}{unit}`** writes a number with its unit: `\qty{9.81}{m/s^2}`. `phb` sets the space and the decimal mark of the language. Units use the SI symbols.
- **`\const{symbol}`** writes a constant from `constants.yaml`, with the value, unit and uncertainty that the level asks for.
- **A number typed by hand that matches a known constant is a fault.**
- **`quantities.yaml`** gives each symbol its dimension in the seven base dimensions of ISO 80000. The units check uses it on each labelled display and each example.
- **A volume in natural units** has `units: natural` in `volume.yaml` and a table in its front matter to put the units back.

## 7. Data, simulations and code

- **A data set** lives in `data/<code>/<name>/` with `fetch.py`, `SHA256SUMS`, `LICENSE.md`, `CITATION.md` and `extract/` (under 2 MB). A figure or a lab names it by `<name>`.
- **A simulation** lives in `sims/<code>/<name>/` with `main.go`, a `_test.go` file and a short README. The Go module is `github.com/tamnd/physics3-handbook/sims`.
- **A Go listing** names a file and a region: ```` ```go file=sims/M1/orbit/verlet.go region=step ````. `phb` copies the region. Hand-written Go in the text is a fault.
- **Lean appears only through `::: lean` boxes** and the appendix "How to read Lean" ([lean.md](lean.md)).

## 8. Terms, concepts and the index

- **`**term**` in bold marks the home of a concept.** The term must match a concept in `concepts/<shelf>.yaml` whose home is this section. A concept without its bold term at the home is a fault.
- **Each bold term goes to the index and the glossary of the volume.**
- **Other index entries use a span:** `[effective potential]{.idx}` or `[energy]{.idx sub="of an orbit"}`.
- **A recall of a concept** uses `[[momentum]]` or `[[momentum|momenta]]`. A forward reference is `[[geodesic>]]`.
- **A Math 3.0 concept or theorem** is named with its volume code, as `math3:N1`, and linked to its home in Math 3.0 (P5).

## 9. Cross references and citations

- **`@law:gravitation`** prints "Law 11.2". `@eq:newton-second` prints "(3.1)". `@fig:mars-ellipse` prints "Figure 12.3". `@sec:effective-potential` prints "Section 12.2".
- **A section label comes from the file name.** A subsection gets one in braces: `## Circular orbits {#sec:circular-orbits}`.
- **`[@kleppner2014]`** prints "[Kleppner and Kolenkow 2014]". `[@kleppner2014, Chapter 10]` adds the place.
- **Each key exists in `refs/`.** Each work in `refs/` is cited at least once, or the check warns.

## 10. The link to Lean

The label is the tie. In physics3-lean the declaration carries `@[book "law:gravitation"]`. In the handbook the writer writes the label and nothing else. `EDITION` pins the commit of physics3-lean, and `lean/book.json` is the copy of `book.json` at that commit. [lean.md](lean.md) gives the rules.

## 11. Translations

A translated file under `i18n/<lang>/` uses this format, with the extra front matter fields `source`, `source_hash`, `translator` and `reviewed_by`. It has the same blocks, labels, attributes, display math, references and citations as its English file, in the same order ([languages.md](languages.md)).
