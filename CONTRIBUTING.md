# Contributing to Physics 3.0

Thank you for helping. The repository is public, and the smallest contribution counts: an issue that points out a wrong sign, a wrong unit or an unclear sentence helps every later reader. This file gives the rules in short. The full rules are in `docs/writing.md` (the writing standard), `docs/content-format.md` (the source format), `docs/quality.md` (the checks and the review), `docs/languages.md` (English and Vietnamese), `docs/figures.md` (the figure programs and the physics helpers) and `docs/lean.md` (the ties to Lean). The plan behind them is in `docs/plan/`.

## The writing rules in short

### The voice

- Write plain English in the style of ASD-STE100: short sentences (at most 20 words in an instruction, at most 25 in a description), one idea in each sentence, one meaning for each word, and the active voice.
- The reader is "you" and the author is "we". Never write "the reader" in the text.
- Physics words keep their physics meaning: "force", "energy", "work", "power", "heat", "pressure", "weight" and "mass" are never used in an everyday sense.
- Say what is measured and what is inferred. State the limits of every model.
- No hype and no false ease: no "beautiful", "elegant", "mysterious", "clearly", "obviously", "simply". If a step is short, show it. If it is long, say so and do it.
- No em dash and no en dash. A range uses "to": "pages 3 to 7". A pause uses a comma, a colon, a full stop or brackets.
- One paragraph is one line in the source. No line break inside a paragraph and no page breaks.
- No words from the banned list in `style/banned.yaml`. `phb check` fails on them.
- No idioms and no word play, so that the text translates well.

### Numbers and units

- Every number has a unit or is marked as a pure number. SI units throughout, with the conversion at first use of any other unit.
- No constant typed by hand: write `\const{G}`, and `phb` takes the value from `constants.yaml`.
- Each displayed equation of a law, a model or a result has a label, and `phb` checks its dimensions from `quantities.yaml`.
- A result has the significant figures that its inputs allow, and from the undergraduate level on, its uncertainty.

### The chapter

Each chapter has the same parts, in this order: the opening (a phenomenon or a puzzle that ends with the question of the chapter), the goals, "Are you ready?", a prediction, the sections, the lab, the simulation, the misconceptions, the summary with the table of symbols, the problems, "Talk about it" and the notes. A section builds one idea: what we see, a model, the mathematics of the model, a worked example with numbers and units, the test of the model against data, and the limits of the model.

### Evidence, labs and safety

- Every law comes with its evidence: a lab that you do, or published data that you analyse, with its source and licence.
- Each home lab has a safety box. No mains electricity, no open high voltage, no laser above class 2, no strong chemicals, no radioactive sources beyond those sold for school use. School activities with heat, sharp tools, small parts or water near electricity carry the mark "with an adult".
- A question about the safety of a lab gets an issue with the label `safety` on the day you find it.

### Problems

Each chapter has at least 15 problems on the ladder ★ to ★★★, of five kinds: estimation, derivation, computation, data and context-rich. Each problem has an answer, ★ and ★★ problems have full solutions, and ★★★ problems have hints.

### Concepts, quantities and figures

Each concept has one home: the section that defines it, with the term in bold. Other places recall it with a concept reference, as `[[momentum]]`. Each quantity has one symbol, from `quantities.yaml`. Each figure is a small program in `figs/<code>/`, each simulation a Go program with a test in `sims/<code>/`, and each data set a folder in `data/<code>/` with its fetch script, checksums, licence and citation.

## The workflow of a pull request

1. Open an issue first for a new chapter that needs discussion, for a doubt about the physics, or for a question about safety. A doubt (a sign, an assumption, a value that differs between sources) gets an issue with the label `doubt` on the day you find it.
2. Make a branch from `main`, named `<kind>/<code>-<slug>`, as `chapter/M1-orbits` or `fix/M1-energy-sign`.
3. Write one chapter for each pull request, in English and in Vietnamese. When a chapter has Lean boxes, its Lean part goes into a pull request of tamnd/physics3-lean with the same chapter in its title. The Lean pull request merges first, and the handbook pull request moves the pin in `EDITION`.
4. Run the checks (below) and fill in the pull request template: the changes, the checks with the host and the commit, the measures and the doubts.
5. Give the pull request a short, plain title, as "M1 Chapter 12: Orbits", the labels that fit (`kind/...`, `vol/...`, `shelf/...`, `lang/vi`) and the milestone of the volume.
6. A second reader reviews the chapter against the checklist of `docs/quality.md`, and does at least one of its labs.
7. The pull request is merged with a squash merge, and the branch is deleted.

A pull request that changes a released label, a concept home, a quantity symbol or a volume code says "Breaking:" in its body and adds a line to `CHANGELOG.md`.

## The checks

Install `phb` from tamnd/physics3-agent at the release that `EDITION` names (see `README.md`), then run in the root of the repository:

```sh
phb check
phb build --all --draft
```

`phb check` must report 0 faults. `scripts/ci.sh` does all of it in one go: it installs `phb` at the tag in `EDITION` with `uv`, checks the roadmap and `roadmap.yaml`, checks that no em or en dash slipped in, runs gofmt, go vet and go test on the Go modules `sims/` (the simulations) and `examples/` (the code of the worked examples), with Go from `sims/go.mod`, and runs `phb check`; add `--build` for the draft build. To test against a local checkout of physics3-agent, run `PHB_SRC=../physics3-agent scripts/ci.sh`. CI runs the same script, and a pull request without the result of the checks is not merged.

You do not need Lean to check the handbook: `phb check` reads the copy of the Lean export in `lean/book.json`.

## Licenses of contributions

By opening a pull request, you agree that your text and figures are published under CC BY-NC-SA 4.0 (`LICENSE`), and your figure programs, simulations, code examples and scripts under the MIT license (`LICENSE-CODE`).
