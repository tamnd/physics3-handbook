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
- On a grid with a point on each wall of the square well, $V = 0$ on the wall point makes the well look narrower by about $h$, and the error falls as $h$. The mean of the two sides, $-v_0/2$, makes it fall as $h^2$, at $h = 0.0125$ nm 1/290 of the error with $V = 0$.
- To first order the grid error of a level is $-(h^2/12)\int\psi''^2\,\mathrm{d}x$, @eq:bvp-level-error. For the harmonic well it is $-(h^2/16)(2n^2 + 2n + 1)$. Richardson's step from grids of 119 and 239 points gives the ground level to $10^{-7}$.
- The quartic well $x^4$ has no formula. The grid with Richardson's step gives 1.0603621, 3.7996730, 7.4556979 and 11.644746. The rule of Bohr and Sommerfeld, @eq:bvp-quartic-wkb, is 18 percent low for the ground level and 0.3 percent low for level 3, so it checks the high levels and the grid the low ones.
- A beam clamped at one end obeys $y'''' = \beta^4y$, @eq:bvp-beam, with two conditions at each end. Two shots from the clamp give the determinant @eq:bvp-beam-det, whose zeros are the modes, $b = 1.8751$, 4.6941, 7.8548 and 10.9955. They agree with the roots of $\cos b\cosh b = -1$ to $10^{-10}$ for the first and $8 \times 10^{-7}$ for the fourth.
- The tone @eq:bvp-beam-f goes as $t/L^2$: twice the length sounds two octaves lower. The second mode lies 6.267 times above the first. A steel ruler 1 mm thick with 20 cm free sounds at 19.9 Hz.
- In the lab a clamp on a table edge acts as if it added a length $\delta$ to the ruler. A straight-line fit of $1/\sqrt f$ against $L$, @eq:bvp-ruler-line, to simulated tones at eight lengths gives $K = 7820 \pm 126$ Hz cm$^2$ and $\delta = 0.44 \pm 0.07$ cm. Forcing $\delta = 0$ gives a $K$ 9 percent low, with misses that trend from one end to the other.
- The lowest eigenvalue belongs to the problem as given, walls of the grid included. A field laid over the whole grid makes states held against the end of the grid, which move with the end. A finer grid makes the levels more accurate, but not more numerous. Growing shots harm only when the growth reaches about $10^{16}$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\psi$ | the wave function | @sec:bvp-shooting |
| $V$ | the potential energy of the electron | @sec:bvp-shooting |
| $E$ | the energy of a level; in @sec:bvp-beam, Young's modulus | @sec:bvp-shooting |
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
| $\mu$ | the inverse length over which the temperature of a long pin falls by $e$; in @sec:bvp-beam, the mass of the beam per length | @sec:bvp-differences |
| $h$ | the step of the grid | @sec:bvp-differences |
| $q$ | the small part $\mu^2h^2$ of the diagonal; $q_i$ in @sec:bvp-eigen are pivots | @sec:bvp-differences |
| $\lambda$ | an eigenvalue of $-\mathrm{d}^2/\mathrm{d}x^2$ or of its matrix | @sec:bvp-eigen |
| $N$ | the number of inner points of the grid | @sec:bvp-eigen |
| $d_i$ | the diagonal entries of a tridiagonal matrix | @sec:bvp-eigen |
| $e_i$ | the off-diagonal entries of a tridiagonal matrix, $e_i$ joining rows $i$ and $i + 1$ | @sec:bvp-eigen |
| $c$ | $\hbar^2/2m$, in eV nm$^2$ | @sec:bvp-eigen |
| $v_0$ | the depth of the square well | @sec:bvp-wells |
| $\varepsilon_n$ | level $n$ of the harmonic or the quartic well, in its own units | @sec:bvp-wells |
| $u$ | the sideways motion of the beam | @sec:bvp-beam |
| $I$ | the second moment of the cross-section of the beam | @sec:bvp-beam |
| $\rho$ | the density of the beam | @sec:bvp-beam |
| $t$ | the thickness of the beam; also the time | @sec:bvp-beam |
| $\beta$ | the wavenumber of a mode of the beam, @eq:bvp-beam | @sec:bvp-beam |
| $b$ | $\beta L$, the root of @eq:bvp-beam-det that sets the frequency of a mode | @sec:bvp-beam |
| $D$ | the determinant of the two shots, @eq:bvp-beam-det | @sec:bvp-beam |
| $f$ | the frequency of a tone | @sec:bvp-beam |
| $K$ | $fL^2$ for the first tone, a constant of the ruler | @sec:bvp-beam |
| $\delta$ | the clamp offset, the extra length the clamp adds | @sec:bvp-ruler-lab |
