---
title: Summary
---

- An eigenvector of a matrix is a direction that the matrix does not turn: $\mathsf{A}\mathbf{v} = \lambda\mathbf{v}$, with the eigenvalue $\lambda$. The eigenvalues are the roots of the characteristic equation $\det(\mathsf{A} - \lambda\mathsf{I}) = 0$. For a 2 by 2 matrix it is $\lambda^2 - (\operatorname{tr}\mathsf{A})\lambda + \det\mathsf{A} = 0$. The sheet $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ has the eigenvalues 3 and 1, along $(1, 1)$ and $(1, -1)$. A rotation has complex eigenvalues $\mathrm{e}^{\pm i\theta}$ and no real eigenvector.
- Coupled masses obey $\mathsf{M}\ddot{\mathbf{x}} = -\mathsf{K}\mathbf{x}$. A normal mode $\mathbf{a}\cos(\omega t)$ needs $\mathsf{K}\mathbf{a} = \omega^2\mathsf{M}\mathbf{a}$, and the mode shape $\mathbf{a}$ is an eigenvector. The entry $K_{ij}$ is minus the force on part $i$ when part $j$ moves by a unit distance.
- Two carts of \qty{0.50}{kg} and three springs of \qty{20}{N/m} have the modes $(1, 1)$ at \qty{1.01}{Hz} and $(1, -1)$ at \qty{1.74}{Hz}. Any start is a sum of modes, each with its own frequency.
- Two pendulums of \qty{0.50}{m} joined by a spring of \qty{0.10}{N/m} have modes \qty{0.11}{rad/s} apart. Their energy swaps in a beat of \qty{56.4}{s}.
- A real symmetric matrix has real eigenvalues and eigenvectors at right angles. It is $\mathsf{Q}\mathsf{\Lambda}\mathsf{Q}^\mathsf{T}$: a turn, a stretch along the axes, and a turn back. In the normal coordinates the energy has no cross terms, and each mode is an oscillator of its own. Close eigenvalues give an avoided crossing, and the eigenvectors turn fast as the matrix changes.
- The tower of three floors of \qty{0.200}{kg} on storeys of \qty{800}{N/m} has $\lambda^3 - 5\lambda^2 + 6\lambda - 1 = 0$, the eigenvalues 0.198, 1.555 and 3.247, and the modes 4.48, 12.55 and \qty{18.14}{Hz}, in the ratio $1 : 2.80 : 4.05$. Mode $j$ changes sign $j - 1$ times up the tower. With unequal masses, the mass-weighted matrix $\mathsf{M}^{-1/2}\mathsf{K}\mathsf{M}^{-1/2}$ is symmetric, and the shapes satisfy $\mathbf{a}_i^\mathsf{T}\mathsf{M}\mathbf{a}_j = 0$.
- Carbon dioxide on a line has a zero mode, the slide of the whole molecule, and two stretches. The stretches at 1333 and \qty{2349}{cm^-1} give the bond $k = \qty{1418}{N/m}$ and a spring between the two oxygen atoms $k' = 0.090k$. The bend at \qty{667}{cm^-1} is a motion across the line, outside the model.
- The inertia tensor is symmetric. Its eigenvectors are the principal axes of inertia, about which $\mathbf{L}$ is along $\boldsymbol{\omega}$. A plate of \qty{0.30}{m} by \qty{0.20}{m} and \qty{1.0}{kg} about its corner has the principal moments \qty{0.00451}{kg m^2} and \qty{0.03883}{kg m^2}, with an axis at $30.5^\circ$ to the long side.
- Check eigenvalues by their sum, the trace, and their product, the determinant. The Rayleigh quotient of any shape is at least $\omega_1^2$: the straight shape gives \qty{4.66}{Hz} for the tower, \qty{4}{\%} above the lowest mode.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathbf{v}$ | an eigenvector | @sec:eig-directions |
| $\lambda$ | an eigenvalue | @sec:eig-directions |
| $\mathsf{I}$ | the identity matrix, or the inertia tensor of a body | @sec:eig-directions |
| $\operatorname{tr}\mathsf{A}$ | the trace, the sum of the diagonal entries | @sec:eig-directions |
| $\mathsf{K}$ | the stiffness matrix | @sec:eig-two-masses |
| $\mathsf{M}$ | the mass matrix | @sec:eig-two-masses |
| $\mathbf{a}$ | a mode shape | @sec:eig-two-masses |
| $\omega$ | the angular frequency of a mode | @sec:eig-two-masses |
| $T_\mathrm{b}$ | the beat period | @sec:eig-two-masses |
| $\mathsf{Q}$ | the orthogonal matrix of the unit eigenvectors | @sec:eig-symmetric |
| $\mathsf{\Lambda}$ | the diagonal matrix of the eigenvalues | @sec:eig-symmetric |
| $q_i$ | a normal coordinate | @sec:eig-symmetric |
| $\delta$, $c$ | the detuning and the coupling of two oscillators | @sec:eig-symmetric |
| $k'$ | the spring between the oxygen atoms of CO$_2$ | @sec:eig-molecules |
| $\tilde\nu$ | a wave number | @sec:eig-molecules |
| $R(\mathbf{x})$ | the Rayleigh quotient | @sec:eig-checks |
