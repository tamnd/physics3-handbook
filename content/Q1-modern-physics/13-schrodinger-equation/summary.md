---
title: Summary
---

- An equation for matter waves. A free particle has the plane wave $\Psi = Ae^{i(kx - \omega t)}$ with $p = \hbar k$ and $E = \hbar\omega$ (@eq:sch-plane). Its derivatives turn $E = p^2/(2m)$ into the free equation @eq:sch-free: the energy becomes $i\hbar\,\partial/\partial t$ and the momentum $-i\hbar\,\partial/\partial x$. With a potential energy $U(x)$ this gives the Schrödinger equation @eq:sch-schrodinger, for one slow particle without spin in a real $U$ (@law:sch-schrodinger). The equation is a guess that its predictions test, not a derivation. It is linear, so sums of solutions with complex factors are solutions (@eq:sch-superposition). A real solution cannot change in time, so the wave function that moves is complex. An electron of $\qty{10.0}{eV}$ has $k = \qty{1.620e10}{m^{-1}}$, $\lambda = \qty{0.388}{nm}$, and a value of $\Psi$ that turns once in $\qty{0.414}{fs}$ (@ex:sch-electron-10).
- The meaning of the wave function. By Born's rule, $|\Psi|^2\,\mathrm{d}x$ is the probability of finding the particle between $x$ and $x + \mathrm{d}x$ (@eq:sch-born). The probabilities over the whole line add up to 1, and this normalization fixes the size of $\Psi$ up to a factor $e^{i\alpha}$ (@eq:sch-norm). A plane wave cannot be normalized. The probability in an interval is the area under $|\Psi|^2$ (@eq:sch-interval), and the mean of many measured places is $\langle x\rangle = \int x|\Psi|^2\,\mathrm{d}x$ (@eq:sch-mean). The parabola $\sqrt{30/L^5}\,x(L - x)$ between two walls puts the particle in the left quarter with the probability $53/512 = 0.104$ (@ex:sch-parabola).
- Stationary states. When $U$ depends on the place only, $\Psi = \psi(x)\,e^{-iEt/\hbar}$ solves the equation if $\psi$ solves the time-independent equation @eq:sch-tise (@der:sch-separate). The density $|\psi|^2$ of such a state does not change in time (@thm:sch-stationary), which is Bohr's stationary state in a new form. The time-independent equation is an eigenvalue problem $\hat{H}\psi = E\psi$ (@eq:sch-eigen), and for a held particle only some values of $E$ give a normalizable $\psi$. Where $E > U$, $\psi$ oscillates, and where $E < U$, it bends away from the axis and dies away as $e^{-\kappa x}$ (@eq:sch-curvature, @eq:sch-kappa). At a finite step $\psi$ and its slope are continuous, and at an infinite wall $\psi = 0$. An electron of $\qty{1.0}{eV}$ under a step of $\qty{5.0}{eV}$ has a tail with $1/\kappa = \qty{0.098}{nm}$ (@ex:sch-step-tail).
- The particle in a box. Between two infinite walls a distance $L$ apart, $\psi_n = \sqrt{2/L}\,\sin(n\pi x/L)$ and $E_n = n^2h^2/(8mL^2)$ for $n = 1, 2, 3, \ldots$ (@thm:sch-box). The states are normalized and orthogonal. The state $n$ has $n - 1$ nodes, and the levels go as $1/L^2$ and $1/m$. The lowest energy $E_1$ is not zero: it is the zero-point energy of the box. An electron in a box of $\qty{1.0}{nm}$ has $E_1 = \qty{0.376}{eV}$, and the jump from 2 to 1 gives light of $\qty{1099}{nm}$ (@ex:sch-box-electron). A neutron in a box of $\qty{10}{fm}$ has $E_1 = \qty{2.05}{MeV}$ (@ex:sch-neutron-nucleus). The lowest state puts the particle in the middle third with the probability $0.609$ (@ex:sch-middle-third). The sum of the two lowest states sloshes from side to side with the period $h/(E_2 - E_1)$, $\qty{3.67}{fs}$ in a box of $\qty{1.0}{nm}$ (@eq:sch-two-mean). A bead of $\qty{1.0}{g}$ in a box of $\qty{1.0}{cm}$ sits at $n = 3.0 \times 10^{26}$. Its levels and the humps of $|\psi_n|^2$ are far too close to be seen.
- Finite wells and tunnelling. In a potential well with walls of finite height $U_0$, the wave dies away outside as $e^{-\kappa|x|}$, and each level lies below the level of the box. An electron in a well $\qty{1.0}{nm}$ wide and $\qty{5.0}{eV}$ deep has four levels, from $\qty{0.272}{eV}$ to $\qty{4.059}{eV}$. The count is the smallest whole number above $L\sqrt{8mU_0}/h$. The shooting method steps the equation across any well and finds the levels by trial (@eq:sch-shoot). Through a barrier with $\kappa a \gg 1$, $T \approx 16(E/U_0)(1 - E/U_0)\,e^{-2\kappa a}$ (@eq:sch-tunnel). An electron of $\qty{1.0}{eV}$ passes a barrier $\qty{2.0}{eV}$ high and $\qty{1.0}{nm}$ wide with $T = 1.4 \times 10^{-4}$ (@ex:sch-tunnel-electron). Gamow's $T \approx e^{-2G}$ (@eq:sch-gamow) gives the half-lives of six isotopes of polonium over 14 powers of ten, each within a factor of 1.4 to 22 (@ex:sch-gamow). The current of a tunnelling microscope falls by a factor of 8.8 for each $\qty{0.1}{nm}$ added to the gap.
- Boxes in nature. $N$ electrons fill the lowest $N/2$ levels of a box two by two, and the first band lies at $\lambda = 8mcL^2/(h(N + 1))$ (@eq:sch-dye). Kuhn's dye with $N = 8$ gives $\qty{453}{nm}$, against the measured $\qty{445}{nm}$ (@ex:sch-cyanine). The four cyanines of @xp:sch-kuhn-dyes ask for boxes that grow by $\qty{0.251}{nm}$ for each unit $\mathrm{CH{=}CH}$, the length of the unit to 1 percent. For β-carotene the box gives $\qty{1497}{nm}$, against $\qty{451}{nm}$, because its bonds alternate and open a gap. Dots of cadmium selenide follow the fit of Yu (@eq:sch-yu): a peak at $\qty{550}{nm}$ needs $D = \qty{3.04}{nm}$ (@ex:sch-dot-550). The energy of the peak above the gap grows about as $D^{-1.26}$, not as $D^{-2}$.
- Two more results. The oscillator has the levels $(n + \frac{1}{2})\hbar\omega$ (@eq:sch-oscillator): Planck's equal steps with the zero-point energy $\frac{1}{2}\hbar\omega$ below them. The spring of HCl absorbs at $\qty{3.343}{\micro m}$, against the measured $\qty{3.465}{\micro m}$ (@ex:sch-hcl). In hydrogen, $\psi = e^{-r/a}$ solves the equation for $a = a_0$ with $E = \qty{-13.606}{eV}$ (@eq:sch-h-check), Bohr's lowest level without an orbit. The probability per unit distance peaks at $a_0$, with 32 percent inside it (@eq:sch-h-radial). Q2 adds the waves that depend on angles, angular momentum, spin and the operators.
- Lab: the colour of carrots. The absorbance is $A = \log_{10}(I_0/I)$ (@eq:sch-absorbance). In the simulated record of @lab:sch-carrot-colour the band of carrot oil peaks at $\qty{455.4(11)}{nm}$, and the second teaspoon multiplies the absorbance by $1.965 \pm 0.014$, against the 1.96 that the law of Beer and Lambert gives for twice the pigment in a little more oil. The box with $N = 22$ that gives this peak is $\qty{1.782}{nm}$ long, 55 percent of Kuhn's box.
- Misconceptions. $\Psi$ is not a wave in a material, and only $|\Psi|^2$ is measured. The lowest state of a box does not move, and its energy is not zero. Born's rule gives no path across a node. In tunnelling the energy is the same on both sides of the barrier. The equation was guessed and is accepted because its predictions pass their tests.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Psi$ | the wave function, a function of the place and the time | @sec:sch-equation |
| $A$ | the amplitude of a plane wave; in Section 4, the factor of the sine in a box; in Section 8, the absorbance | @sec:sch-equation |
| $k$ | the wave number | @sec:sch-equation |
| $\omega$ | the angular frequency | @sec:sch-equation |
| $p$ | the momentum of the particle | @sec:sch-equation |
| $E$ | the energy of the particle | @sec:sch-equation |
| $\hbar$ | the reduced Planck constant, $h/2\pi$ | @sec:sch-equation |
| $T$ | the period of the turning of $\Psi$; in Section 4, the period $h/(E_2 - E_1)$ of a sum of two states; in Section 5, the transmission of a barrier | @sec:sch-equation |
| $m$ | the mass of the particle | @sec:sch-equation |
| $U$ | the potential energy of the particle | @sec:sch-equation |
| $c_1$, $c_2$ | complex numbers that multiply two solutions | @sec:sch-equation |
| $m_\mathrm{e}$ | the mass of the electron | @sec:sch-equation |
| $P$ | a probability; in Section 7, $P(r)$, the probability per unit distance from the proton | @sec:sch-born |
| $N$ | a constant of normalization; in Section 6, the number of π electrons | @sec:sch-born |
| $\alpha$ | a phase angle | @sec:sch-born |
| $a$ | the lower end of an interval; in Section 5, the width of a barrier; in Section 7, a length in the trial wave of hydrogen | @sec:sch-born |
| $b$ | the upper end of an interval; in the exercises, a length; in Section 5, the distance where the alpha particle leaves the wall; in Section 7, the length $\sqrt{\hbar/(m\omega)}$ of an oscillator | @sec:sch-born |
| $\langle x\rangle$ | the mean position | @sec:sch-born |
| $L$ | the distance between the walls of a box | @sec:sch-born |
| $\psi$ | the part of a stationary state that depends on the place | @sec:sch-stationary |
| $f$ | the part of a stationary state that depends on the time | @sec:sch-stationary |
| $\hat{H}$ | the Hamiltonian, the operator of the energy | @sec:sch-stationary |
| $\kappa$ | the rate at which $\psi$ dies away where $E < U$ | @sec:sch-stationary |
| $U_0$ | the height of a step, or a constant added to the potential energy; in Section 5, the height of the walls of a well or of a barrier | @sec:sch-stationary |
| $n$ | the number of a state of a box; in Section 7, of an oscillator or of hydrogen | @sec:sch-box |
| $\psi_n$ | the state number $n$ of a box, of a well or of an oscillator | @sec:sch-box |
| $E_n$ | the energy of the state $n$ of a box; in Section 7, of an oscillator or of hydrogen | @sec:sch-box |
| $m_\mathrm{n}$ | the mass of the neutron | @sec:sch-box |
| $\Delta x$ | the standard deviation of the position | @sec:sch-box |
| $\Delta p_x$ | the standard deviation of the momentum along $x$ | @sec:sch-box |
| $G$ | half the exponent $2G$ of tunnelling through a Coulomb wall | @sec:sch-finite-well |
| $R$ | the radius of a nucleus | @sec:sch-finite-well |
| $Z_\mathrm{d}$ | the charge number of the nucleus that stays behind | @sec:sch-finite-well |
| $m_\alpha$ | the mass of the alpha particle | @sec:sch-finite-well |
| $v$ | the speed of the alpha particle inside the nucleus | @sec:sch-finite-well |
| $\lambda$ | the decay constant; in Sections 1, 6 and 8, the wavelength | @sec:sch-finite-well |
| $t_{1/2}$ | the half-life | @sec:sch-finite-well |
| $\phi$ | the work function of a metal | @sec:sch-finite-well |
| $D$ | the diameter of a quantum dot | @sec:sch-nature |
| $Z$ | the charge number of the nucleus | @sec:sch-oscillator-hydrogen |
| $a_0$ | the Bohr radius | @sec:sch-oscillator-hydrogen |
| $r$ | the distance of the electron from the proton | @sec:sch-oscillator-hydrogen |
| $I_0$ | the brightness of light through clean oil | @sec:sch-carrot-lab |
| $I$ | the brightness of light through oil with pigment | @sec:sch-carrot-lab |
