---
title: Summary
---

- An electron and a proton can be described as two independent particles. One is the whole atom with the mass $M$. The other one has the reduced mass $\mu$ and the distance between the two as its place (@eq:hyd-split).
- The proton moves too. Its cloud has the form of the electron's cloud and is 1837 times smaller (@ex:hyd-proton-moves).
- The constants $\hbar$, $\mu$ and $e^2/4\pi\varepsilon_0$ give one length, $a = \qty{53}{pm}$, and one energy, $E_\mathrm{R} = \qty{13.6}{eV}$ (@eq:hyd-units). In these units all atoms with one electron have the same equation (@eq:hyd-unitless).
- For $l \ge 1$ a hill stands in front of the proton. The bottom of the well behind it lies at $-1/l(l + 1)$ (@eq:hyd-bottom). So the ground state must have $l = 0$.
- Close to the proton $u$ goes as $\rho^{\,l + 1}$, and far away it falls as $e^{-\kappa\rho}$. The product of the two is an exact state for $\kappa = 1/(l + 1)$ (@eq:hyd-top).
- The ground state is $\psi = e^{-r/a}/\sqrt{\pi a^3}$ (@eq:hyd-ground). It has a sharp peak at the proton.
- The electron does not fall in, because a narrow cloud costs too much kinetic energy. This cost grows as $1/b^2$, and the gain from the attraction only as $2/b$ (@eq:hyd-size).
- All other states come from a series between the two ends. Each coefficient gives the next one (@eq:hyd-recursion).
- If the series does not end, the function grows as $e^{+\kappa\rho}$ far away, and it is no state (@fig:hyd-runaway).
- The series ends only for $\kappa = 1/n$. So the levels are $-E_\mathrm{R}/n^2$, as in Bohr's theory, and $l$ goes from 0 to $n - 1$ (@thm:hyd-levels).
- The number $n - l - 1$ counts the nodes on the way out, and $l$ counts the lines of zero on a ball. The whole numbers come from nodes, and nobody puts them in by hand.
- Above zero every energy is allowed. There the electron is free.
- The level $n$ has $n^2$ states, and $2n^2$ with the spin (@eq:hyd-squares).
- The states with different $m_l$ share an energy because the force points to a centre. The states with different $l$ share it because the force goes as $1/r^2$. The second reason also closes the ellipse of a planet (@fig:hyd-ellipses).
- In sodium the attraction is stronger close to the centre. The levels then lie at $-1/(n - \delta)^2$, and the quantum defect $\delta$ is largest for $l = 0$ (@eq:hyd-defect).
- The density at a point is largest at the proton. The chance in a shell is largest at $r = a$ (@eq:hyd-shell). In the ground state the electron is inside $a$ in 32 of 100 measurements (@eq:hyd-share).
- The size of the states grows as $n^2$ (@eq:hyd-mean-r). For $l = n - 1$ the most likely distance is Bohr's radius $n^2a$.
- An s electron is found both farther out and closer in than the other electrons of its level (@fig:hyd-shells).
- An atomic orbital is the wave function of one electron. A cut shows $n - 1$ borders where $\psi$ is zero: $n - l - 1$ circles and $l$ straight lines (@fig:hyd-cuts).
- A cut hides what lies outside it, a cloud of dots hides the sign, and a surface hides the nodes inside (@tbl:hyd-pictures). The edge of a drawn surface is a choice.
- In every state with a sharp energy the attraction gives twice the energy of the level, and the motion takes half of it back: $\langle U\rangle = -2\langle T\rangle$ (@eq:hyd-balance).
- The mean of $1/\rho$ is $1/n^2$. The mean of $1/\rho^2$ is $2/n^3(2l + 1)$ (@eq:hyd-one-over-square).
- All atoms with two particles have the same picture. Only the scales of length and energy differ (@eq:hyd-scales). For charges $\pm e$ the size times the binding energy is $\qty{0.72}{eV.nm}$ (@eq:hyd-size-energy).
- The momenta in the ground state have the density $\propto 1/(1 + q^2)^4$ (@eq:hyd-momentum). Experiments that knock the electron out confirm the curve (@fig:hyd-momentum). The density is highest at the momentum zero. The most frequent size is $0.58\,\hbar/a$, and Bohr's momentum $\hbar/a$ is the root of the mean square.
- The measured levels agree with $1/n^2$ to about one part in $10^5$. They lie a little deeper, and the gap falls about as $1/n^3$ (@tbl:hyd-lab-result). The likely cause is the speed of the electron.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $M$ | mass of the whole atom | @sec:hyd-one-particle |
| $X$ | place of the centre of mass | @sec:hyd-one-particle |
| $x$ | difference of the places of two particles | @sec:hyd-one-particle |
| $\mu$ | reduced mass | @sec:hyd-one-particle |
| $\psi$ | wave function of the arrow from the proton to the electron | @sec:hyd-one-particle |
| $l$ | orbital quantum number | @sec:hyd-one-particle |
| $u$ | distance $r$ times the part of the wave function that depends on it | @sec:hyd-one-particle |
| $a$ | unit of length of the hydrogen atom, $\qty{52.95}{pm}$ | @sec:hyd-one-particle |
| $E_\mathrm{R}$ | unit of energy of the hydrogen atom, $\qty{13.598}{eV}$ | @sec:hyd-one-particle |
| $\rho$ | distance in units of $a$ | @sec:hyd-one-particle |
| $\varepsilon$ | energy in units of $E_\mathrm{R}$ | @sec:hyd-one-particle |
| $a_0$ | Bohr radius | @sec:hyd-one-particle |
| $\kappa$ | constant of the tail, $\sqrt{-\varepsilon}$ | @sec:hyd-ends |
| $N$ | factor that normalizes the ground state | @sec:hyd-ends |
| $b$ | size of a cloud in units of $a$ | @sec:hyd-ends |
| $E$ | energy of a cloud of the size $b$ in units of $E_\mathrm{R}$; elsewhere the energy of a state | @sec:hyd-ends |
| $c_k$ | coefficient of $\rho^k$ in the series | @sec:hyd-series |
| $g$ | power series between the two ends of $u$ | @sec:hyd-series |
| $k$ | number of a term of the series | @sec:hyd-series |
| $n$ | principal quantum number | @sec:hyd-series |
| $E_n$ | level of hydrogen with the number $n$ | @sec:hyd-series |
| $m_l$ | magnetic quantum number | @sec:hyd-counting |
| $\beta$ | strength of an extra attraction close to the centre | @sec:hyd-counting |
| $\delta$ | quantum defect | @sec:hyd-counting |
| $P$ | probability to find the electron inside a ball | @sec:hyd-radial |
| $R$ | part of the wave function that depends on the distance | @sec:hyd-radial |
| $T$ | kinetic energy; $\langle T\rangle$ is its mean | @sec:hyd-means |
| $U$ | potential energy; $\langle U\rangle$ is its mean | @sec:hyd-means |
| $v$ | speed of the electron, as the root of the mean square | @sec:hyd-means |
| $\alpha$ | fine-structure constant in $v = \alpha c$; in @exr:hyd-bell the constant of a bell | @sec:hyd-means |
| $Z$ | charge of the nucleus in units of $e$ | @sec:hyd-relatives |
| $\Phi$ | wave function of the momentum | @sec:hyd-momentum |
| $q$ | momentum in units of $\hbar/a$ | @sec:hyd-momentum |
| $p_0$ | momentum of an electron of the beam | @sec:hyd-momentum |
| $\varphi$ | angle by which one detector is turned around the beam | @sec:hyd-momentum |
| $T_n$ | depth of the level $n$ as a wave number | @sec:hyd-levels-lab |
| $R_\mathrm{H}$, $R_\mathrm{D}$ | Rydberg constants of hydrogen and deuterium | @sec:hyd-levels-lab |
| $m$ | number of the lower level of a line | @sec:hyd-levels-lab |
| $G_m$ | gap between the measured and the calculated depth of the level $m$ | @sec:hyd-levels-lab |
