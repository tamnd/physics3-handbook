# How a statement ties to Lean

This page tells a writer what Lean means for the Markdown of Physics 3.0. The Lean source is in [tamnd/physics3-lean](https://github.com/tamnd/physics3-lean), on Mathlib and Physlib. The reasons are in [plan/43-lean.md](plan/43-lean.md).

## 1. What Lean checks and what it does not

Lean checks mathematics. It never checks that a model describes nature: experiments and data do that (P10). The book never says that Lean checked physics. It says which mathematical step Lean checked.

| Lean checks | Example |
| --- | --- |
| A step of a derivation | From Newton's second law for a spring to $x(t) = A\cos(\omega t + \varphi)$ |
| A property of a model | Energy is conserved for the undamped oscillator |
| The dimensions of a main formula | Both sides of the vis-viva equation have the dimension of a speed squared |
| The arithmetic of a worked example | An exact result, such as a rational number or a closed form |

Lean does not check:

1. that a model fits nature;
2. a limit, an approximation or an order of magnitude, unless the text states it as an inequality with a bound, such as $\lvert\sin\theta - \theta\rvert \le \lvert\theta\rvert^3/6$;
3. physics with no rigorous mathematical form today, such as most of interacting quantum field theory in four dimensions;
4. the numbers of simulations, which the Go tests check.

## 2. The two ends of a tie

The tie is the label of the block. In the handbook the writer gives the block its label and nothing more:

```markdown
::: derivation der:oscillator-energy (Energy of the undamped oscillator)
...
:::
```

In physics3-lean the declaration carries the same label:

```lean
@[book "der:oscillator-energy"]
theorem energy_const ... := ...
```

The Markdown never names the Lean declaration. A rename in Lean changes nothing in the text. A label never changes after a release.

## 3. The libraries

- **Mathlib.** physics3-lean pins the same Mathlib as math3-lean, so that a theorem of Math 3.0 and its use in Physics 3.0 have the same name.
- **Physlib.** The community library of physics in Lean 4, at github.com/leanprover-community/physlib, pinned at one commit. A statement that Physlib has is cited, not proved again.
- **Upstream.** A statement that physics3-lean proves and that fits Physlib is offered upstream, with the approval of the author for each one.
- **Units.** physics3-lean uses the units folder of Physlib for the dimensions of the main formulas. The units check of every labelled display is in `phb`, not in Lean.

## 4. Statements without a proof, and none at all

- **At school and undergraduate level,** each tie has a complete proof and only the three standard axioms by release time.
- **At graduate and research level,** a statement can be a `def` of type `Prop` before anyone proves it. Never an `axiom`, never a `sorry`.
- **A block with no Lean form** carries the reason: `{lean="none: Mathlib has no theory of the path integral"}`. The reason names what is missing.
- **An empirical law** has no Lean form. Its reason says so, and its evidence is the experiment.
- **A problem marked `lean=true`** has its statement in the library `Exercises` with a `sorry` stub, and its solution in `Solutions`.

## 5. Targets for each level

| Level | Target |
| --- | --- |
| elementary, middle | No Lean in the text. Exact worked numbers are checked in the background |
| high | At most one Lean box in a chapter, as a look inside for the curious reader; the units of the main formulas |
| undergraduate | The main derivations of each chapter; the units of every main formula |
| graduate | The theorems that the volume states as theorems; the derivations where Mathlib or Physlib has the tools |
| research | What Mathlib and Physlib can state; the rest with a written reason. The formal gaps of the field are open problems |

## 6. The Lean box

```markdown
::: lean der:oscillator-energy
:::
```

- **The box is generated from `book.json`.** Nobody copies a Lean statement into the text by hand.
- **The words of the box say what is checked and what is assumed.** The second reader checks them against the Lean statement.
- **A box names its Physlib or Mathlib source** when it uses one.
- **No `sorry` and no `axiom` in a released box.**
- **At most one box in each section** at undergraduate level. The other ties show as a small mark and in the appendix "Formal statements".

## 7. book.json and the pin

`lake exe bookexport` in physics3-lean writes `book.json`: one entry for each tied declaration, with its label, kind, Lean name, file, lines, statement, axioms and status.

The handbook does not build Lean. `EDITION` pins one commit of physics3-lean with its Lean, Mathlib and Physlib versions. `lean/book.json` is the copy of `book.json` at that commit. Moving the pin is its own pull request: it changes `EDITION`, copies the new `book.json`, and passes `phb check`. A change of the Mathlib or Physlib pin runs the full build first. A box that breaks is fixed in the same pull request, or gets an issue that the release waits for.

## 8. What phb check looks at

`phb` keeps the Lean rules of Math 3.0:

| Code | Check |
| --- | --- |
| L001 | Each statement of a kind with a tie expected has a tie in `book.json` or a reason `lean="none: ..."` |
| L002 | Each tie names a label of a matching kind in its volume |
| L003 | At school and undergraduate level, each tie has a complete proof and only the three standard axioms |
| L004 | At graduate and research level, a statement-only tie is a warning |
| L005 | `lean/book.json` comes from the commit that `EDITION` pins |
| L006 | Each Lean box names a tied label |

The kinds with a tie expected are in [content-format.md](content-format.md), section 5. The other checks are in [quality.md](quality.md).
