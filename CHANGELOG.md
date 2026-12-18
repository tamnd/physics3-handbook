# Changelog

All notable changes to the handbook are recorded in this file. The versions follow the releases of the handbook: a patch release `v0.x.y` after some pull requests, a minor release `v0.x.0` at the end of a milestone. A change to a released label, a concept home, a quantity symbol or a volume code is marked "Breaking:".

## Unreleased

### Added

- The plan of Physics 3.0 in `docs/plan/`, with the roadmap shelf files and the tools `catalogue.py`, `regen.py` and `relink.py` (#1).
- `roadmap.yaml`, the catalogue of the 181 volumes of the roadmap, with `tools/roadmap_export.py` that exports and checks it, and `docs/roadmap.md` that explains it (#1).
- The repository files: README, CONTRIBUTING, SECURITY, this changelog, the templates for pull requests and issues (chapter, doubt, fix, safety), and Dependabot for the GitHub Actions (#2).
- `EDITION` with the pins of physics3-agent v0.0.1, Mathlib v4.36.0, Lean `leanprover/lean4:v4.36.0` and the commit of math3-handbook whose `roadmap.yaml` the Math 3.0 codes are checked against. The pins of physics3-lean and Physlib wait for the first release of physics3-lean (#2).
- `scripts/ci.sh`, which runs the checks of the roadmap and the dash check, and `phb check` when the switch `PHB_CHECK` is on, and the workflow `.github/workflows/ci.yml` that runs it (#2).
- The docs for writers: `docs/writing.md`, `docs/content-format.md`, `docs/quality.md`, `docs/languages.md` and `docs/lean.md`, from those of Math 3.0 with the rules for units, constants, labs, safety, data and simulations (#3).
- The figure bar for each level in `docs/plan/roadmap/levels.md` and `docs/writing.md`: at least one figure on every page up to the undergraduate level, and figure rules for every level (#3).
- The registries: `content/series.yaml` with the 181 volumes and their slugs, generated and checked by `tools/roadmap_export.py`; `concepts/<shelf>.yaml` with the first core concepts of the 12 shelves; `refs/` with the main sources of M1; `style/banned.yaml` from Math 3.0 with the physics groups; `i18n/languages.yaml` with English and Vietnamese; and `i18n/vi/glossary.yaml` with the Vietnamese terms of mechanics, of M1 chapter 12 Orbits and of the registered concepts (#4).
- The phb step of CI is on: `scripts/ci.sh` installs physics3-agent v0.0.1 and runs `phb check`. `EDITION` pins physics3-lean v0.0.1 (commit 3198479), Physlib 7d98388 (tag v4.36.0) and Mathlib v4.36.0 (#2).
- `constants.yaml`, with the seven defining constants of the SI, the CODATA 2022 values from the NIST table, two adopted values and the nominal values of the IAU, each with its source and version; and `quantities.yaml`, with the first quantities of M1, each with its dimension, SI unit and home. The header of each file gives its fields (tamnd/physics3-agent#5, tamnd/physics3-agent#6).
- `lean/book.json`, the asset `book.json` of physics3-lean v0.0.2, with the 16 ties of M1: the harmonic oscillator of chapter 4 and Kepler's laws of chapter 12. `EDITION` pins physics3-lean v0.0.2 (commit 0b429e6).
- `lean/book.json` from physics3-lean v0.0.3, with 39 ties of M1: the new ties of chapters 1, 2, 3, 5 and 6 (constant acceleration, the projectile, the laws of Newton, momentum and energy) and the ties of v0.0.2. `EDITION` pins physics3-lean v0.0.3 (commit 952e766).
- `docs/figures.md`, the guide to the figure programs and the physics helpers of `phb.figlib.physics` (physics3-agent), with an example and a picture of each helper; the samples in `figs/Z0/`, six of them with Vietnamese labels from sidecars in `i18n/vi/figs/Z0/` (#8).
- `sims/`, the Go module `github.com/tamnd/physics3-handbook/sims` of the simulations, one folder for each simulation with its program, its test and a README. The first simulation is `sims/M1/orbit`, the two-body problem by velocity Verlet: its test keeps the energy and the angular momentum to 1 part in 10^8 over 1000 orbits, and its CSV and JSON output is drawn in `figs/Z0/z0-orbit-drift.py`. `scripts/ci.sh` runs gofmt, go vet and go test on `sims/` (`--no-go` skips them), and CI installs Go from `sims/go.mod` (#7).
- The Go step of `scripts/ci.sh` checks `examples/` (the code of the worked examples) as well as `sims/`: gofmt, go vet and go test in each module.

### Changed

- `EDITION` pins physics3-agent v0.1.1: the books have the rust accent of the site, the EPUB passes epubcheck, the units and the computed examples are checked, and `phb release --remote` builds the books on a server.
