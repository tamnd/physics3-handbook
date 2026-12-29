---
title: Summary
---

- A blue LED makes its light in a quantum well of InGaN a few nanometres thick. The layer grows squeezed on GaN, and a field of about 1.2 MV/cm tilts its floor by 0.36 eV over 3 nm. The tilted well has no formula for its levels.
- The Schrödinger equation @eq:bvp-schrodinger gives one condition at each end and an energy that must be found with the solution. A problem with conditions at both ends is a boundary-value problem. One whose solution exists only for special values of a number is an eigenvalue problem.
- Shooting guesses the missing start, steps to the far end with Runge-Kutta, and corrects the guess until the miss @eq:bvp-miss is zero. Each value of the miss costs a whole shot, so the secant method, which needs no derivative, suits it.
- For the cable @eq:bvp-cable between towers 300 m apart the miss is nearly a straight line in the slope. The secant method lands within 15 cm in one step and reaches twelve digits in five. The slope agrees with the catenary @eq:bvp-catenary, and the sag of 7.5063 m is 6 mm more than the parabola gives.
- A linear equation like the box @eq:bvp-box may start with any slope, since that only scales the shot. The unknown is then the energy, and the levels are the zeros of the miss as a function of $\varepsilon$. `Levels` brackets each change of sign and bisects it. With Runge-Kutta the error of a level falls by 16 when the step is halved.
- In the harmonic well @eq:bvp-harmonic the shot grows like $e^{x^2/2}$ past the turning point unless the energy is exact, and the misses reach millions. Their sign still flips at each level, so `Levels` finds 1, 3, 5 and 7 within $2 \times 10^{-8}$. A shot started deep in the forbidden region picks the dying tail by itself.
- Finite differences put one equation at each point of a grid. For the pin fin @eq:bvp-fin the rows @eq:bvp-fin-row form a tridiagonal system that elimination solves in about $8n$ operations, with no swaps. A ghost point beyond the tip turns the condition on the slope into a central difference.
- With the ghost point the error of the tip falls as $h^2$: each doubling of $n$ divides it by 4.000. The rows miss zero by $h^4\theta''''/12$, which acts like a source of heat of size $h^2$ along the pin. A single row of first order at the tip makes the error of the whole solution only of order $h$, 0.185 K for $n = 10$.
- The error reaches $1.8 \times 10^{-8}$ K at $n = 1000$. For more intervals the diagonal $2 + \mu^2h^2$ keeps fewer digits of $\mu^2h^2$, the part that carries the physics. At $n = 10^6$ the stored part is 0.08 percent off, and with @eq:bvp-fin-sensitivity that makes the tip $1.5 \times 10^{-3}$ K too warm, as printed.
- On a grid, $-\psi'' = \lambda\psi$ becomes the eigenvalue problem of a symmetric tridiagonal matrix @eq:bvp-box-grid. For the box its eigenvectors are the sampled sines, and its eigenvalues @eq:bvp-box-exact all lie below the true ones and below $4/h^2$.
- With 10 points the lowest level of the box is 0.7 percent low and the tenth less than half the true value. Only levels with many points per wavelength are right. The error of a low level is about $-(k\pi)^4h^2/12$, @eq:bvp-box-error, and falls by 4 when the step is halved, while shooting with Runge-Kutta errs above and falls as $h^4$.
- The pivots @eq:bvp-pivots of $\mathsf{A} - x\mathsf{I}$, eliminated without swaps, have as many negative ones as there are eigenvalues below $x$, by Sylvester's law of inertia. A count costs about $4N$ operations, and bisection from Gershgorin's bracket finds any eigenvalue in about 60 counts. Inverse iteration then gives its eigenvector, and eigenvector $k$ changes sign $k$ times.
- On 3999 points from $-10$ to 10 nm the model well without the field has levels at $-0.3896$ and $-0.1048$ eV, 0.2 and 0.7 meV above the matching condition of Chapter 3. The jumps of $V$ at the walls make the error fall only as $h$.
- In the field of 1.2 MV/cm the lower level falls by 16.8 meV to $-0.4063$ eV and the upper rises to $-0.0954$ eV. The next eigenvalue, 0.0250 eV, is a standing wave between the ends of the grid and moves with them. The bound levels die off over 1.5 nm at most and do not.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\psi$ | the wave function | @sec:bvp-shooting |
| $V$ | the potential energy of the electron | @sec:bvp-shooting |
| $E$ | the energy of a level | @sec:bvp-shooting |
| $y$ | the height of the cable | @sec:bvp-shooting |
| $T_\mathrm{H}$ | the horizontal part of the tension of the cable | @sec:bvp-shooting |
| $w$ | the weight of the cable per metre | @sec:bvp-shooting |
| $k$ | for the cable, $w/T_\mathrm{H}$; for the pin, the conductivity; in @sec:bvp-eigen, the number of a level | @sec:bvp-shooting |
| $L$ | the length of the span, of the box or of the pin | @sec:bvp-shooting |
| $s$ | the slope at the start of a shot | @sec:bvp-shooting |
| $m$ | the miss, the value at the far end as a function of the guess | @sec:bvp-shooting |
| $\varepsilon$ | the energy in the units of the box or of the harmonic well | @sec:bvp-shooting |
| $\theta$ | the temperature of the pin above the air | @sec:bvp-differences |
| $\alpha$ | the heat transfer coefficient from the pin to the air | @sec:bvp-differences |
| $\mu$ | the inverse length over which the temperature of a long pin falls by $e$ | @sec:bvp-differences |
| $h$ | the step of the grid | @sec:bvp-differences |
| $q$ | the small part $\mu^2h^2$ of the diagonal; $q_i$ in @sec:bvp-eigen are pivots | @sec:bvp-differences |
| $\lambda$ | an eigenvalue of $-\mathrm{d}^2/\mathrm{d}x^2$ or of its matrix | @sec:bvp-eigen |
| $N$ | the number of inner points of the grid | @sec:bvp-eigen |
| $d_i$ | the diagonal entries of a tridiagonal matrix | @sec:bvp-eigen |
| $e_i$ | the off-diagonal entries of a tridiagonal matrix, $e_i$ joining rows $i$ and $i + 1$ | @sec:bvp-eigen |
| $c$ | $\hbar^2/2m$, in eV nm$^2$ | @sec:bvp-eigen |
