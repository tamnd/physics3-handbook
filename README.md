# Physics 3.0

Physics 3.0 is a handbook of physics that starts with pushes and pulls at school and goes as far as current research. Every law comes with its evidence: an experiment that you do at home, or real published data that you analyse. Every number is checked by the build, every derivation can be followed step by step, and the mathematical steps are checked by the Lean proof assistant where Lean can state them. The handbook is written in English and Vietnamese from the start.

Physics 3.0 is the sibling of Math 3.0 (https://math3.tamnd.com). Math 3.0 gives the mathematics and Physics 3.0 gives the physics. A physics volume names the Math 3.0 volumes that it needs, and does not teach their mathematics again.

This repository holds the content: the text of each volume in English and Vietnamese, the registries of concepts and quantities, the references, the program behind each figure, the Go simulations, the data scripts and the plan. The tools that check and build the books live in tamnd/physics3-agent.

## Who it is for

The handbook is written for self-learners. Each volume is complete enough to learn from by yourself: whatever a volume uses is either in it or in a volume it names as a prerequisite. You read it from start to end, with a phenomenon before each new idea, a prediction to make before the answer, worked examples with numbers and units, labs that you do with a phone or cheap parts, and problems that climb from a few minutes of work to a hard project.

Learning goes further when it is shared, and the books are written for that too. Each chapter ends with "Talk about it": questions to discuss with a friend or a study group, and one thing to show someone, such as a measurement, a plot or a demonstration.

Start with the school shelf and you learn school physics as one connected story, from pushes and pulls to relativity and the cosmos. The first year volumes give the core of a physics degree. Past that, the handbook leads into graduate study and then to open questions, and every volume keeps a clear path back to the first year.

## Shelves and levels

The handbook is split into shelves by subject. A volume has a code: the letter of its shelf and a number, as `M1`. In text that mixes the two projects, a physics code is `physics3:M1` and a mathematics code is `math3:N1`.

| Letter | Shelf | Subject |
| --- | --- | --- |
| S | School physics | The physics of school as one sequence, from pushes and pulls to relativity, with olympiad physics |
| F | Foundations and methods | Estimation, measurement and uncertainty, mathematical and computational methods, data, history |
| M | Mechanics and dynamics | Mechanics, oscillations, analytical mechanics, chaos, fluids, acoustics, elasticity, turbulence |
| E | Electromagnetism, optics and plasma | Electricity and magnetism, electronics, optics, electrodynamics, photonics, plasma, beams |
| T | Thermal and statistical physics | Thermodynamics, statistical mechanics, phase transitions, nonequilibrium, complex systems |
| Q | Quantum physics and quantum information | Modern physics, quantum mechanics, atoms, quantum optics, quantum information and technology |
| R | Relativity and gravitation | Special and general relativity, black holes, gravitational waves, tests of gravity |
| C | Condensed matter and materials | Solid state, many-body theory, soft matter, magnetism, superconductivity, quantum materials |
| H | Nuclear, particle and field theory | Nuclear and particle physics, quantum field theory, the Standard Model and beyond, strings |
| A | Astrophysics and cosmology | Astronomy, stars, galaxies, cosmology, compact objects, planets |
| B | Physics of life, Earth and technology | Everyday physics, energy, biophysics, geophysics, climate, medical physics, computing |
| X | Frontiers | Research programs that join two or more shelves |

Each volume also has a level, which says who the reader is at the start. The levels are those of Math 3.0, so that you can read the two series side by side.

| Level | Reader | Pages of a volume |
| --- | --- | --- |
| elementary | School years 1 to 5, with an adult at first | 120 to 200 |
| middle | School years 6 to 8 | 200 to 280 |
| high | School years 9 to 12 | 250 to 400 |
| undergraduate | University years 1 to 4 | 300 to 500 |
| graduate | Master's and the first years of a PhD | 350 to 550 |
| research | A PhD student or a researcher who enters a field | 300 to 500 |

The roadmap lists all 181 planned volumes with their prerequisites: see `roadmap.yaml` and `docs/roadmap.md`.

## The first volumes

The first volumes are the core of a first year of university physics. Mechanics comes first, as the pilot, and its chapter 12 (Orbits) is the sample chapter that tests the whole pipeline.

| Code | Title | Prerequisites | Math 3.0 | Budget | State |
| --- | --- | --- | --- | --- | --- |
| M1 | Mechanics | school physics | N1 | 480 pages | planned |
| E1 | Electricity and Magnetism | M1 | N2 | 460 pages | planned |
| M2 | Oscillations and Waves | M1 | A1 | 360 pages | planned |
| F3 | Mathematical Methods for Physics I | school physics | N1, A1 | 450 pages | planned |
| Q1 | Modern Physics | M2, E1 | | 380 pages | planned |
| A1 | Astronomy | M1 | N1 | 400 pages | planned |
| F2 | Measurement and Uncertainty | school physics | P1 | 300 pages | planned |
| F1 | Estimation, Scaling and Dimensional Analysis | school physics | A1 | 260 pages | planned |
| B1 | Physics of Everyday Things | M1 | | 300 pages | planned |

## The four repositories

| Repository | What it holds |
| --- | --- |
| tamnd/physics3-handbook | This repository: the content only |
| tamnd/physics3-agent | All the tools: the builder `phb`, the figure package, the LaTeX, EPUB and web templates, and the checks of units, constants, data and safety |
| tamnd/physics3-lean | The formal source in Lean 4, on Mathlib and Physlib, with one Lean declaration for each formal statement of the book |
| tamnd/physics3 | The website at https://physics3.tamnd.com, generated from the same source as the PDF and the EPUB |

All four repositories are public, and issues are open in each of them. If you find an error, an unsafe step in a lab, or a sentence you had to read three times, please open an issue here; questions about the tools go to physics3-agent and questions about the Lean code to physics3-lean.

The file `EDITION` pins one release of physics3-agent, one commit of physics3-lean, and one commit of math3-handbook, so that each release of the books can be built again exactly. The handbook keeps a copy of the Lean export `book.json` in `lean/`, so you do not need Lean to check or build the books.

## Check and build

The builder `phb` comes from tamnd/physics3-agent. Run the release that `agent_version` of `EDITION` names, with Python 3.14 and `uv`. `uvx` keeps one environment for each release, so two checkouts with different pins on one computer do not change the phb of each other, as `uv tool install --force` does:

```sh
phb() { uvx -q --python 3.14 --from "git+https://github.com/tamnd/physics3-agent@$(sed -n 's/^agent_version: *\([^ #]*\).*/\1/p' "$(git rev-parse --show-toplevel)/EDITION")" phb "$@"; }
```

Then, in the root of a checkout of this repository:

```sh
phb check                  # all checks: structure, labels, concepts, style, budgets, Lean ties
phb build M1               # the PDF and the EPUB of one volume
phb build --all --draft    # a draft of every volume
```

The PDF needs Tectonic and the web pages need pandoc. `scripts/ci.sh` runs the same steps that the CI runs, with the checks of the roadmap.

## Repository layout

| Path | What it holds |
| --- | --- |
| `content/` | `series.yaml` and one folder for each volume, as `content/M1-mechanics/` |
| `i18n/` | The languages, the Vietnamese text and the glossary of physics terms |
| `figs/<code>/` | One small program for each figure |
| `sims/<code>/` | The Go simulations, each with a test |
| `data/<code>/` | The fetch script, checksums, licence, citation and extract of each data set |
| `examples/<code>/` | Code that the text prints as listings, with tests |
| `concepts/` | The concept registry: one home for each concept |
| `refs/` | One file for each work cited |
| `style/` | The banned list of the writing standard |
| `roadmap.yaml` | The catalogue of all volumes |
| `docs/` | The docs for writers and the plan |

## Write for Physics 3.0

Read `CONTRIBUTING.md` first. It has the writing rules in short, the steps of a pull request and the checks, and it points to the full rules in `docs/`.

## Licenses

The text of the handbook is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license (CC BY-NC-SA 4.0): see `LICENSE`. The figure programs in `figs/`, the simulations in `sims/`, the code examples in `examples/` and the scripts are licensed under the MIT license: see `LICENSE-CODE`.

Copyright 2026 Duc-Tam Nguyen.
