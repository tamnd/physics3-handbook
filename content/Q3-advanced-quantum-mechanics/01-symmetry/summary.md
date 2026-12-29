---
title: Summary
---

- A symmetry is a change of all states of a system that no experiment inside can notice. It must be done to everything that takes part.
- The change must pass two tests. All probabilities $|\langle\phi\vert\psi\rangle|^2$ stay as they are (@eq:sym-test-one). And it does not matter whether you change first or wait first (@eq:sym-test-two).
- The law has the symmetry, and a single state need not have it. The changed state is possible too, and it behaves as a changed copy.
- A ring of three equal atoms has six symmetries: three turns and three mirrors (@fig:sym-ring). Their order matters.
- A table is unitary if each column has the length 1 and different columns are at right angles (@eq:sym-unitary). For the angle, put a star on the first of the two columns.
- Complex conjugation $\hat{K}$ puts a star on each number of a list. It keeps all probabilities, but it is not linear (@eq:sym-antilinear). It depends on the basis. On a wave function $\psi(x)$ it turns the motion round and leaves the place the same.
- Each antiunitary operator is a star followed by a unitary table, $\hat{A} = \hat{U}\hat{K}$ (@eq:sym-star-table). Two of them in a row are unitary.
- A device acts with a unitary operator. No device can put a star on an unknown state, and none can reverse every spin (@ex:sym-opposite).
- Wigner's theorem: a change that keeps all probabilities is unitary or antiunitary (@thm:sym-wigner). For two states it is a turn or a mirror of the ball of directions.
- A change that you can cut into halves is unitary.
- A small step has the form $1 - \frac{i}{\hbar}s\hat{G}$. The generator $\hat{G}$ is Hermitian, so it is a quantity that you can measure (@eq:sym-small, @tbl:sym-generators).
- Many small steps make a big one, $\hat{U}(s) = e^{-is\hat{G}/\hbar}$ (@eq:sym-finite). For a shift this is the Taylor series.
- $\hat{U}(s)$ commutes with $\hat{H}$ for all $s$ exactly if $\hat{G}$ does. So a symmetry with small steps and a conserved quantity are one statement (@eq:sym-noether).
- The changed state has the same energy (@eq:sym-shared). If it is a new state, the level is shared. In the ring the two senses of running share the energy $+A$ (@eq:sym-ring-levels).
- The inversion takes $\mathbf{r}$ to $-\mathbf{r}$. Its operator $\hat{\Pi}$ is unitary, because $\hat{x}$ and $\hat{p}$ both change their sign and $[\hat{x}, \hat{p}] = i\hbar$ stays.
- $\mathbf{L}$, $\mathbf{S}$ and $\mathbf{B}$ do not turn round in the inversion. They are axial vectors (@tbl:sym-parity).
- A bracket $\langle a\rvert\,\hat{O}\,\lvert b\rangle$ is zero if it has an odd number of odd factors (@eq:sym-parity-rule).
- Sort the basis by its parity, and the table of $\hat{H}$ falls into two blocks (@fig:sym-blocks).
- A state with a sharp parity has no electric dipole.
- Whether a law has a symmetry is a question for an experiment. The decay of cobalt does not have the mirror.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lvert\psi'\rangle$ | the state after a change | @sec:sym-what |
| $\hat{R}$, $\hat{M}_3$ | the turn of the ring by $120°$, the mirror that leaves atom 3 in its place | @sec:sym-what |
| $\hat{U}$ | a unitary operator | @sec:sym-operators |
| $\hat{K}$ | complex conjugation in a fixed basis | @sec:sym-operators |
| $\hat{A}$ | an antiunitary operator | @sec:sym-operators |
| $\hat{U}(s)$, $s$ | a family of changes, the size of a step | @sec:sym-steps |
| $\hat{G}$, $g$ | the generator of a family, one of its values | @sec:sym-steps |
| $\hat{T}(b)$ | the shift by the length $b$ | @sec:sym-steps |
| $A$, $\varepsilon$ | the amplitude for a step to a neighbour, the extra energy of atom 1 | @sec:sym-steps |
| $\lvert k\rangle$, $E_k$ | a running state of the ring, its energy | @sec:sym-steps |
| $\hat{\Pi}$ | the parity operator | @sec:sym-parity |
| $\pi_a$, $\pi_O$ | the sign of a state and of a quantity in the inversion | @sec:sym-parity |
