# Lean in a physics handbook

This file gives the place of Lean in Physics 3.0: what Lean checks, what it does not check, the libraries it builds on, and how a Lean box ties to the text. The rule of decision P10 holds everywhere: the book never says that Lean checked physics. Lean checks mathematics: a step of a derivation, a property of a model, the dimensions of a formula. Whether the model fits nature is checked by experiment and data (41-experiments.md, 44-numbers-and-data.md).

## What Lean checks

| Kind | Example | Where it shows |
| --- | --- | --- |
| A step of a derivation | From Newton's second law for a spring to the solution x(t) = A cos(ωt + φ); from Maxwell's equations in vacuum to the wave equation | A Lean box after the derivation, with the name of the theorem and a link to the source |
| A property of a model | Energy is conserved for the undamped oscillator; the Lorentz transformations form a group; the commutator of the ladder operators is 1 | A Lean box after the statement |
| Dimensions | Each side of a displayed formula has the same dimension; an argument of exp, log, sin or cos has no dimension | The units check of `phb` on every displayed equation, and a Lean statement for the main formulas of a volume |
| A number of a worked example | The arithmetic of a worked example, when it is exact (a rational result, a closed form) | A small mark beside the result |

## What Lean does not check

1. That a model describes nature. A Lean box says "if the forces are these, then the motion is this". The experiment says whether the forces are these.
2. Limits, approximations and orders of magnitude, unless the volume states them as inequalities with explicit bounds. "For small angles, sin θ ≈ θ" is stated in Lean only as a bound on the error, such as |sin θ − θ| ≤ |θ|³/6.
3. The parts of physics that have no rigorous mathematical form today. Most of interacting quantum field theory in four dimensions, the renormalization group as physicists use it, and the path integral have no complete form in Mathlib. A box that cannot be written gets a written reason, and the chapter says so.
4. Numerical results of simulations. The Go tests check those (42-figures-and-code.md).

## The libraries

**Mathlib.** physics3-lean pins the same Mathlib as math3-lean, so that a theorem in Math 3.0 and its use in Physics 3.0 refer to the same name. The pin moves when math3-lean moves, in one pull request.

**Physlib.** The community library of physics in Lean 4 is Physlib, at github.com/leanprover-community/physlib (site physlib.io). It started as HepLean, was renamed PhysLean, and moved to the leanprover-community organization as Physlib. In December 2026 it builds on Lean v4.36.0. It has three top-level parts: `Physlib/` (the physics), `PhyslibAlpha/` (work in progress) and `QuantumInfo/` (quantum information). The folders that Physics 3.0 uses are listed in roadmap/README.md, "Where Lean has each shelf". physics3-lean depends on Physlib as a Lake package at a fixed commit. A statement that Physlib already has is cited, not proved again. A statement that physics3-lean proves and that fits Physlib is offered upstream as a pull request, with the author's approval for each one.

**The units layer.** Physlib has a units folder (`Physlib/Units`: dimensions, quantities with a dimension, the bridge to the International System of Quantities, the choices of SI units, constants). physics3-lean uses it for the dimensions of the main formulas. If a formula needs a dimension that Physlib does not have, physics3-lean adds it in `Phys3/Units/` and offers it upstream. The day-to-day check of every displayed equation is not in Lean: `phb` reads `quantities.yaml` (each symbol with its dimension) and checks each equation with a small dimension algebra in Python. Lean is for the formulas that a volume marks as main.

## The layout of physics3-lean

The layout is that of math3-lean (decision P1).

```
physics3-lean/
  lakefile.toml        # Mathlib and Physlib at fixed tags
  lake-manifest.json   # the exact commits
  lean-toolchain       # the same as math3-lean
  volumes.json         # the prerequisites of each volume, from the roadmap; checkimports reads it
  Physics3/
    Core/              # what two or more volumes need, with the attribute book
    Units/             # dimensions that Physlib does not have yet
    M1/                # one folder for each volume, namespace Physics3.M1
      Ch12Orbits.lean  # one file for each chapter with Lean boxes
    Exercises/         # the Lean form of the problems, each with a stub that holds sorry
    Solutions/         # one complete proof for each problem
  scripts/             # bookexport (writes book.json), checkaxioms, checkimports, ci.sh
```

`book.json` is the bridge, as in Math 3.0. Each tied declaration carries the attribute `@[book "label"]`; `lake exe bookexport` writes `book.json` with the label, the Lean name, the kind and the axioms of each one; the handbook keeps a copy in `lean/book.json` at the commit that `EDITION` pins. `phb check` reads it: each `::: lean` box names a label with a tie, each tied label exists in the book, and at the school and undergraduate levels each tie is complete, has no `sorry` and uses only the three standard axioms (the rules L001 to L006 of Math 3.0). A statement with no Lean form has `lean="none: <reason>"` with the written reason.

## Targets for each level

| Level | Target |
| --- | --- |
| elementary, middle | No Lean in the text. The worked numbers are checked in the background where they are exact |
| high | One Lean box in a chapter at most, as a "look inside" for the curious reader; units of the main formulas |
| undergraduate | The main derivations of each chapter; the units of every main formula |
| graduate | The theorems that the volume states as theorems; the derivations where Mathlib or Physlib has the tools |
| research | What Mathlib and Physlib can state; the rest with a written reason. A research volume lists the formal gaps of its field as open problems |

roadmap/levels.md gives the same targets with the rest of the design of each level.

## Where Lean runs

Lean never runs on the Mac. `lake build`, `lake env lean`, `lake exe cache get` and every other Lean command run on server3 or server4, in the folder `~/physics3/physics3-lean`, apart from the TAOCP workspace and from the math3 workspace. On server4, which other sessions share, the build keeps to its own folder and limits its jobs. The hourly job runs `lake build` when physics3-lean changed and writes the result to the build log that the site reads.

## Rules

1. A Lean box shows the statement in Lean and in words. The words say what is checked and what is assumed.
2. No `sorry` and no `axiom` in a released box. An unproved statement stays out of the book until it is proved, or gets status `reason`.
3. A box names its Physlib or Mathlib source when it uses one.
4. A change of the Mathlib or Physlib pin runs the full build first; a box that breaks is fixed in the same pull request or is listed in the pull request with an issue, and the release waits until it is fixed.
5. The second reader checks that the words of each box match the Lean statement (48-quality.md).
