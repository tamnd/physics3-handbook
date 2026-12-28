---
title: Summary
---

- A minimum is a spring. Close to a minimum every smooth potential energy is $\frac12kx^2$ with $k = U''$ at the minimum (@eq:qho-stiffness). For carbon monoxide this is good to 10 % within $\qty{4}{pm}$ of the bond length.
- Two atoms swing like one body with the reduced mass $\mu$ on the same spring (@fig:qho-two-atoms). The bond of carbon monoxide has $k = \qty{1902}{N/m}$. A heavier isotope has the same spring and swings more slowly, as $1/\sqrt\mu$.
- One length and one energy belong to a spring: $x_0 = \sqrt{\hbar/(m\omega)}$ (@eq:qho-length) and $\hbar\omega$. In these units all springs have the same equation, $\psi'' = (\xi^2 - 2\varepsilon)\,\psi$ (@eq:qho-unitless).
- The lowest state is a Gaussian, $\psi_0 \propto e^{-x^2/(2x_0^2)}$, with the energy $\frac12\hbar\omega$ and the spread $x_0/\sqrt2$ (@eq:qho-ground, @eq:qho-psi0).
- No state has less energy. A narrow wave costs energy of motion, a wide wave costs energy of the spring, and $\frac12\hbar\omega$ is the cheapest compromise (@eq:qho-floor). The zero-point energy shows in heavy hydrogen, whose bond is harder to break by $\qty{0.078}{eV}$ (@fig:qho-bonds).
- With $\psi = g(\xi)\,e^{-\xi^2/2}$ a power series gives $g$. Each coefficient follows from the one two places before (@eq:qho-recursion).
- An endless series grows like $e^{\xi^2}$ and puts the particle at infinity. It ends only for $\varepsilon = n + \frac12$.
- The levels are $E_n = (n + \frac12)\hbar\omega$ with $n = 0, 1, 2, \dots$ (@eq:qho-levels). For carbon monoxide the step is $\qty{0.269}{eV}$, and the measured first step is $\qty{0.266}{eV}$.
- The steps are equal because room and momentum both grow as $\sqrt E$. In a box the steps grow, and in a well that opens faster than a parabola they shrink (@fig:qho-why-equal).
- The state $n$ has $n$ nodes, and its polynomial is the Hermite polynomial $H_n$ (@tbl:qho-hermite, @eq:qho-states). Even and odd states alternate.
- A ball with the energy $E_n$ turns back at $\sqrt{2n + 1}\,x_0$ (@eq:qho-turning). A wave goes farther. The chance to find the particle outside is 0.157 for $n = 0$ and 0.048 for $n = 20$.
- For a high $n$ the density swings about the density of a ball, $1/(\pi\sqrt{A^2 - x^2})$ (@eq:qho-classical, @fig:qho-high).
- A single state does not swing. Sums of states do. After one period of the ball every density on a spring is back (@eq:qho-return), and after half a period it is its own mirror image.
- The energy of a spring is almost a difference of squares. Split it, and you get the ladder operators $\hat{a}$ and $\hat{a}^\dagger$ (@eq:qho-ladder). Their order counts: $\hat{a}\,\hat{a}^\dagger - \hat{a}^\dagger\,\hat{a} = 1$ (@eq:qho-order).
- $\hat{a}^\dagger$ leads one step up with the factor $\sqrt{n + 1}$, and $\hat{a}$ one step down with the factor $\sqrt n$ (@eq:qho-roots). From $\hat{a}\,\psi_0 = 0$ follow the lowest state and then all others (@eq:qho-all).
- In the state $n$ the spreads are $\Delta x = \sqrt{n + \frac12}\,x_0$ and $\Delta p = \sqrt{n + \frac12}\,\hbar/x_0$. Their product is $(n + \frac12)\hbar$ (@eq:qho-product). Motion and spring have half of the energy each (@eq:qho-half).
- $x$ joins only neighbours, so light moves a molecule by one step (@eq:qho-rule). From one state to the next the area in the plane of place and momentum grows by $h$ (@fig:qho-phase).
- The lowest state, moved aside and let go, swings like a ball and keeps its shape (@eq:qho-coherent). This coherent state is a sum of levels with the weights of the Poisson distribution and the mean $d^2/(2x_0^2)$ (@eq:qho-poisson, @eq:qho-mean-n). Packets of other widths breathe (@eq:qho-breathing).
- In a real molecule the steps shrink by $2\chi\,\hbar\omega$ each time (@eq:qho-shrink). For carbon monoxide $\chi = 0.0061$, and the ladder ends after about 80 rungs.
- The lowest steps foretell the depth of the well, $D = \hbar\omega/(4\chi)$ (@eq:qho-depth). For carbon monoxide this gives $\qty{11.0}{eV}$, and measured is $\qty{11.2}{eV}$.
- A heavier isotope has the same well. $\hbar\omega$ falls by the factor $\rho$ and the correction by $\rho^2$. This gives $\qty{2096.04}{cm^{-1}}$ for $\mathrm{^{13}CO}$, and measured is 2096.07.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $r$, $r_\mathrm{e}$ | distance of two atoms, and the bond length | @sec:qho-everywhere |
| $x$ | distance from the minimum | @sec:qho-everywhere |
| $k$ | stiffness of a spring | @sec:qho-everywhere |
| $\mu$ | reduced mass | @sec:qho-everywhere |
| $\omega$ | angular frequency of the spring | @sec:qho-everywhere |
| $x_0$ | length of the oscillator | @sec:qho-equation |
| $\xi$ | distance in units of $x_0$ | @sec:qho-equation |
| $\varepsilon$ | energy in units of $\hbar\omega$ | @sec:qho-equation |
| $s$ | spread of the position in any state | @sec:qho-equation |
| $\Delta x$ | spread of the position in the lowest state | @sec:qho-equation |
| $g$ | polynomial part of the wave function | @sec:qho-series |
| $a_j$ | coefficient of $\xi^j$ in $g$ | @sec:qho-series |
| $n$ | number of the state, counted from 0 | @sec:qho-series |
| $E_n$ | levels of the oscillator | @sec:qho-series |
| $H_n$ | Hermite polynomial | @sec:qho-series |
| $\psi_n$ | states of the oscillator | @sec:qho-states |
| $A$, $A_n$ | turning distance of a ball | @sec:qho-states |
| $P_\mathrm{out}$ | chance to find the particle beyond its turning points | @sec:qho-states |
| $T$ | period of the swing | @sec:qho-states |
| $\hat{a}$, $\hat{a}^\dagger$ | ladder operators, one step down and one step up | @sec:qho-ladder |
| $\hat{H}$ | operator of the energy | @sec:qho-ladder |
| $\hat{p}$ | operator of the momentum | @sec:qho-means |
| $\Delta p$ | spread of the momentum | @sec:qho-means |
| $d$ | distance by which a state is moved | @sec:qho-coherent |
| $\alpha$ | number that belongs to a coherent state | @sec:qho-coherent |
| $c_n$ | amplitude of the state $n$ in a sum | @sec:qho-coherent |
| $\bar{n}$ | mean number of steps | @sec:qho-coherent |
| $\chi$ | anharmonicity of a molecule | @sec:qho-molecules |
| $D$ | depth of the well of a molecule | @sec:qho-molecules |
| $b$ | constant in the exponent of the Morse well | @sec:qho-molecules |
| $\rho$ | factor of the frequency for a heavier isotope | @sec:qho-molecules |
