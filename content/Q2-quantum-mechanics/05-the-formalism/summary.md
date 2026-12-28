---
title: Summary
---

- Light meets a film as whole photons. Each one passes, or it is stopped. The probability to pass is $\cos^2\theta$ (@eq:brk-pass), and nothing tells you which photons pass (@fig:brk-clicks).
- A photon has one amplitude to pass and one to be stopped, $\cos\theta$ and $\sin\theta$ (@eq:brk-two). Think of an arrow of length 1 and its shadow on the axis of the film.
- A photon that has passed a film is in a new state, the one that belongs to the film. So a third film between two crossed ones lets light through, $\frac14\sin^2 2\theta$ (@eq:brk-third). A film is not a sieve.
- Many small steps lead a state wherever you like with little loss (@fig:brk-row).
- A state is a vector, the ket $\lvert\psi\rangle$. In a basis it has components, and each component is an amplitude (@eq:brk-ket). The squares of their sizes add up to 1.
- Another basis gives another list for the same state (@eq:brk-turn, @fig:brk-two-bases). Whether a state is a superposition depends on the basis.
- Components can be complex. A factor $e^{i\gamma}$ in front of the whole list changes nothing. The angle between two components does (@fig:brk-clock).
- A wave function is such a list too, with one entry $\psi_j\sqrt h$ for each cell of the axis (@eq:brk-grid). The amplitudes for the levels are another list for the same state (@fig:brk-bars).
- The inner product $\langle\phi\vert\psi\rangle$ is the shadow of one state on another. The first list gets a star at each entry (@eq:brk-inner). It is the same in every basis, and its size is never larger than 1.
- The Born rule in general: the probability to find $\lvert\phi\rangle$ in $\lvert\psi\rangle$ is $\bigl|\langle\phi\vert\psi\rangle\bigr|^2$ (@eq:brk-born).
- For wave functions the inner product is the integral over $\phi^*\psi$ (@eq:brk-integral).
- An observable is a quantity that can be measured. Its operator is a matrix. The eigenvalues are the possible results, and the eigenvectors are the states that give them for sure (@eq:brk-eigen, @eq:brk-prob).
- The mean of many results is $\langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle$ (@eq:brk-mean).
- The matrix of an observable is Hermitian, $A_{jk} = A_{kj}^*$ (@eq:brk-hermitian). So its eigenvalues are real, and eigenvectors with different eigenvalues are orthogonal.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\theta$ | angle of a film or of a crystal | @sec:brk-three-films |
| $P$ | probability of a result | @sec:brk-three-films |
| $N$ | number of photons, or of films in a row | @sec:brk-three-films |
| $\lvert\psi\rangle$ | state vector, a ket | @sec:brk-kets |
| $\lvert\mathrm{H}\rangle$, $\lvert\mathrm{V}\rangle$ | photon that passes a horizontal or a vertical film for sure | @sec:brk-kets |
| $\alpha$ | direction of a photon | @sec:brk-kets |
| $a$, $b$ | components of the state of a photon | @sec:brk-kets |
| $\beta$ | angle between two bases | @sec:brk-kets |
| $\lvert\mathrm{C}_+\rangle$, $\lvert\mathrm{C}_-\rangle$ | circular states of a photon | @sec:brk-kets |
| $h$ | length of a cell of the axis | @sec:brk-kets |
| $\lvert j\rangle$ | particle that is in cell $j$ for sure | @sec:brk-kets |
| $\langle\phi\rvert$ | bra | @sec:brk-inner-product |
| $\langle\phi\vert\psi\rangle$ | inner product of two states | @sec:brk-inner-product |
| $A$ | quantity that can be measured | @sec:brk-observables |
| $\hat{A}$ | operator of the quantity $A$ | @sec:brk-observables |
| $\langle A\rangle$ | mean value of $A$ | @sec:brk-observables |
| $A_{jk}$ | matrix element | @sec:brk-observables |
| $\lambda$ | eigenvalue | @sec:brk-observables |
| $a_n$, $\lvert a_n\rangle$ | value number $n$ of $A$, and its eigenvector | @sec:brk-observables |
