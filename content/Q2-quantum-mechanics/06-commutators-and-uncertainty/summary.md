---
title: Summary
---

- Two instructions can give different results in the two orders. Two turns of a book do it (@fig:cmt-book), and so do two films (@fig:cmt-films).
- In a product the right operator acts first. The matrix of a product is found column by column (@eq:cmt-two-films).
- The commutator $[\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A}$ measures how much the order matters (@eq:cmt-define). If it is zero, the operators commute.
- For a product, each step past a neighbour costs one commutator: $[\hat{A}, \hat{B}\hat{C}] = [\hat{A}, \hat{B}]\,\hat{C} + \hat{B}\,[\hat{A}, \hat{C}]$ (@eq:cmt-product).
- The commutator of two observables is $i$ times a Hermitian operator (@eq:cmt-hermitian).
- For the place and the momentum $[\hat{x}, \hat{p}] = i\hbar$ (@eq:cmt-xp). You find it with a test function and the product rule for derivatives.
- The momentum is the operator of a small move (@eq:cmt-small-move). It does not commute with the place, because a move changes the place.
- $[f(\hat{x}), \hat{p}] = i\hbar\,f'(\hat{x})$ (@eq:cmt-function). The commutators of the energy with $\hat{x}$ and $\hat{p}$ contain the velocity and the force (@eq:cmt-energy).
- The trace of a commutator of finite tables is zero. So the place and the momentum need tables without an end (@fig:cmt-cut-ladder).
- Two observables have a common basis if and only if their operators commute (@thm:cmt-common). Then they are compatible.
- The values of enough compatible quantities are the name of a state (@eq:cmt-label, @fig:cmt-labels). Measuring one of them does not spoil the others.
- A single state can be sharp in both quantities only if the commutator turns it into zero (@eq:cmt-one-state). For the place and the momentum no state does this.
- An operator splits its result into a part along the state and a part across it. The first is the mean value, and the length of the second is the spread (@eq:cmt-split).
- For any two observables $\Delta A\,\Delta B \ge \frac12|\langle[\hat{A}, \hat{B}]\rangle|$ (@thm:cmt-robertson). A shadow is not longer than its arrow, and a complex number is not smaller than its imaginary part.
- The states of a box have $\Delta x\,\Delta p = 0.57\,\hbar$, $1.67\,\hbar$, $2.63\,\hbar$ and so on (@eq:cmt-box). States with one hill are close to the limit (@fig:cmt-eight).
- In general the limit depends on the state (@fig:cmt-photon). It can be zero, and then the relation says nothing.
- The spreads belong to the state. They are the scatter of results from many fresh copies, and not the error of an instrument.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $T$, $K$ | turn of a book on the table, and its tip | @sec:cmt-order |
| $\hat{P}_\theta$ | projection of a film with the axis at the angle $\theta$ | @sec:cmt-order |
| $\hat{S}$, $\hat{R}$ | stretch, and quarter turn | @sec:cmt-order |
| $\hat{B}$ | operator of a second quantity $B$ | @sec:cmt-order |
| $[\hat{A}, \hat{B}]$ | commutator of two operators | @sec:cmt-order |
| $\hat{C}$ | quantity that asks in which sense the light turns | @sec:cmt-order |
| $\hat{G}$ | Hermitian operator in a commutator | @sec:cmt-order |
| $\hat{D}$, $d$ | operator that moves a state, and the distance | @sec:cmt-xp |
| $\hat{M}$, $\hat{M}_1$, $\hat{M}_2$ | mirrors | @sec:cmt-compatible |
| $\Delta A$, $\Delta B$ | spreads of two quantities | @sec:cmt-robertson |
| $\lvert f\rangle$ | part of $\hat{A}\lvert\psi\rangle$ across the state | @sec:cmt-robertson |
| $\lvert g\rangle$ | part of $\hat{B}\lvert\psi\rangle$ across the state | @sec:cmt-robertson |
| $z$ | the complex number $\langle f\vert g\rangle$ | @sec:cmt-robertson |
| $\varphi$ | angle between the two components of a photon | @sec:cmt-robertson |
