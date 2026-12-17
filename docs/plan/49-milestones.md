# The first milestones

This file lists the first milestones of Physics 3.0 with their issues, ready to create on GitHub. It covers phase 0 (tools, v0.1.0 to v0.4.0) and phase 1 (the pilot, v0.5.0 and v0.6.0), and gives the outline of phase 2. The form is that of Math 3.0: each milestone has a goal, a table of issues with the repository, the labels and a "Done when" column, and a release line. The issue numbers are not fixed; the setup step creates the issues in the order of this file.

## How a milestone runs

1. Each milestone has a tracking issue in physics3-handbook with the label `kind/release`. Its body has one checklist line for each issue of the milestone, in all four repositories.
2. Each issue is closed by one or more pull requests. A pull request names its issue (`Closes #N`, or `Part of #N` for one of many), has the labels of its issue, and is in the milestone of its issue.
3. After a pull request is merged, the writer ticks its line in the tracking issue and writes a comment there: what changed, the checks that ran, the host and the commit.
4. A repository makes a patch release (`v0.x.y`) when a set of merged pull requests gives the reader or the writer something new, at most a few times a day. The release notes list the pull requests.
5. When all lines of the tracking issue are ticked, each repository with issues in the milestone makes the minor release `v0.x.0`, the milestone is closed, and the tracking issue is closed with a last comment that lists the releases.

## Labels

The same labels are in the four repositories.

| Group | Labels |
| --- | --- |
| Kind | `kind/chapter`, `kind/apparatus`, `kind/lab`, `kind/data`, `kind/sim`, `kind/figure`, `kind/lean`, `kind/tool`, `kind/web`, `kind/translation`, `kind/fix`, `kind/docs`, `kind/plan`, `kind/ci`, `kind/release` |
| Language | `lang/vi` |
| Volume | `vol/M1`, `vol/E1`, more as volumes start |
| Shelf | `shelf/S`, `shelf/F`, `shelf/M`, `shelf/E`, `shelf/T`, `shelf/Q`, `shelf/R`, `shelf/C`, `shelf/H`, `shelf/A`, `shelf/B`, `shelf/X` |
| State | `doubt` (a question about the physics or the mathematics), `safety` (a question about the safety of an experiment), `blocked`, `review` (needs a second reading) |

## Milestone v0.1.0 Repositories and site shell

**Goal:** the four repositories exist as copies of those of Math 3.0, with their CI green, and the site shell of Physics 3.0 is live at https://physics3.tamnd.com in English and Vietnamese.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.1.0 Repositories and site shell | physics3-handbook | `kind/release` | All lines ticked; the four releases v0.1.0 made |
| The plan in docs/plan | physics3-handbook | `kind/plan` | This plan with `roadmap/` and its tools is in `docs/plan/`; `catalogue.py check`, `coverage` and `regen.py --check` pass in CI; `roadmap.yaml` is generated from the catalogue |
| Repository files and CI | physics3-handbook | `kind/ci` | README, licences, CONTRIBUTING, SECURITY, CHANGELOG, EDITION, templates of issues and pull requests, Dependabot; CI runs the roadmap checks, the dash check and `phb check` |
| Writer docs for physics | physics3-handbook | `kind/docs` | `docs/writing.md`, `docs/content-format.md`, `docs/quality.md`, `docs/languages.md` and `docs/lean.md` of Math 3.0, rewritten for physics |
| Registries and languages | physics3-handbook | `kind/plan`, `lang/vi` | `content/series.yaml`, `concepts/<shelf>.yaml` for the 12 shelves, `refs/`, `style/banned.yaml`, `i18n/languages.yaml` with Vietnamese active, and the first entries of the Vietnamese glossary of physics terms |
| phb: the copy of mhb | physics3-agent | `kind/tool` | `mhb` 0.2.32 copied as `phb`: the package, the command, the variables and the docs carry the new name; all tests pass on a server; `phb check` passes on physics3-handbook |
| CI and releases of phb | physics3-agent | `kind/ci` | CI with ruff and pytest on each pull request; pinned actions; Dependabot |
| Site tools for Physics 3.0 | physics3-agent | `kind/web` | `phb site` builds and deploys the site of Physics 3.0: the domain, the Worker, the colours and pictures of the 12 physics shelves, the env file |
| physics3-lean skeleton | physics3-lean | `kind/lean` | Mathlib and Physlib pinned on the toolchain of math3-lean; `Physics3Core` with the attribute book; bookexport, checkaxioms and checkimports; `lake build` passes on server3 |
| CI of physics3-lean | physics3-lean | `kind/ci` | CI with the Mathlib cache; the same steps as `scripts/ci.sh` |
| The site shell for Physics 3.0 | physics3 | `kind/web` | Home page as a bookshelf of the 12 shelves, the map, the about page and the 404 page, in English and Vietnamese, with the style of Math 3.0 and the colours of physics |
| The Worker and the first deploy | physics3 | `kind/web` | `wrangler.jsonc` for the Worker `physics3`; the shell deployed to https://physics3.tamnd.com; every page checked in a browser in light and dark, on a phone and a desktop width |

**Release v0.1.0:** each of the four repositories.

## Milestone v0.2.0 Physics checks in phb

**Goal:** `phb` builds a small test volume with every physics block kind, in English and Vietnamese, and runs the units, constants, examples, safety and roadmap checks.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.2.0 Physics checks in phb | physics3-handbook | `kind/release` | All lines ticked |
| Physics block kinds | physics3-agent | `kind/tool`, `lang/vi` | law, model, derivation, experiment, lab, simulation, estimate, misconception, safety and state parse, number and render in the PDF, the EPUB and the web; strings in English and Vietnamese |
| quantities.yaml and the units check | physics3-agent, physics3-handbook | `kind/tool`, `kind/data` | Schema; the algebra of the seven base dimensions; each displayed equation of Z0 checked; failing tests for a wrong equation and for exp of a length; the quantities of M1 in physics3-handbook |
| constants.yaml and \const{} | physics3-agent, physics3-handbook | `kind/tool`, `kind/data` | The SI defining constants and the CODATA 2022 values with sources; `\const{}` expands by level; a constant typed by hand fails; the decimal mark of each language |
| Computed examples and estimates | physics3-agent | `kind/tool` | An example block with inputs and a formula is computed; a wrong printed result fails; estimates within a factor of 3 |
| Safety check | physics3-agent | `kind/tool` | An experiment without a safety block fails; school experiments with heat or tools need "with an adult"; the list of things not allowed |
| phb roadmap check | physics3-agent | `kind/tool`, `kind/plan` | The port of `catalogue.py check`, `coverage` and `regen.py --check`; the same output on the plan files |
| The test volume Z0 | physics3-agent | `kind/tool`, `lang/vi` | Two short chapters with every block kind, in English and Vietnamese, build to a PDF, an EPUB and web pages on a server |

**Release v0.2.0:** physics3-agent and physics3-handbook.

## Milestone v0.3.0 Lean, figures, simulations and data

**Goal:** each of the four kinds of evidence and check works end to end on one small example.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.3.0 Lean, figures, simulations and data | physics3-handbook | `kind/release` | All lines ticked |
| First Lean box | physics3-lean | `kind/lean`, `vol/M1` | The solution of the harmonic oscillator equation, tied to the Physlib statement where it has one, with the units of the formula; `book.json` exported |
| Lean ties of physics | physics3-agent | `kind/tool`, `kind/lean` | The rules L001 to L006 read the `book.json` of physics3-lean; the levels of the physics roadmap |
| Go simulation harness | physics3-handbook | `kind/sim` | The `sims/` Go module; `orbit` (velocity Verlet) with its tests: energy and angular momentum to 1 part in 10⁸ over 1000 orbits; `go test` on a server; output read by a figure program |
| WebAssembly build | physics3-agent, physics3-handbook | `kind/sim`, `kind/web` | `orbit` runs in a page with sliders, with a still image when JavaScript is off |
| Data folders | physics3-agent, physics3-handbook | `kind/data`, `kind/tool` | `data/M1/horizons-mars/` with fetch script, checksums, licence, citation and extract; `phb check` fails on a folder without a licence |
| Figures for physics | physics3-handbook | `kind/figure` | Figure programs in `figs/M1/` with the cache; a free-body diagram, a plot of data with a fit, a plot of simulation output; labels in English and Vietnamese |

**Release v0.3.0:** physics3-agent, physics3-lean and physics3-handbook.

## Milestone v0.4.0 Sample chapter end to end

**Goal:** chapter 12 of M1 (Orbits) is written in full in English and Vietnamese and goes through every step of the pipeline, so that the pilot starts on a tested path. The chapter has the parts of 40-the-chapter.md, the home lab and the data lab of the plan of M1, the `orbit` simulation, the Lean box, and the problems.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.4.0 Sample chapter | physics3-handbook | `kind/release` | All lines ticked |
| M1 chapter 12 text | physics3-handbook | `kind/chapter`, `vol/M1`, `lang/vi` | The definition of done of 48-quality.md, chapter list, in English and Vietnamese |
| M1 chapter 12 data lab | physics3-handbook | `kind/data`, `vol/M1` | The orbit of Mars from JPL Horizons, fitted to an ellipse, with the uncertainty |
| M1 chapter 12 Lean | physics3-lean | `kind/lean`, `vol/M1` | The Lean boxes of the chapter, tied in `book.json` |
| The chapter on the web | physics3 | `kind/web` | The chapter pages in both languages with the simulation, deployed to physics3.tamnd.com and checked in a browser |
| Read as a learner | physics3-handbook | `review` | A reader at the level of M1 works through the chapter; each place they stop is fixed |

**Release v0.4.0:** the PDF, the EPUB and the web edition of the sample chapter, in English and Vietnamese.

## Milestone v0.5.0 M1 Mechanics

**Goal:** the first volume, in English and Vietnamese. 13 chapters in four parts, as in the plan of M1 in roadmap/M-mechanics.md, with 9 home labs, 6 data sets and 6 simulations.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.5.0 M1 Mechanics | physics3-handbook | `kind/release`, `vol/M1` | A checklist line for each chapter, each lab, each data set and each simulation of the plan; the definition of done of a volume |
| M1 chapter N (one issue for each chapter) | physics3-handbook | `kind/chapter`, `vol/M1`, `lang/vi` | The definition of done of a chapter, in English and Vietnamese |
| Lean partner: M1 | physics3-lean | `kind/lean`, `vol/M1` | The Lean boxes of the plan, with the contribution target (the conic orbit from the Binet equation) |
| Kit list and safety review of M1 | physics3-handbook | `kind/lab`, `safety`, `vol/M1` | Every lab done once with the listed kit; photos or data in the pull requests |
| M1 on the web | physics3 | `kind/web`, `vol/M1` | The volume in both languages on the site, with its PDF and EPUB |

**Release v0.5.0:** M1 in English and Vietnamese: PDF, EPUB and web.

## Milestone v0.6.0 E1 Electricity and Magnetism

**Goal:** the second pilot volume, the plan of E1 in roadmap/E-electromagnetism.md, in English and Vietnamese. It tests the pipeline on fields (vector field figures, the units of ε₀ and μ₀) and on labs with a microcontroller kit.

| Issue | Repository | Labels | Done when |
| --- | --- | --- | --- |
| Tracking: v0.6.0 E1 Electricity and Magnetism | physics3-handbook | `kind/release`, `vol/E1` | A checklist line for each chapter, lab, data set and simulation |
| Lean partner: E1 | physics3-lean | `kind/lean`, `vol/E1` | The Lean boxes of the plan; the written reasons for the integral forms that Mathlib cannot state yet |
| Maker kit and safety review | physics3-handbook | `kind/lab`, `safety`, `vol/E1` | The kit of 41-experiments.md bought once and each lab done; battery power only |
| Field figures | physics3-handbook | `kind/figure`, `vol/E1` | Field lines and equipotentials from programs, checked against the exact field of a dipole |

**Release v0.6.0:** E1 in English and Vietnamese.

## Phase 2 outline

| Release | Volume | Note |
| --- | --- | --- |
| v0.7.0 | M2 Oscillations and Waves | Sound and phone labs |
| v0.8.0 | F3 Mathematical Methods for Physics I | Links to Math 3.0 more than any other volume |
| v0.9.0 | Q1 Modern Physics | The first spectra and the photoelectric data |
| v0.10.0 | A1 Astronomy, F2 Measurement and Uncertainty, F1 Estimation, Scaling and Dimensional Analysis, B1 Physics of Everyday Things | Four releases or one, by the pace of phase 1 |
| v1.0.0 | Review | A second reader for each of the nine first-year volumes; the first stable release |

The school track starts in phase 2 with S14 Motion and Newton's Laws, which shares labs and simulations with M1. roadmap/phases.md gives the full order.
