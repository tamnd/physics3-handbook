# Physics 3.0: the plan

Physics 3.0 is a handbook of all of physics, from the first push and pull at school to the research of December 2026. It is written so that a learner can go the whole way with it, by themselves and with others who learn. It is the sibling of Math 3.0: Math 3.0 gives the mathematics, Physics 3.0 gives the physics, and the two link to each other. Every law in Physics 3.0 comes with the evidence for it: an experiment that the reader does at home, or real published data that the reader analyses, or both. Every number is checked, every derivation can be followed step by step, every figure is a program, and the mathematical steps are checked in Lean where Lean can check them.

The map has 181 volumes and about 71,600 pages of budget on 12 shelves: 25 school volumes from age 5 to 18, 37 undergraduate volumes, 51 graduate volumes and 68 research volumes. The list of all volumes is [roadmap/volumes.md](roadmap/volumes.md); the plan of each volume is in its shelf file.

## The files of this plan

| File | What it decides |
| --- | --- |
| [00-README.md](00-README.md) | This file: the project in short, the decisions that all other files follow, the first weeks |
| [01-research-2026.md](01-research-2026.md) | The facts the plan stands on: existing open texts and their gaps, curricula, physics education research, physics in Lean, data and constants, tools, the state of physics in December 2026, the PhySH taxonomy |
| [02-the-goal.md](02-the-goal.md) | The goal, the meaning of "all of physics", the levels of success, the non-goals, the signals that the plan is wrong |
| [roadmap/levels.md](roadmap/levels.md) | The reader, the six levels, the design for each level, what makes a volume good for self-study |
| [roadmap/README.md](roadmap/README.md) | Shelves, codes, the volume block, the rules for growing the map, the checks |
| [roadmap/volumes.md](roadmap/volumes.md) | The list of all 181 volumes, generated from `roadmap/tools/catalogue.py` |
| [roadmap/S-school.md](roadmap/S-school.md) to [roadmap/X-frontiers.md](roadmap/X-frontiers.md) | The 12 shelf files: the plan of each volume |
| [roadmap/paths.md](roadmap/paths.md) | Reading paths for 22 kinds of reader |
| [roadmap/coverage.md](roadmap/coverage.md) | The 18 disciplines of APS PhySH and the volumes that cover each |
| [roadmap/graph.md](roadmap/graph.md) | The graph of prerequisites, the concept homes, the edges to Math 3.0 |
| [roadmap/phases.md](roadmap/phases.md) | The order of writing, phase by phase |
| [40-the-chapter.md](40-the-chapter.md) | The chapter standard: the parts of a chapter, the voice, the forms of the text |
| [41-experiments.md](41-experiments.md) | Home labs, phone and microcontroller labs, real data labs, safety |
| [42-figures-and-code.md](42-figures-and-code.md) | Figures as programs, simulations in Go, the checks on both |
| [43-lean.md](43-lean.md) | Lean in a physics handbook: Mathlib, Physlib, units and dimensions, what is checked and what is not |
| [44-numbers-and-data.md](44-numbers-and-data.md) | Constants, units, significant figures, uncertainties, data sets and their licences |
| [45-architecture.md](45-architecture.md) | The repositories, the toolchain, the build, the servers |
| [46-site.md](46-site.md) | The website physics3.tamnd.com |
| [47-languages.md](47-languages.md) | English and Vietnamese, the glossary of physics terms |
| [48-quality.md](48-quality.md) | The checks, the second reading, the list of physics faults, the definition of done |
| [49-milestones.md](49-milestones.md) | The first milestones with their issues, ready to create |
| [50-risks.md](50-risks.md) | Risks and the response to each |
| [51-open-questions.md](51-open-questions.md) | The decisions that are still open, with a recommendation for each |
| [52-webassembly.md](52-webassembly.md) | The simulations in the page: WebAssembly from Go, one bundle for each volume, the gate in Node |
| [roadmap/tools/](roadmap/tools/catalogue.py) | The master catalogue (`catalogue.py`), the generator of the tables (`regen.py`) and the link fixer (`relink.py`) |

## The decisions

Each other file follows these. A change to one of them is a change to this file first.

**P1. Four repositories, copied from Math 3.0.** `tamnd/physics3-handbook` holds the content and nothing else: the text, the translations, the concept and quantity registries, the references, the program of each figure, the Go programs of the simulations, and the scripts that fetch the data sets. `tamnd/physics3-lean` holds the Lean source. `tamnd/physics3` holds the website. `tamnd/physics3-agent` holds the toolchain `phb`, a copy of `mhb` 0.2.32 of `tamnd/math3-agent` with the checks that physics needs (units, constants, data, safety). The author chose a copy on 2026-12-17, so that work on Physics 3.0 never changes Math 3.0 (45-architecture.md). A fix in one toolchain that the other needs is ported by hand in its own pull request. All repositories are public from the setup, as for Math 3.0.

**P2. The reader.** The reader is a self-learner who learns in company (roadmap/levels.md, "The reader"). The school shelf S takes a child with a parent, or an adult who starts again, from pushes and pulls to relativity and the cosmos. The university volumes start at the end of school and at the matching Math 3.0 volumes.

**P3. Shelves, levels and codes.** Twelve shelves: S, F, M, E, T, Q, R, C, H, A, B, X (roadmap/README.md, "Shelves"). The code of a volume is the shelf letter and a number. The level is an attribute: elementary, middle, high, undergraduate (with `year` 1 to 4), graduate, research. In text that mixes the projects, a physics code is `physics3:Q2` and a mathematics code is `math3:N4`.

**P4. Titles and files.** A title is the plain name of the subject ("Mechanics", "Superconductivity", "Black Holes"). The folder of a volume is `content/<code>-<slug>/`, as `content/M1-mechanics/`. The files of a release are `<code>-<slug>-<version>.pdf` and `.epub`. The series title is "Physics 3.0".

**P5. Math 3.0 is the mathematics.** Physics 3.0 does not teach mathematics that Math 3.0 teaches. A physics volume names its Math 3.0 prerequisites (`math3:`), links to the Math 3.0 home of each theorem it uses, and teaches the methods in the form that physicists use (F3, F4, F9, F10). The handbook pins a commit of `math3-handbook/roadmap.yaml`, and the check fails on a Math 3.0 code that does not exist there.

**P6. One concept, one home; one quantity, one symbol.** Each concept (a law, a quantity, a model, an effect, an experiment) has one home section. `concepts/<shelf>.yaml` lists them with their home and prerequisite concepts. `quantities.yaml` lists each physical quantity with its symbol, its SI unit and its dimension; a volume that uses another symbol says so in its table of symbols.

**P7. Every law with its evidence.** Each law, model and effect in the book is shown with the measurement that tests it: an experiment the reader does, or published data the reader analyses, with its source and licence. A theory volume names the experiments that test it (roadmap/README.md, rule 6; 41-experiments.md).

**P8. Every number is checked.** Constants come from `constants.yaml`, a copy of CODATA 2022 and the PDG with the source of each value. A number in the text is either a constant, a value computed by the build from constants and data, or a measured value with its source and uncertainty. The build recomputes each computed number and fails if the text differs (44-numbers-and-data.md).

**P9. Units and dimensions are checked.** Each displayed equation is checked for dimensions by `phb` from `quantities.yaml`, and each worked example is checked for units. Lean checks the dimensions of the main formulas where Physlib or our units library can state them (43-lean.md).

**P10. Lean where it helps, with an honest reason where it does not.** `physics3-lean` builds on Mathlib and Physlib (formerly PhysLean; github.com/leanprover-community/physlib). The mathematical steps of the main derivations, the statements that Physlib already has, and the dimensional checks are tied to the book. A statement that Lean cannot express yet has a written reason. The book never claims that Lean checked physics; it says which mathematical step Lean checked.

**P11. Figures are programs; simulations are Go.** Each figure is a program in `figs/<code>/`, with the `phb` figure pipeline of Math 3.0. Each simulation is a Go program in `sims/<code>/` with a test that checks it against a known result: a conserved quantity, an exact solution, or a published number. A figure that shows a simulation reads the output of the Go program (42-figures-and-code.md).

**P12. Real data, kept and cited.** Each data set has a fetch script, a checksum, a licence and a citation in `data/<code>/`. Small extracts (under 2 MB) are stored in the repository; large data sets are fetched by the script and cached on a server.

**P13. Plain English.** ASD-STE100 style: short sentences, one meaning for each word, the active voice. No em dash and no en dash. One paragraph is one line. No words of the banned list of Math 3.0. The rules hold for the book, the docs, the issues and the pull requests.

**P14. Budgets are checked.** Each volume has a page budget in the catalogue and each chapter a budget in its plan. `phb check` warns at 10 percent over and fails at 25 percent over.

**P15. Releases.** One milestone for each volume. Patch releases after pull requests, a minor release at the end of a milestone. v1.0.0 comes when the nine first-year volumes are read by a second reader. The hourly job of Math 3.0 builds and ships the PDF, the EPUB and the site when something changed.

**P16. Builds on the servers.** No build on the Mac: Go tests, Lean, the books and the figures run on server1 to server4, Lean on server3 or server4. The Mac edits and views.

**P17. The website.** The web edition is at physics3.tamnd.com, built by `phb site build` from the same source as the PDF and the EPUB, with the shelf landing page and the reader of Math 3.0. It is a Cloudflare Worker with static assets, as for Math 3.0. The author approved the Worker and the domain on 2026-12-17 (46-site.md).

**P18. English and Vietnamese from the start.** English is the source text. Each chapter is written in English and in Vietnamese in the same pull request, so that every release has both languages. A glossary of physics terms fixes one Vietnamese word for each term (47-languages.md).

**P19. Research is dated.** Each graduate and research volume has `state: YYYY-MM`, the month its survey of the literature was closed. The yearly review renews "Recent research"; a claim that later fails (a tension that goes away, a retracted result) is corrected in the next release with a note.

**P20. Safety first.** Each home experiment has a safety box. No experiment uses mains electricity, open high voltage, class 3 or 4 lasers, strong chemicals or ionizing sources beyond everyday ones (a smoke detector is not opened). School activities with heat or sharp tools carry the mark "with an adult" (41-experiments.md).

## The phases

| Phase | Releases | Content |
| --- | --- | --- |
| 0. Tools | v0.1.0 to v0.4.0 | The four repositories copied from Math 3.0 and the site shell live; the physics checks of `phb` (units, constants, examples, safety, roadmap); Lean, figures, the Go simulation harness and data; one sample chapter end to end in English and Vietnamese |
| 1. Pilot | v0.5.0, v0.6.0 | M1 Mechanics, then E1 Electricity and Magnetism; the website goes live with M1 |
| 2. First year | v0.7.0 to v0.10.0 | M2, F3, Q1, A1, F2, F1, B1 |
| 3. Review | v1.0.0 | A second reader for each of the nine first-year volumes; the first public release |
| 4. Year two | v1.x, then v2.0.0 | The 11 year 2 volumes |
| 5. Year three | v2.x, then v3.0.0 | The 9 year 3 volumes |
| 6. Year four | v3.x, then v4.0.0 | The 8 year 4 volumes |
| 7. Graduate | v4.x, then v5.0.0 | The 51 graduate volumes |
| 8. Research | v5.x, then v6.0.0 | The 68 research volumes, with shelf X |
| S. School track | beside phases 2 to 8 | High school first (S14 to S23), then middle, elementary, and the olympiad volumes S24, S25 |

roadmap/phases.md gives the order inside each phase, and 49-milestones.md the first milestones.

## The first weeks

1. Approve this plan, the repository names and the domain (51-open-questions.md, Q1 to Q3). Done on 2026-12-17.
2. Create the four repositories from the repositories of Math 3.0, with the labels and milestones of 49-milestones.md, and copy this plan, with the folder `roadmap/` and its tools, into `physics3-handbook/docs/plan/`.
3. Add the physics checks to `phb`, with `quantities.yaml`, `constants.yaml` and the units check (milestone v0.2.0).
4. Pin Physlib and Mathlib in physics3-lean on server3 and tie one derivation of M1 to the book (v0.3.0).
5. Write chapter 12 of M1 (Orbits) end to end: text, home lab, real data, Go simulation, figures, Lean box, Vietnamese (v0.4.0). Read it as a learner would, fix what is wrong, then start the pilot.
