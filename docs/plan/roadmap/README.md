# The roadmap

This folder is the map of Physics 3.0: every volume that the handbook needs, from pushes and pulls at school to the research of December 2026. Each volume is one block of data plus a short plan, so that a script can build the full list, check the graph of prerequisites, and check that the research volumes cover every discipline of physics. A new volume is one new block. The rules are those of the Math 3.0 roadmap (`math3-handbook/docs/plan/roadmap/README.md`), with the changes that physics needs: the field `math3` for the mathematics, the field `physh` for the disciplines, and the rule that the experiment comes with the theory.

The map has 181 volumes and 71,640 pages of budget: 7 elementary, 6 middle, 12 high, 37 undergraduate, 51 graduate and 68 research volumes (volumes.md).

## The files

| File | What it holds |
| --- | --- |
| [README.md](README.md) | This file: shelves, codes, the volume block, the rules for growing the map, the checks |
| [levels.md](levels.md) | The reader and the six levels, from elementary school to research: the voice, the size, the hands-on work, the Lean target and the design of a volume at each level |
| [volumes.md](volumes.md) | The clean list of all 181 volumes, by level, generated from the catalogue |
| [S-school.md](S-school.md) | Shelf S: school physics, elementary to high school, with the olympiad volumes |
| [F-foundations.md](F-foundations.md) | Shelf F: estimation, measurement, mathematical and computational methods, data, history, philosophy, research practice |
| [M-mechanics.md](M-mechanics.md) | Shelf M: mechanics, oscillations, analytical mechanics, chaos, fluids, acoustics, continua, turbulence |
| [E-electromagnetism.md](E-electromagnetism.md) | Shelf E: electricity and magnetism, electronics, optics, electrodynamics, photonics, plasma, beams |
| [T-thermal-statistical.md](T-thermal-statistical.md) | Shelf T: thermodynamics, statistical mechanics, phase transitions, nonequilibrium, complex systems |
| [Q-quantum.md](Q-quantum.md) | Shelf Q: modern physics, quantum mechanics, atoms and molecules, quantum optics, quantum information and technology |
| [R-relativity.md](R-relativity.md) | Shelf R: special and general relativity, black holes, gravitational waves, tests of gravity |
| [C-condensed-matter.md](C-condensed-matter.md) | Shelf C: solid state, many-body theory, soft matter, magnetism, superconductivity, topology, quantum materials |
| [H-nuclear-particle.md](H-nuclear-particle.md) | Shelf H: nuclear and particle physics, quantum field theory, the Standard Model and beyond, strings |
| [A-astrophysics.md](A-astrophysics.md) | Shelf A: astronomy, stars, galaxies, cosmology, compact objects, planets |
| [B-life-earth-technology.md](B-life-earth-technology.md) | Shelf B: everyday physics, energy, biophysics, geophysics, climate, medical physics, chemical physics, computing |
| [X-frontiers.md](X-frontiers.md) | Shelf X: research programs that join two or more shelves |
| [paths.md](paths.md) | Reading paths: the school path, the undergraduate core, and paths to each research field |
| [coverage.md](coverage.md) | The disciplines of physics (APS PhySH) and the volumes that cover each one |
| [graph.md](graph.md) | The graph of prerequisites, the homes of shared concepts, the edges to Math 3.0 |
| [phases.md](phases.md) | The order of writing |
| [tools/catalogue.py](tools/catalogue.py) | The master catalogue: one line per volume, with the prototype of `phb roadmap check` and the generators of the tables |
| [tools/regen.py](tools/regen.py) | Rewrites `volumes.md` and the generated blocks of the other files from the catalogue; `--check` fails if one is stale |

## Shelves

| Shelf | Letter | Subject | Levels | Volumes |
| --- | --- | --- | --- | --- |
| School physics | S | Science and physics of school as one sequence: forces, light, sound, heat, magnets, the sky, measurement, energy, waves, circuits, fields, quanta, the cosmos, experiments, olympiad physics | elementary, middle, high | 25 |
| Foundations and methods | F | Estimation, measurement and uncertainty, mathematical methods, computation, data analysis, experiment, machine learning, history, philosophy, research practice | undergraduate to research | 17 |
| Mechanics and dynamics | M | Newtonian, analytical and Hamiltonian mechanics, oscillations, chaos, fluids, acoustics, elasticity, celestial mechanics, solitons, turbulence, patterns | undergraduate to research | 13 |
| Electromagnetism, optics and plasma | E | Electricity and magnetism, electronics, optics, electrodynamics, lasers and photonics, nonlinear optics, plasma, beams, fusion, attosecond science | undergraduate to research | 14 |
| Thermal and statistical physics | T | Thermodynamics, statistical mechanics, kinetic theory, phase transitions and the renormalization group, nonequilibrium, networks, disorder, integrability, information, active matter, learning | undergraduate to research | 11 |
| Quantum physics and quantum information | Q | Modern physics, quantum mechanics, atoms and molecules, quantum information, quantum optics, open systems, quantum gases, error correction, algorithms, metrology, hardware, simulation, foundations | undergraduate to research | 15 |
| Relativity and gravitation | R | Special relativity, general relativity, black holes, gravitational waves, quantum fields in curved spacetime, numerical relativity, tests of gravity | undergraduate to research | 8 |
| Condensed matter and materials | C | Solid state, condensed matter, many-body theory, soft matter, semiconductors, magnetism, superconductivity, mesoscopic physics, materials computation, topological, correlated, two-dimensional and frustrated matter, tensor networks, quantum dynamics, glasses, spintronics | undergraduate to research | 17 |
| Nuclear, particle and field theory | H | Nuclear and particle physics, quantum field theory, gauge theories, the Standard Model, nuclear physics, detectors, effective field theory, neutrinos, flavour, QCD, the Higgs boson, beyond the Standard Model, heavy ions, conformal field theory, amplitudes, dualities, strings | undergraduate to research | 19 |
| Astrophysics and cosmology | A | Astronomy, stars, galaxies, observation, radiation, stellar evolution, galactic dynamics, cosmology, planets, the early universe, the CMB, large-scale structure, dark matter and dark energy, galaxy formation, compact objects, nuclear astrophysics, the Sun | undergraduate to research | 19 |
| Physics of life, Earth and technology | B | Physics of everyday things, energy and environment, biological physics, geophysics, medical physics, atmosphere, ocean and climate, chemical physics, biophysics, nuclear energy, seismology, Earth system models, the brain, society, computing | undergraduate to research | 14 |
| Frontiers | X | Research programs that join two or more shelves: quantum gravity, holography, quantum information in gravity, multi-messenger astrophysics, the dark sector, machine learning, quantum technology, topology, open problems | research | 9 |

School physics is one shelf because a child learns science as one sequence, grade after grade. From the first year of university on, the subject shelves take over. A strong high school student reads the olympiad volumes S24 and S25, which reach first-year university problems with school mathematics.

The mathematics comes from Math 3.0. Physics 3.0 does not repeat a mathematics course: a physics volume names its Math 3.0 prerequisites in the field `math3`, and F3, F4, F9 and F10 teach the methods in the form physicists use, with links to the Math 3.0 volume that proves them.

## Where Lean has each shelf

The Lean source of each shelf builds on Mathlib (the version that math3-lean pins, v4.36.0) and on Physlib, the community library of physics in Lean 4 (formerly PhysLean, and before that HepLean; github.com/leanprover-community/physlib, on Lean v4.36.0 in December 2026). The `Lean` part of each volume block names what it ties to. ../43-lean.md gives the design.

| Shelf | Physlib folders | Mathlib |
| --- | --- | --- |
| S | `Physlib/Units` for the hidden checks of units and numbers | `Mathlib/Data/Real`, `Mathlib/Analysis/SpecialFunctions` |
| F | `Physlib/Units` (dimensions, the ISQ, SI choices), `Physlib/Mathematics` | `Mathlib/Analysis` (calculus, Fourier, ODE), `Mathlib/LinearAlgebra`, `Mathlib/Probability`, `Mathlib/Geometry/Manifold` |
| M | `Physlib/ClassicalMechanics` (harmonic and damped oscillators, pendulum, Lagrangian, Euler-Lagrange, Hamiltonian mechanics, phase space, rigid body, orbital mechanics, scattering, vibrations, wave equation), `Physlib/FluidDynamics`, `Physlib/SpaceAndTime` | `Mathlib/Analysis/ODE`, `Mathlib/Dynamics`, `Mathlib/Geometry/Manifold` |
| E | `Physlib/Electromagnetism` (charge, current, dynamics, kinematics, vacuum, distributional forms), `Physlib/Optics` | `Mathlib/Analysis/Distribution`, `Mathlib/Analysis/InnerProductSpace` |
| T | `Physlib/Thermodynamics` (ideal gas, temperature), `Physlib/StatisticalMechanics` (canonical and microcanonical ensembles) | `Mathlib/Probability`, `Mathlib/Analysis/SpecialFunctions` |
| Q | `Physlib/QuantumMechanics` (harmonic oscillator, hydrogen, square well, barrier, qubit, blackbody, operators), the top-level `QuantumInfo` (states, channels, entropy, measurements, capacity) | `Mathlib/Analysis/InnerProductSpace`, `Mathlib/Analysis/CStarAlgebra`, `Mathlib/LinearAlgebra/Matrix` |
| R | `Physlib/Relativity` (Lorentz group, SL(2,C), tensors, special and general relativity, causality), `Physlib/Cosmology` (FLRW) | `Mathlib/Geometry/Manifold`, `Mathlib/Analysis/InnerProductSpace` |
| C | `Physlib/CondensedMatter` (crystals, band theory, lattice models, tight-binding chain, many-body, response, topology) | `Mathlib/Analysis/Fourier`, `Mathlib/LinearAlgebra` |
| H | `Physlib/Particles` (Standard Model, flavour, neutrinos, beyond the Standard Model, supersymmetry), `Physlib/QFT` (anomaly cancellation, perturbation theory, QED), `Physlib/ClassicalFieldTheory`, `Physlib/LatticeQFT`, `Physlib/StringTheory` | `Mathlib/Algebra/Lie`, `Mathlib/RepresentationTheory` |
| A | `Physlib/Cosmology`, `Physlib/ClassicalMechanics/OrbitalMechanics`, `Physlib/QuantumMechanics/Blackbody` | `Mathlib/Analysis/ODE` |
| B | Little support; the units checks and the mathematical steps only | `Mathlib/Analysis`, `Mathlib/Probability` |
| X | The folders of the shelves that each volume joins; most statements carry a written reason | as the joined shelves |

## Codes

- A code is the shelf letter and a number: `S4`, `Q2`, `H17`. Numbers are given in the order of the catalogue and are never given twice.
- The codes share letters with Math 3.0 (A, C, F, S, T, X) but live in their own namespace. In text that mixes the two projects, a Math 3.0 volume is written `math3:N4`, and a Physics 3.0 volume `physics3:M4`. Inside a Physics 3.0 file, a bare code is a physics code.
- The level is an attribute of the volume, never read from the code.
- The codes of the first-year core are fixed from the start: M1, M2, E1, Q1, F1, F2, F3, A1, B1.
- Before its first release a volume can be renumbered freely. After its first release a code never changes; a split or a merge gives new codes, and the old code becomes a redirect.

## The volume block

Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan in prose. A script reads the YAML blocks of all shelf files to build `volumes.md`, to check the graph and the coverage, and later to write `roadmap.yaml` of physics3-handbook.

````markdown
### Q2 Quantum Mechanics

```yaml
code: Q2
title: Quantum Mechanics
slug: quantum-mechanics
shelf: Q
level: undergraduate        # elementary | middle | high | undergraduate | graduate | research
year: 2                     # undergraduate only: 1 to 4, the usual year of study
grades:                     # school levels only: the school years covered, as [7, 8]
prereqs: [Q1]               # direct physics prerequisites only
math3: [math3:A2]           # direct Math 3.0 prerequisites (the closure is implied)
pages: 500                  # the budget
physh: ["Atomic, Molecular & Optical", "Quantum Information, Science & Technology"]   # APS PhySH disciplines, quoted (coverage.md)
status: planned             # planned | writing | review | released | redirect | withdrawn
state:                      # graduate and research: YYYY-MM, the month the survey of the literature was closed
```

**Why read it.** One or two sentences for the reader: what this volume lets you do that you could not do before, and why it matters.

**Milestone.** The law, experiment, calculation or theory that the volume reaches, stated so that a reader can check that they reached it.

**Chapters.** 1 Title: one line on the question and the answer; 2 Title: ...; (8 to 14 chapters, in parts where the volume is long).

**Experiments.** The experiments of the volume: what the reader can build or measure at home or with a phone (school and undergraduate), and the historic and modern experiments whose real, published data the volume analyses (all levels). Each one names its data source.

**Simulations.** The Go programs of the volume: what each computes, the figure it draws, and the check that it is right (a conserved quantity, a known limit, a published number).

**Recent research.** (graduate and research volumes) The results and open problems of the field from about 2010 to 2026 that the volume reaches, with names and years only where they are certain, and the experiments that are running or planned.

**Sources.** Two to four core works: the textbooks or reviews that the volume follows or answers.

**Lean.** What Lean can check in the volume: the mathematical steps of the derivations (Mathlib), the physics that Physlib already states, the units checks of ../43-lean.md, or "little support" with a reason.

**Links.** The Math 3.0 volumes that it uses, and the physics volumes that it opens.
````

## Rules for growing the map

1. **One milestone, one volume.** A new volume needs a milestone that no other volume reaches, and at least the minimum pages of its level to reach it (levels.md).
2. **One concept, one home.** Each concept of physics (a law, a quantity, a model, an effect, an experiment) has one home volume where it is defined and explained in full; other volumes recall it in one paragraph and link to the home. If more than a third of the concepts of a proposed volume already have a home, it is a set of chapters for existing volumes, not a new volume.
3. **Levels do not go down.** Each prerequisite of a volume has a level at most the level of the volume, in the order elementary, middle, high, undergraduate, graduate, research; inside undergraduate, at most the same year. A Math 3.0 prerequisite may be of any level up to the level of the physics volume.
4. **Research covers every discipline.** Each discipline of the APS Physics Subject Headings (coverage.md) is covered by at least one graduate volume and at least one research volume. A new field of research is added as a new research volume on its shelf, or on X if it joins two shelves.
5. **Research stays current.** Each graduate and research volume has a field `state: YYYY-MM` when its plan is written. The yearly review updates "Recent research", and a volume whose state is older than three years gets an issue. A result that an experiment overturns (a tension that goes away, a claim that is retracted) is corrected in the next release, with a note.
6. **The experiment comes with the theory.** Each volume names its experiments. A volume of theory names the measurements that test it, with published data, so that no law in the handbook floats free of the evidence for it.
7. **One pull request.** A change to the map changes the shelf file, `volumes.md` (by the script), and the paths and coverage that it touches, in one pull request with the label `roadmap`.

## The checks

`phb roadmap check` fails on:

1. a YAML block with a missing field, an unknown level or discipline, or a code that does not match its heading;
2. a code given twice;
3. a prerequisite that does not exist, or that breaks the level rule; a Math 3.0 code that does not exist in the pinned `math3-handbook/roadmap.yaml`;
4. a cycle, or a redundant prerequisite (one implied by another);
5. a reading path in paths.md that leaves out a prerequisite of one of its volumes or puts it after the volume, or whose counts of volumes and pages differ from the data;
6. a PhySH discipline with no graduate volume or no research volume;
7. a graduate or research volume without `state: YYYY-MM` once its status is no longer `planned`;
8. a generated part of volumes.md, coverage.md or graph.md that differs from the output of the script.

Until phb has the command, the Python prototype runs the checks in this folder: `python3 tools/catalogue.py check` runs checks 2 to 4 on the master catalogue and prints the counts, `python3 tools/catalogue.py coverage` runs check 6 on the `physh` fields of the shelf files, and `python3 tools/regen.py --check` runs check 8. The other commands print the generated parts: `volumes`, `paths`, `graph`, `phases`, `order` and `yaml` (the YAML blocks of new volumes). The shelf files must agree with the catalogue: code, title, level, year or grades, pages and prerequisites. The command of phb replaces the prototype in phase 0 and must give the same output on the same files.

## Quality of each volume

Every volume, at every level, must be a book that a self-learner can study from the page, wants to keep reading, and wants to talk about with others. The chapter standard (../40-the-chapter.md) gives the rules, and levels.md the design of a volume at each level. The roadmap entry starts them: it says why a reader wants the volume, where the volume ends, a chapter line that tells a story from a question to its answer, and the experiments that make the physics real.
