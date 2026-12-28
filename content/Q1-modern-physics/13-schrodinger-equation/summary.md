---
title: Summary
---

- An equation for matter waves. A free particle has the plane wave $\Psi = Ae^{i(kx - \omega t)}$ with $p = \hbar k$ and $E = \hbar\omega$ (@eq:sch-plane). Its derivatives turn $E = p^2/(2m)$ into the free equation @eq:sch-free: the energy becomes $i\hbar\,\partial/\partial t$ and the momentum $-i\hbar\,\partial/\partial x$. With a potential energy $U(x)$ this gives the Schrödinger equation @eq:sch-schrodinger, for one slow particle without spin in a real $U$ (@law:sch-schrodinger). The equation is a guess that its predictions test, not a derivation. It is linear, so sums of solutions with complex factors are solutions (@eq:sch-superposition). A real solution cannot change in time, so the wave function that moves is complex. An electron of $\qty{10.0}{eV}$ has $k = \qty{1.620e10}{m^{-1}}$, $\lambda = \qty{0.388}{nm}$, and a value of $\Psi$ that turns once in $\qty{0.414}{fs}$ (@ex:sch-electron-10).
- The meaning of the wave function. By Born's rule, $|\Psi|^2\,\mathrm{d}x$ is the probability of finding the particle between $x$ and $x + \mathrm{d}x$ (@eq:sch-born). The probabilities over the whole line add up to 1, and this normalization fixes the size of $\Psi$ up to a factor $e^{i\alpha}$ (@eq:sch-norm). A plane wave cannot be normalized. The probability in an interval is the area under $|\Psi|^2$ (@eq:sch-interval), and the mean of many measured places is $\langle x\rangle = \int x|\Psi|^2\,\mathrm{d}x$ (@eq:sch-mean). The parabola $\sqrt{30/L^5}\,x(L - x)$ between two walls puts the particle in the left quarter with the probability $53/512 = 0.104$ (@ex:sch-parabola).
- Stationary states. When $U$ depends on the place only, $\Psi = \psi(x)\,e^{-iEt/\hbar}$ solves the equation if $\psi$ solves the time-independent equation @eq:sch-tise (@der:sch-separate). The density $|\psi|^2$ of such a state does not change in time (@thm:sch-stationary), which is Bohr's stationary state in a new form. The time-independent equation is an eigenvalue problem $\hat{H}\psi = E\psi$ (@eq:sch-eigen), and for a held particle only some values of $E$ give a normalizable $\psi$. Where $E > U$, $\psi$ oscillates, and where $E < U$, it bends away from the axis and dies away as $e^{-\kappa x}$ (@eq:sch-curvature, @eq:sch-kappa). At a finite step $\psi$ and its slope are continuous, and at an infinite wall $\psi = 0$. An electron of $\qty{1.0}{eV}$ under a step of $\qty{5.0}{eV}$ has a tail with $1/\kappa = \qty{0.098}{nm}$ (@ex:sch-step-tail).
- The particle in a box. Between two infinite walls a distance $L$ apart, $\psi_n = \sqrt{2/L}\,\sin(n\pi x/L)$ and $E_n = n^2h^2/(8mL^2)$ for $n = 1, 2, 3, \ldots$ (@thm:sch-box). The states are normalized and orthogonal. The state $n$ has $n - 1$ nodes, and the levels go as $1/L^2$ and $1/m$. The lowest energy $E_1$ is not zero: it is the zero-point energy of the box. An electron in a box of $\qty{1.0}{nm}$ has $E_1 = \qty{0.376}{eV}$, and the jump from 2 to 1 gives light of $\qty{1099}{nm}$ (@ex:sch-box-electron). A neutron in a box of $\qty{10}{fm}$ has $E_1 = \qty{2.05}{MeV}$ (@ex:sch-neutron-nucleus). The lowest state puts the particle in the middle third with the probability $0.609$ (@ex:sch-middle-third). The sum of the two lowest states sloshes from side to side with the period $h/(E_2 - E_1)$, $\qty{3.67}{fs}$ in a box of $\qty{1.0}{nm}$ (@eq:sch-two-mean). A bead of $\qty{1.0}{g}$ in a box of $\qty{1.0}{cm}$ sits at $n = 3.0 \times 10^{26}$. Its levels and the humps of $|\psi_n|^2$ are far too close to be seen.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Psi$ | the wave function, a function of the place and the time | @sec:sch-equation |
| $A$ | the amplitude of a plane wave; in Section 4, the factor of the sine in a box | @sec:sch-equation |
| $k$ | the wave number | @sec:sch-equation |
| $\omega$ | the angular frequency | @sec:sch-equation |
| $p$ | the momentum of the particle | @sec:sch-equation |
| $E$ | the energy of the particle | @sec:sch-equation |
| $\hbar$ | the reduced Planck constant, $h/2\pi$ | @sec:sch-equation |
| $T$ | the period of the turning of $\Psi$; in Section 4, the period $h/(E_2 - E_1)$ of a sum of two states | @sec:sch-equation |
| $m$ | the mass of the particle | @sec:sch-equation |
| $U$ | the potential energy of the particle | @sec:sch-equation |
| $c_1$, $c_2$ | complex numbers that multiply two solutions | @sec:sch-equation |
| $m_\mathrm{e}$ | the mass of the electron | @sec:sch-equation |
| $P$ | a probability | @sec:sch-born |
| $N$ | a constant of normalization | @sec:sch-born |
| $\alpha$ | a phase angle | @sec:sch-born |
| $a$ | the lower end of an interval | @sec:sch-born |
| $b$ | the upper end of an interval; in the exercises, a length | @sec:sch-born |
| $\langle x\rangle$ | the mean position | @sec:sch-born |
| $L$ | the distance between the walls of a box | @sec:sch-born |
| $\psi$ | the part of a stationary state that depends on the place | @sec:sch-stationary |
| $f$ | the part of a stationary state that depends on the time | @sec:sch-stationary |
| $\hat{H}$ | the Hamiltonian, the operator of the energy | @sec:sch-stationary |
| $\kappa$ | the rate at which $\psi$ dies away where $E < U$ | @sec:sch-stationary |
| $U_0$ | the height of a step, or a constant added to the potential energy | @sec:sch-stationary |
| $n$ | the number of a state of a box | @sec:sch-box |
| $\psi_n$ | the state number $n$ of a box | @sec:sch-box |
| $E_n$ | the energy of the state $n$ of a box | @sec:sch-box |
| $m_\mathrm{n}$ | the mass of the neutron | @sec:sch-box |
| $\Delta x$ | the standard deviation of the position | @sec:sch-box |
| $\Delta p_x$ | the standard deviation of the momentum along $x$ | @sec:sch-box |
