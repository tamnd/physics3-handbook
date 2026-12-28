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
- A state reaches the limit if its two parts across lie on one line, with an imaginary factor (@eq:cmt-equality). For the place and the momentum this is the Gaussian and no other shape (@der:cmt-gaussian).
- In a squeezed state one spread is smaller than in the lowest state, and the other one is larger. On a spring the two change their roles after each quarter of a period (@fig:cmt-squeezed).
- The place now and the place later do not commute. So $\Delta x\,\Delta x_t \ge \hbar t/2m$ (@eq:cmt-two-places): a beam cannot be thin at both ends.
- Behind a slit with sharp edges the standard deviation of the momentum is infinite. There one uses other widths, and their product is about $h$. The narrow slit spreads the beam by $0.89\,\lambda L/a$ (@eq:cmt-beam).
- The pace of a mean value is $\frac{i}{\hbar}\langle[\hat{H}, \hat{A}]\rangle$ (@eq:cmt-rate). The laws of Ehrenfest follow in two lines.
- For a free particle $\hat{x}_t = \hat{x} + \hat{p}\,t/m$ (@eq:cmt-free-motion), and the width of every packet follows from it (@eq:cmt-spreading).
- A quantity that commutes with $\hat{H}$ is conserved. Its mean value and all its probabilities are constant, in every state (@fig:cmt-rates).
- The time is not an observable. In $\Delta E\,t_A \ge \hbar/2$ the time $t_A$ tells how long the mean of $A$ takes to move by one spread (@eq:cmt-energy-time).
- A level with the lifetime $\tau$ has a line of the width $\Gamma = \hbar/\tau$ at half height (@eq:cmt-line). No energy is ever borrowed.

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
| $\gamma$ | factor between the two parts across, at the limit | @sec:cmt-least |
| $\hat{x}_t$, $\hat{p}_t$ | operators of the place and the momentum at the time $t$ | @sec:cmt-least |
| $\Delta x_t$ | spread of the place at the time $t$ | @sec:cmt-least |
| $\hat{A}_t$ | operator of the quantity $A$ at the time $t$ | @sec:cmt-conserved |
| $\hat{S}_x$, $\hat{S}_y$, $\hat{S}_z$ | components of a spin | @sec:cmt-least |
| $w$ | width of the spot at half height | @sec:cmt-least |
| $\hat{T}$ | operator of the time, which does not exist | @sec:cmt-energy-time |
| $t_A$ | time in which $\langle A\rangle$ moves by one spread | @sec:cmt-energy-time |
| $\Gamma$ | full width of a line at half height | @sec:cmt-energy-time |
| $\tau$ | lifetime of a level | @sec:cmt-energy-time |
| $W$, $S$, $q$ | width of the beam, its shadow, and what is left | @sec:cmt-molecules-lab |
