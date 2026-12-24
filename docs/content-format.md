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
- **Only the commands of the math table of `phb`,** so that the PDF and the EPUB agree. The macros of the notation registry are in the table. Any other command is the fault S013 from physics3-agent v0.1.4 on, because the build of the site or of the PDF stops at it. The macros of `phb` (`\qty`, `\unit`, `\const`) are right, and so are the body of `\text{...}` and the arguments of `\qty`, `\unit` and `\const`.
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
| `example` | `ex:` | yes | no | Each result recomputed from its inputs at the printed precision; units on every number |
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
| `quantities` | none | no | no | In a file of `99-back/` only, with no title, no attributes and an empty body; `phb` fills it (section 6) |

The kinds of Math 3.0 work in `phb` from the start. The physics kinds and their checks arrive in phb v0.2.0 ([plan/45-architecture.md](plan/45-architecture.md)).

Statements, laws, models, derivations, examples, estimates, experiments, labs and simulations share one counter for each chapter: Law 12.1, Example 12.2, Lab 12.3. Figures, tables, equations and problems have their own counters.

A table that the text refers to has a caption with a label. The caption is a paragraph of its own under the table and starts with a colon, and the text refers to it with `@tbl:`:

```markdown
@tbl:water-heat gives the heat for each step.

| Step | Heat (kJ) |
|---|---|
| Warm the ice | 21 |
| Melt the ice | 334 |

: The heat that turns \qty{1}{kg} of ice at \qty{-10}{°C} into water at \qty{0}{°C}. {#tbl:water-heat}
```

The books print "Table 6.1." before the caption ("Bảng 6.1." in Vietnamese), and the reference becomes a link with the same number. A label is lower case, starts with the prefix of the chapter like the label of a figure, and is the same in both languages. A small table that no sentence refers to needs no caption.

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

An `example` or `estimate` block gives its inputs and its formula, so that `phb` can compute the result:

```markdown
::: example ex:drop (A stone falls from a bridge)
A stone falls from rest through $h = \qty{20}{m}$, with $g = \const{g}$. It hits the water at
$$ v = \sqrt{2 g h} = \qty{19.8}{m/s}, $$
that is $v = \qty{71.3}{km/h}$, after $t = v / g = \qty{2.02}{s}$.
:::
```

- **An input** is a relation whose left side is one symbol and whose right side is a `\qty{value}{unit}`, a `\const{key}` or a bare number: $h = \qty{20}{m}$, or $\Delta t = \qty{2.5}{s}$ for a change. The value holds to the end of the block, or to the next input of the same symbol. The text can give the formula first and its inputs after it: a result before the first input of a symbol uses that input.
- **A result** is a relation with a formula and a printed value as its last side: $v = \sqrt{2 g h} = \qty{19.8}{m/s}$. `phb` computes it from the inputs of the block, the results before it and the constants of `constants.yaml`. A result whose left side is one symbol keeps its value in full precision for the next results. So round only at the end.
- **g has a default.** The symbol $g$ with no input in the block is `\const{g}`, 9.81 m/s^2. Give $g = \qty{1.62}{m/s^2}$ in the block for another value, as on the Moon.
- **A symbol with a mark** is an input of its own: $\dot{m} = \qty{2.0}{kg/s}$ gives a value to $\dot{m}$, not to $m$, and $\bar{v}$ is not $v$.
- **A vector in components**, as $\mathbf{v} = \qty{(3, 4)}{m/s}$, has no one value. A result that uses it is not checked. Give its magnitude as a number to check a result: $v = \sqrt{3.0^2 + 4.0^2}\ \mathrm{m/s} = \qty{5.0}{m/s}$.
- **In an example,** a value after `=`, `\approx` or `\simeq` is the computed one at the printed precision: the two differ by at most half of the last printed digit. A value after `\sim` is within a factor of 3.
- **In an estimate,** each printed value is within a factor of 3 of the computed one.
- **Significant digits.** The printed digits give the precision. An integer that ends in zeros has its zeros as places: 300 is 3 hundreds, so it agrees with 251 to 349. Write `\qty{3.00e2}{m}` for three digits.
- **Not a result.** A relation with the value 0 whose left side is not one symbol is a condition, as $F_N - m g = 0$. A relation whose left side is not one symbol and that has no `\qty`, as $\tan\theta = 2.941$ or $s^3 - 3s = 0$, is an equation for an unknown. `phb` does not check them.
- **The codes.** N001: `phb` cannot compute a printed result (a symbol has no value in the block, or the reader does not know the form). N002: a result of an example is not the computed one at the printed precision. N003: a result of an estimate is not within a factor of 3. A value in a unit of another dimension is a U003 of the units check, not an N code.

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

- **`\qty{value}{unit}`** writes a number with its unit: `\qty{9.81}{m/s^2}`. It works in the prose and in the mathematics. `phb` sets the space and the decimal mark of the language (a comma in Vietnamese). Write the value with a point in all languages.
  - The value: `9.81`, `-1.5e-3`, `6.02e23`, `6.02\times10^{23}`, `1.523\,69` (groups of digits), `9.807(3)` with the uncertainty in the last digits, or a bare power of ten, `10^4` or `10^{-3}`. A bare power of ten prints as $10^{4}$, with no $1\times$, and has one significant digit: write `\qty{10^4}{N/C}` for "about 10^4 N/C", and `\qty{1.0e4}{N/C}` for two digits.
  - The unit: SI symbols with SI prefixes. The prefix macros of siunitx also work, as `\qty{20}{\micro T}` (from `\quecto` to `\quetta`); phb writes them as the symbol, so `\micro T` prints as $\mu\mathrm{T}$. A space, `*`, `.` or `\cdot` multiplies; `/` divides by the unit or the bracket after it; an exponent is an integer or a fraction: `kg m^2 s^-2`, `N m`, `J/(kg K)`, `m^{1/2}`, `km/h`, `°`, `%`.
  - A pure number has an empty unit: `\qty{0.25}{}`.
  - A vector in components: `\qty{(3, -2)}{m}` writes $(3, -2)\ \mathrm{m}$, with a semicolon between the components in Vietnamese. `(3, 4)\ \mathrm{m/s}` and `(\qty{3}{m}, \qty{-2}{m})` also work. A vector has the dimension of its unit and no one value.
  - Write a number with its unit in a `\qty`, not as `$F_0 = 2000$ N`. The dimension check (U003, U004) does not read a unit word after the dollar. U008 reads it: in `$2000$ N` or `$2000\ \mathrm{N}$`, the 2000 has the unit N.
- **`\unit{unit}`** writes a unit with no number, in the LaTeX of the unit of `\qty`: `$\unit{1/s}$`, `$\unit{N}/(\unit{m/s})$` or `$\sqrt{2}\,\unit{rad/s}$`. The unit has the same form as the unit of `\qty`. It works in the prose and in the mathematics, and the units check reads it as one of the unit. `phb` writes it for the PDF, the EPUB and the site from physics3-agent v0.1.4 on. With an earlier `phb`, the PDF build and the site build stop at the first `\unit`.
- **`\const{key}`** writes a constant of `constants.yaml` by its key, with the value and the unit, in the prose and in the mathematics. The level of the volume gives the significant digits: 2 in an elementary volume, 3 in a middle volume, 4 in a high school volume, and all the digits with the uncertainty above. `\const[4]{G}` asks for 4 digits, and `\const[full]{G}` for all of them. A constant with `digits` in `constants.yaml` prints these digits at every level.
- **`g` and `g_n`.** `\const{g}` is the acceleration of free fall at the surface of the Earth, 9.81 m/s^2 at every level. Use it for a falling body or a weight. `\const{g_n}` is the standard acceleration of free fall, 9.80665 m/s^2 exactly. Use it only for the definition of a unit or a standard.
- **A number typed by hand that is the value of a known constant** is U008: write `\const{key}`. 9.81 right after the symbol g, as $g = 9.81$ or $g = \qty{9.81}{m/s^2}$, is a local value of g and passes. A number with a unit (in a `\qty`, before `\ \mathrm{unit}`, or before a unit word in the prose) is the value of a constant only when the constant has the dimension of that unit, and `phb` compares it in SI units: `\qty{1.0e5}{N/C}` is not the standard atmosphere, but `\qty{101.325}{kPa}` is. A number with no unit can be the value of any constant.
- **`quantities.yaml`** gives each symbol its name, in plain words with no formula, and its dimension in the seven base dimensions of ISO 80000. The units check uses it on each labelled display, each display and each inline relation. The shelf notation file (`notation/M.yaml` for M1) comes first: it gives the meaning of a symbol, and `quantities.yaml` gives the dimension of that meaning. The order is a meaning local to the chapter (`local: true`), then an entry of `quantities.yaml` whose home is the chapter, then a meaning of the whole shelf. An entry whose home is a chapter holds only in that chapter and in the chapter folders of its optional field `chapters`, as `chapters: [E1/04-potential, E1/05-capacitors]`. Give the field when the same symbol keeps its meaning over several chapters, as the radius $R$ of E1. With `global: true`, an entry of a chapter holds everywhere, as an entry of a volume. A letter with a number as index, as $a_0$, is a value of the quantity of the letter. A symbol with a mark, as $\dot{m}$, $\bar{v}$, $\hat{x}$, $\tilde{x}$ or $v'$, takes its own entry first: give `\dot m` the entry "mass rate", kg/s. With no entry of its own, it takes the entry of its letter, and a dot is a time derivative ($\dot{x}$ is a speed). $U'(x)$ and $U''(x)$ are the derivatives of $U$ by $x$, so their dimensions are those of $U/x$ and $U/x^2$. $\mathrm{d}V$ and $\mathrm{d}\tau$ can be an element of volume, and $\mathrm{d}A$ and $\mathrm{d}S$ an element of area, whatever the letter stands for: $\mathrm{d}q = \rho\,\mathrm{d}V$ passes in E1. A clash is a clash only inside one shelf.
- **The table of the quantities.** A back matter file (`99-back/`) can hold the table of the quantities of the volume. Write the block with nothing in it:

  ```markdown
  ::: quantities
  :::
  ```

  `phb` fills it from `quantities.yaml`, so that the table does not drift from the data. It gives one heading for each chapter ("Chapter 3: Title") and a table with the columns symbol, name, SI unit and dimension. An entry whose home is a chapter is in that chapter. An entry whose home is the volume or a prerequisite volume is in the first chapter whose formulas use it, when the symbol has only that entry there. In a chapter the entries keep the order of `quantities.yaml`. A block outside `99-back/`, with a title or attributes, or with text in it is S004. The translated file has the same block. Its names come from `i18n/<lang>/quantities.yaml`, a map from the English name to the translated name (`velocity: vận tốc`), else from the glossary, for the whole name or for each part between semicolons, else they stay in English in italics.
- **The symbols follow ISO 80000.** In M: $\mathbf{F}_f$, $F_{f,s}$, $F_{f,k}$ for friction ($f$ is the frequency), $F_T$ for a tension, $\Delta t$ for a time step, $p_\text{tot}$ for a total momentum, $v_\text{cm}$ for the velocity of the centre of mass, $L$ for an angular momentum and $l$ for a length.
- **The codes.** U001: an entry of `quantities.yaml` is not right. U002: a symbol is in neither `quantities.yaml` nor `constants.yaml` (add it, with its meaning in the notation of the shelf). U003: two sides or two terms have different dimensions. U004: the argument of a function, or an exponent, is not a pure number (the limits of an evaluation bracket, as $\left[-1/r\right]_{a}^{b}$, are not an exponent). U005: a `\qty` or a `\unit` does not parse, or has no braces. U006: an entry of `constants.yaml` is not right. U007: a `\const` names no constant, or its option is not a number of digits or `full`. U008: a number typed by hand is the value of a constant.
- **Warnings until v0.2.0.** U001 to U008 and N001 to N003 are warnings while the writers convert the text. They are faults from physics3-agent v0.2.0 on. U005 and U007 are faults now: phb cannot write such a `\qty`, `\unit` or `\const`, so it stays in the text and TeX stops on it.
- **An allowance.** When a check is wrong for a line, put `<!-- phb:allow U003 reason -->` on the line before it. The reason is required. It allows that code on the next line only, not in a whole block; for a display on several lines, put it before the line with the `$$`. Give more codes with commas: `<!-- phb:allow U003, U004 reason -->`. Use it, for example, for a polynomial whose coefficients have units that the sentence states. An allowance that allows nothing is an S004 warning. `phb check --allowed` lists the allowances.
- **A volume in natural units** has `units: natural` in `volume.yaml` and a table in its front matter to put the units back. It has no units check.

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
