---
title: Solutions
---

## Check yourself

::: answer chk:sch-equation
1. For a free particle the whole energy is kinetic, and $E = \hbar\omega$, so the kinetic energy is $\qty{2.0}{eV}$.
2. Yes, since the equation is linear and allows any complex factors. The square $\Psi_1^2$ is not a solution in general.
3. For a real $\Psi$ the left side of @eq:sch-free is imaginary and the right side real. Both must then be zero, so $\partial\Psi/\partial t = 0$ and $\Psi$ does not change.
:::

::: answer chk:sch-born
1. None. Every probability depends on $|\Psi|^2$, and $|e^{i\pi/3}| = 1$.
2. It becomes 4, so the new function is not normalized.
3. The density is symmetric about $L/2$, so the right quarter has the same probability as the left one, $0.104$.
:::

::: answer chk:sch-stationary
1. The value turns at $\omega = E/\hbar$, so once in $h/E = \qty{4.136e-15}{eV.s}/\qty{2.0}{eV} = \qty{2.07}{fs}$.
2. The momentum is $\sqrt{2m_\mathrm{e}(E - U)} = \qty{1.081e-24}{kg.m/s}$, so $\lambda = h/p = \qty{0.613}{nm}$.
3. No. At a finite step both $\psi$ and its slope are continuous, so the graph has no corner.
:::

::: answer chk:sch-box
1. $E_1$ goes as $1/L^2$, so it becomes $1/9$ of its value.
2. Four, since $\psi_n$ has $n - 1$ nodes inside the box.
3. $E_3 - E_2 = (9 - 4)E_1 = 5E_1$.
:::

::: answer chk:sch-finite-well
1. Below. The wave reaches into the walls, so it is a little longer and bends less. In the well of @fig:sch-finite-well the level is $\qty{0.272}{eV}$, against $\qty{0.376}{eV}$ in the box.
2. It is squared, since the exponent doubles.
3. By tunnelling through the wall. The chance at each hit is tiny, about $e^{-33}$ for $^{212}\mathrm{Po}$, but the alpha particle hits the wall about $10^{21}$ times a second.
:::

::: answer chk:sch-nature
1. Six electrons fill the levels 1, 2 and 3, two in each. The weakest jump lifts one from level 3 to level 4.
2. In a cyanine the double bonds can sit in two places with equal right, so all the bonds of the chain are alike and the box is flat. In β-carotene the bonds stay short and long in turn. The bumps of the potential open a gap that the box does not have.
3. Towards the red. A larger dot has lower levels, so it absorbs and glows at longer wavelengths.
:::

::: answer chk:sch-oscillator-hydrogen
1. By $\hbar\omega$, the same for every pair. The wave in the parabola must bend, and bending costs kinetic energy, so the lowest level is $\frac{1}{2}\hbar\omega$.
2. The terms with $1/r$ must cancel, since the energy is a constant. That fixes $a = a_0$. The constant terms that are left give $E$.
3. Most often at $r = a_0$, where $P(r)$ peaks. The density $|\psi|^2$ is largest at the proton, but the shells there are small.
:::

## Problems

::: answer exr:sch-plane-check
(a) $\qty{0.628}{nm}$. (b) $\omega = \qty{5.79e15}{s^{-1}}$, $E = \qty{3.81}{eV}$. (c) $\qty{5.79e5}{m/s}$ and $\qty{1.16e6}{m/s}$. (d) $\qty{1.09}{fs}$.
:::

::: solution exr:sch-plane-check
(a) $\lambda = 2\pi/k = \qty{6.28e-10}{m} = \qty{0.628}{nm}$. (b) By @eq:sch-free, $\omega = \hbar k^2/(2m_\mathrm{e}) = \qty{1.0546e-34}{J.s} \times (\qty{1.00e10}{m^{-1}})^2/(2 \times \qty{9.109e-31}{kg}) = \qty{5.79e15}{s^{-1}}$. The energy is $\hbar\omega = \qty{6.10e-19}{J} = \qty{3.81}{eV}$. (c) $\omega/k = \qty{5.79e5}{m/s}$, and $p/m_\mathrm{e} = \hbar k/m_\mathrm{e} = \qty{1.16e6}{m/s}$, twice the phase velocity, as in @eq:wpk-free. (d) $2\pi/\omega = \qty{1.09e-15}{s} = \qty{1.09}{fs}$.
:::

::: answer exr:sch-linear
(a) Each term solves the equation, and the equation is linear. (b) $\Psi = 2A\cos(kx)\,e^{-i\omega t}$ and $|\Psi|^2 = 4|A|^2\cos^2kx$, zero at $x = \pi/(2k) + j\pi/k$ for whole numbers $j$. (c) Its frequency is $2\omega$, half of the $4\omega$ that its wave number $2k$ needs.
:::

::: solution exr:sch-linear
(a) The first term is the plane wave @eq:sch-plane. The second is the plane wave with $-k$ in place of $k$, and $(-k)^2 = k^2$, so it solves @eq:sch-free under the same condition. By linearity the sum solves it too. (b) Take out the common factor $e^{-i\omega t}$: $\Psi = A(e^{ikx} + e^{-ikx})\,e^{-i\omega t} = 2A\cos(kx)\,e^{-i\omega t}$. Its density is $4|A|^2\cos^2kx$, which does not change in time. It is zero where $\cos kx = 0$, at $kx = \pi/2, 3\pi/2, \ldots$. (c) $\Psi^2 = A^2e^{i(2kx - 2\omega t)}$ is a plane wave with the wave number $2k$ and the angular frequency $2\omega$. To solve @eq:sch-free it would need $\hbar(2k)^2/(2m) = 4\omega$. Its frequency is too small by the factor 2, so it is no solution.
:::

::: answer exr:sch-klein-gordon
(a) $-\hbar^2\,\partial^2\Psi/\partial t^2 = -\hbar^2c^2\,\partial^2\Psi/\partial x^2 + m^2c^4\,\Psi$. (b) $\hbar^2\omega^2 = \hbar^2c^2k^2 + m^2c^4$, so $\omega = \pm\sqrt{c^2k^2 + (mc^2/\hbar)^2}$. (c) $i\hbar\,\partial\phi/\partial t = -(\hbar^2/2m)\,\partial^2\phi/\partial x^2$. (d) Two, the wave and its rate of change, against one.
:::

::: hint exr:sch-klein-gordon
Two time derivatives of the operator turn $E^2$ into $-\hbar^2\,\partial^2/\partial t^2$. For (c), let the time derivative act twice on the product. Then compare the sizes of the three terms: $\partial^2\phi/\partial t^2$ is much smaller than $(mc^2/\hbar)\,\partial\phi/\partial t$.
:::

::: solution exr:sch-klein-gordon
(a) Each $E$ becomes $i\hbar\,\partial/\partial t$, and two of them give $(i\hbar)^2\,\partial^2/\partial t^2 = -\hbar^2\,\partial^2/\partial t^2$. In the same way $p^2$ becomes $-\hbar^2\,\partial^2/\partial x^2$. So $-\hbar^2\,\partial^2\Psi/\partial t^2 = -\hbar^2c^2\,\partial^2\Psi/\partial x^2 + m^2c^4\,\Psi$. (b) The plane wave gives $\hbar^2\omega^2\Psi = \hbar^2c^2k^2\Psi + m^2c^4\Psi$. The square root has two signs, so the equation allows waves with negative frequencies, which would stand for negative energies. (c) Write $M = mc^2/\hbar$. Then $\partial\Psi/\partial t = e^{-iMt}(\partial\phi/\partial t - iM\phi)$ and $\partial^2\Psi/\partial t^2 = e^{-iMt}(\partial^2\phi/\partial t^2 - 2iM\,\partial\phi/\partial t - M^2\phi)$. In the equation the terms $\hbar^2M^2\phi$ and $m^2c^4\phi$ cancel, and the factor $e^{-iMt}$ drops out. What is left is $2i\hbar^2M\,\partial\phi/\partial t - \hbar^2\,\partial^2\phi/\partial t^2 = -\hbar^2c^2\,\partial^2\phi/\partial x^2$. If $\phi$ changes slowly compared with $e^{-iMt}$, the second term on the left is small next to the first. Dropping it and dividing by $2mc^2$ gives @eq:sch-free for $\phi$. The rest energy only adds a fast turning, which no probability shows. (d) With two time derivatives, the equation needs $\Psi$ and $\partial\Psi/\partial t$ at the start, like a string. @eq:sch-free needs only $\Psi$. Schrödinger tried this relativistic equation first, for hydrogen. Its fine structure disagreed with the measured lines, because the equation leaves out the spin, and he set it aside.
:::

::: answer exr:sch-normalize-exp
(a) $N = 1/\sqrt{b}$. (b) $1 - e^{-2} = 0.865$. (c) $\langle x\rangle = 0$.
:::

::: solution exr:sch-normalize-exp
(a) The density $N^2e^{-2|x|/b}$ is symmetric, so $\int|\Psi|^2\,\mathrm{d}x = 2N^2\int_0^\infty e^{-2x/b}\,\mathrm{d}x = 2N^2 \times b/2 = N^2b$. Setting this to 1 gives $N = 1/\sqrt{b}$. (b) $P = (2/b)\int_0^be^{-2x/b}\,\mathrm{d}x = 1 - e^{-2} = 0.865$. (c) The density is the same at $x$ and $-x$, so the contributions of the two sides to @eq:sch-mean cancel, and $\langle x\rangle = 0$.
:::

::: answer exr:sch-ramp
(a) $N = \sqrt{3/L^3}$. (b) $\langle x\rangle = 3L/4$, and $7/8$. (c) $\Psi(L) = NL$ is not zero, but $\Psi$ must be zero at the face of an infinite wall.
:::

::: solution exr:sch-ramp
(a) $N^2\int_0^Lx^2\,\mathrm{d}x = N^2L^3/3 = 1$, so $N = \sqrt{3/L^3}$. (b) $\langle x\rangle = (3/L^3)\int_0^Lx^3\,\mathrm{d}x = 3L/4$. The probability of the left half is $(3/L^3)(L/2)^3/3 = 1/8$, so that of the right half is $7/8$. (c) Inside an infinite wall $\Psi = 0$, and $\Psi$ has no break, so it must be zero at $x = L$ as well (@sec:sch-stationary). This $\Psi$ jumps from $NL$ to zero there.
:::

::: answer exr:sch-node-gauss
(a) $N^2 = 2/(\sqrt{\pi}\,b^3)$. (b) $\langle x\rangle = 0$, where the density is zero. (c) $x = \pm b$. (d) $\mathrm{erf}(1) - 2/(e\sqrt{\pi}) = 0.428$.
:::

::: hint exr:sch-node-gauss
Substitute $x = bs$. Integrate by parts with $s^2e^{-s^2} = s \cdot (se^{-s^2})$, which gives $\int s^2e^{-s^2}\,\mathrm{d}s = -\frac{1}{2}se^{-s^2} + \frac{1}{2}\int e^{-s^2}\,\mathrm{d}s$. Over the whole line, $\int e^{-s^2}\,\mathrm{d}s = \sqrt{\pi}$.
:::

::: solution exr:sch-node-gauss
(a) With $x = bs$, $\int|\Psi|^2\,\mathrm{d}x = N^2b^3\int s^2e^{-s^2}\,\mathrm{d}s$. By the hint, the integral over the whole line is $\sqrt{\pi}/2$, since the term $-\frac{1}{2}se^{-s^2}$ vanishes at both ends. So $N^2b^3\sqrt{\pi}/2 = 1$, and $N^2 = 2/(\sqrt{\pi}\,b^3)$. (b) The density $N^2x^2e^{-x^2/b^2}$ is the same at $x$ and $-x$, so $\langle x\rangle = 0$. There the density is zero: the mean is a place where the particle is never found. (c) The derivative of $x^2e^{-x^2/b^2}$ is $2x(1 - x^2/b^2)\,e^{-x^2/b^2}$, zero at $x = 0$ and at $x = \pm b$. The density is zero at 0 and largest at $\pm b$. (d) By the hint, $\int_{-1}^1s^2e^{-s^2}\,\mathrm{d}s = -e^{-1} + \frac{1}{2}\sqrt{\pi}\,\mathrm{erf}(1)$. Multiplied by $N^2b^3 = 2/\sqrt{\pi}$, this gives $P = \mathrm{erf}(1) - 2/(e\sqrt{\pi}) = 0.8427 - 0.4151 = 0.428$.
:::

::: answer exr:sch-phase-period
(a) $\qty{0.304}{fs}$. (b) $\qty{8.09e-21}{s}$. (c) $\qty{0.405}{fs}$. Only (c) can be measured, as the frequency of the light emitted in a jump between the two states.
:::

::: solution exr:sch-phase-period
(a) $h/|E| = \qty{4.136e-15}{eV.s}/\qty{13.6}{eV} = \qty{3.04e-16}{s} = \qty{0.304}{fs}$. (b) Now $E = \qty{511}{keV} - \qty{13.6}{eV}$, and $h/E = \qty{8.09e-21}{s}$. The turning is $4 \times 10^4$ times faster, and no measurement changes, so neither time is a fact about the atom. (c) By @eq:sch-two-density the density swings with the period $h/(E_2 - E_1) = \qty{4.136e-15}{eV.s}/\qty{10.2}{eV} = \qty{0.405}{fs}$. The difference does not depend on the zero of the energy. The frequency $1/T$ is that of the line of $\qty{122}{nm}$ that hydrogen emits in the jump from the second state to the first.
:::

::: answer exr:sch-step-tail
(a) $\qty{0.195}{nm}$ and $\qty{0.098}{nm}$. (b) $\qty{0.45}{nm}$ and $\qty{0.22}{nm}$. (c) $\qty{4.6}{pm}$, about a tenth of the radius of a small atom.
:::

::: solution exr:sch-step-tail
(a) For $U_0 - E = \qty{1.0}{eV} = \qty{1.602e-19}{J}$, @eq:sch-kappa gives $\kappa = \sqrt{2 \times \qty{9.109e-31}{kg} \times \qty{1.602e-19}{J}}/\qty{1.0546e-34}{J.s} = \qty{5.12e9}{m^{-1}}$, so $1/\kappa = \qty{0.195}{nm}$. For $U_0 - E = \qty{4.0}{eV}$, $\kappa$ is twice as large, and $1/\kappa = \qty{0.098}{nm}$, as in @ex:sch-step-tail. (b) $|\psi|^2$ falls to a hundredth at $\ln 100/(2\kappa)$: $\qty{0.45}{nm}$ and $\qty{0.22}{nm}$. A step four times as high above the energy gives a tail half as long. (c) The mass enters $\kappa$ as $\sqrt{m}$, so $\kappa$ grows by $\sqrt{1836} = 42.8$, and $1/\kappa = \qty{4.6}{pm}$. An atom is about $\qty{0.1}{nm}$ across, so the tail of the proton is about ten times shorter than the radius of a small atom. Heavy particles hardly enter regions where $E < U$.
:::

::: answer exr:sch-oscillator-check
(a) $b^2 = \hbar/(m\omega)$. (b) $E = \frac{1}{2}\hbar\omega$. (c) It is the zero-point energy of Chapter 12, now an exact level.
:::

::: solution exr:sch-oscillator-check
(a) The derivatives are $\psi' = -(x/b^2)\psi$ and $\psi'' = (x^2/b^4 - 1/b^2)\psi$. Put into @eq:sch-tise and divided by $\psi$, the equation reads $-(\hbar^2/2m)(x^2/b^4 - 1/b^2) + \frac{1}{2}m\omega^2x^2 = E$. It must hold at every $x$, so the terms with $x^2$ must cancel: $\hbar^2/(2mb^4) = \frac{1}{2}m\omega^2$, which gives $b^2 = \hbar/(m\omega)$. (b) The constant terms give $E = \hbar^2/(2mb^2) = \frac{1}{2}\hbar\omega$. (c) Chapter 12 found $\frac{1}{2}\hbar\omega$ as the least energy that the uncertainty relation allows, and showed that a Gaussian reaches it (@eq:wpk-zero-point). The Schrödinger equation confirms that this Gaussian is a stationary state, and $\frac{1}{2}\hbar\omega$ its energy.
:::

::: answer exr:sch-box-levels
(a) $\qty{1.50}{eV}$, $\qty{6.02}{eV}$ and $\qty{13.5}{eV}$. (b) $\qty{103}{nm}$, in the far ultraviolet.
:::

::: solution exr:sch-box-levels
(a) The box is half as wide as in @ex:sch-box-electron, so $E_1$ is four times as large: $4 \times \qty{0.37603}{eV} = \qty{1.504}{eV}$. Then $E_2 = 4E_1 = \qty{6.016}{eV}$ and $E_3 = 9E_1 = \qty{13.54}{eV}$. (b) The photon carries $E_3 - E_1 = 8E_1 = \qty{12.03}{eV}$, and $\lambda = hc/(E_3 - E_1) = \qty{1239.8}{eV.nm}/\qty{12.03}{eV} = \qty{103}{nm}$. Air absorbs such light.
:::

::: answer exr:sch-box-widths
(a) See the solution. (b) $0.568\,\hbar$ and $1.67\,\hbar$, both above $\hbar/2$. (c) $L/\sqrt{12} = 0.289\,L$, the value for the classical ball.
:::

::: solution exr:sch-box-widths
(a) The density $(2/L)\sin^2(n\pi x/L)$ is symmetric about $L/2$, so $\langle x\rangle = L/2$. With $u = \pi x/L$, the mean of $x^2$ is $(2L^2/\pi^3)\int_0^\pi u^2\sin^2(nu)\,\mathrm{d}u = L^2\left(\frac{1}{3} - \frac{1}{2n^2\pi^2}\right)$. Subtract $(L/2)^2$ to get $(\Delta x)^2 = L^2\left(\frac{1}{12} - \frac{1}{2n^2\pi^2}\right)$. (b) For $n = 1$, $\Delta x = 0.1808\,L$ and $\Delta x\,\Delta p_x = \pi \times 0.1808\,\hbar = 0.568\,\hbar$. For $n = 2$, $\Delta x = 0.2658\,L$ and the product is $2\pi \times 0.2658\,\hbar = 1.67\,\hbar$. Both are above the bound $\hbar/2$. (c) The second term vanishes, and $\Delta x \to L/\sqrt{12} = 0.289\,L$. A ball equally likely to be anywhere in the box has a flat density $1/L$, whose standard deviation is $L/\sqrt{12}$.
:::

::: answer exr:sch-box-quarter
(a) See the solution. (b) $0.091$, $0.250$ and $0.303$. (c) $1/4$, the classical value: the correspondence principle.
:::

::: solution exr:sch-box-quarter
(a) With $\sin^2\theta = (1 - \cos 2\theta)/2$, $P = (2/L)\int_0^{L/4}\sin^2(n\pi x/L)\,\mathrm{d}x = \frac{1}{4} - \frac{1}{2n\pi}\sin\frac{n\pi}{2}$. (b) For $n = 1$, $P = 1/4 - 1/(2\pi) = 0.091$. For $n = 2$, $\sin\pi = 0$ and $P = 0.250$. For $n = 3$, $\sin(3\pi/2) = -1$ and $P = 1/4 + 1/(6\pi) = 0.303$. (c) The second term falls as $1/n$, so $P \to 1/4$, the value for a classical ball. At large quantum numbers the box gives the classical result, as the correspondence principle of Chapter 8 requires.
:::

::: answer exr:sch-box-sloshing
(a) $\qty{3.67}{fs}$. (b) $0.320\,L$ and $0.680\,L$. (c) $P = \frac{1}{2} + \frac{4}{3\pi}\cos(2\pi t/T)$, between $0.076$ and $0.924$. (d) $\qty{2.73e14}{Hz}$, $\qty{1099}{nm}$.
:::

::: hint exr:sch-box-sloshing
Integrate @eq:sch-two-density over the left half. By the symmetry of $\psi_1^2$ and $\psi_2^2$ about $L/2$, each gives $\frac{1}{2}$ over that half. For the last term use $\sin 2u = 2\sin u\cos u$.
:::

::: solution exr:sch-box-sloshing
(a) $E_2 - E_1 = 3E_1 = \qty{1.128}{eV}$, so $T = h/(E_2 - E_1) = \qty{3.67e-15}{s}$. (b) By @eq:sch-two-mean, $\langle x\rangle$ swings between $L/2 - 16L/(9\pi^2) = 0.320\,L$ and $L/2 + 16L/(9\pi^2) = 0.680\,L$. (c) The first two terms of @eq:sch-two-density give $\frac{1}{2} \times \frac{1}{2} + \frac{1}{2} \times \frac{1}{2} = \frac{1}{2}$ over the left half. For the last, with $u = \pi x/L$, $\int_0^{L/2}\psi_1\psi_2\,\mathrm{d}x = (2/\pi)\int_0^{\pi/2}2\sin^2u\cos u\,\mathrm{d}u = 4/(3\pi) = 0.424$. So $P = \frac{1}{2} + 0.424\cos(2\pi t/T)$, between $0.076$ and $0.924$. (d) The frequency is $1/T = \qty{2.73e14}{Hz}$, and light of that frequency has $\lambda = cT = \qty{1099}{nm}$, the wavelength of @ex:sch-box-electron.
:::

::: answer exr:sch-well-count
(a) 2. (b) 8. (c) 8.
:::

::: solution exr:sch-well-count
The number $L\sqrt{8m_\mathrm{e}U_0}/h$ is $3.65$ for the well of $\qty{1.0}{nm}$ and $\qty{5.0}{eV}$, and it grows as $L\sqrt{U_0}$. (a) Half the width gives $1.82$, so the well holds 2 levels. (b) Twice the width gives $7.29$, so 8 levels. (c) Four times the depth doubles $\sqrt{U_0}$ and gives $7.29$ again, so 8 levels. A well twice as wide and a well four times as deep hold the same number.
:::

::: answer exr:sch-shoot-run
(a) $\qty{1.079}{eV}$, $\qty{0.002}{eV}$ above the level. (b) $\qty{1.078}{eV}$: the error halves. (c) $\qty{0.816}{eV}$, against $\qty{1.504}{eV}$ in the box.
:::

::: solution exr:sch-shoot-run
(a) At $\qty{0.8}{eV}$ and $\qty{1.3}{eV}$ the end of the wave shoots off on opposite sides, so a level lies between them. Forty halvings give $\qty{1.0791}{eV}$. The exact level is $\qty{1.0774}{eV}$, so the program is $\qty{0.0017}{eV}$ too high. The second derivative on a grid is only close to the true one. (b) With $h = \qty{0.0005}{nm}$ and 6000 steps the program gives $\qty{1.0782}{eV}$, and the error halves. (c) With `U = 0.0 if 0 < x < 0.5 else 5.0` the program gives $\qty{0.816}{eV}$; the exact level is $\qty{0.814}{eV}$. The box of $\qty{0.50}{nm}$ has $E_1 = 4 \times \qty{0.376}{eV} = \qty{1.504}{eV}$. The narrow well lets more of the wave into the walls, so its level lies far below that of the box.
:::

::: answer exr:sch-barrier-energy
(a) $\kappa = \qty{3.62e9}{m^{-1}}$, $\kappa a = 3.62$. (b) $T = 2.1 \times 10^{-3}$. (c) By a factor of 15.
:::

::: solution exr:sch-barrier-energy
(a) Now $U_0 - E = \qty{0.50}{eV}$, and $\kappa = \sqrt{2m_\mathrm{e}(U_0 - E)}/\hbar = \qty{3.62e9}{m^{-1}}$. So $\kappa a = 3.62$, large enough for an estimate. (b) $e^{-2\kappa a} = 7.14 \times 10^{-4}$, and the factor in front is $16 \times 0.75 \times 0.25 = 3$. So $T = 2.14 \times 10^{-3}$, and the full solution gives the same to three figures. (c) $2.14 \times 10^{-3}/1.42 \times 10^{-4} = 15$. The exponent fell from $10.2$ to $7.2$, and that sets nearly all of the change.
:::

::: answer exr:sch-stm-gap
Within $\qty{0.92}{pm}$, about $1/270$ of an atom.
:::

::: solution exr:sch-stm-gap
The current goes as $e^{-2\kappa a}$, so a small change $\delta a$ changes it by the fraction $2\kappa\,\delta a$. With $1/\kappa = \qty{0.092}{nm}$, a fraction of 0.02 needs $\delta a = 0.02/(2\kappa) = \qty{9.2e-4}{nm} = \qty{0.92}{pm}$. That is $1/270$ of $\qty{0.25}{nm}$. The microscope sees heights far smaller than an atom.
:::

::: answer exr:sch-gamow-u238
$R = \qty{9.3}{fm}$, $b = \qty{60.7}{fm}$, $2G = 88.7$, $t_{1/2} = 9.9 \times 10^9$ years, 2.2 times the measured value.
:::

::: hint exr:sch-gamow-u238
With $x = R/b$ the integral of @eq:sch-gamow is $2G = (2b/\hbar)\sqrt{2m_\alpha E}\,\bigl[\arccos\sqrt{x} - \sqrt{x(1 - x)}\bigr]$. Use $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$ and $m_\alpha c^2 = \qty{3727.4}{MeV}$.
:::

::: solution exr:sch-gamow-u238
The radius is $R = \qty{1.2}{fm} \times (234^{1/3} + 4^{1/3}) = \qty{9.30}{fm}$, and the wall is met again at $b = 2 \times 90 \times \qty{1.440}{MeV.fm}/\qty{4.270}{MeV} = \qty{60.7}{fm}$. So $x = 0.153$, and the bracket is $1.1686 - 0.3602 = 0.8084$. With $\sqrt{2m_\alpha E} = \qty{178.4}{MeV}/c$ and $\hbar c = \qty{197.33}{MeV.fm}$, $2G = 2 \times \qty{60.7}{fm} \times 178.4 \times 0.8084/\qty{197.33}{fm} = 88.7$. The speed is $v = \sqrt{2E/m_\alpha} = 0.0479\,c$, so the alpha particle hits the wall $v/(2R) = \qty{7.7e20}{s^{-1}}$ times a second. Then $\lambda = \qty{7.7e20}{s^{-1}} \times e^{-88.7} = \qty{2.2e-18}{s^{-1}}$, and $t_{1/2} = \ln 2/\lambda = \qty{3.1e17}{s} = 9.9 \times 10^9$ years. That is 2.2 times the measured value, within the factors of 1.4 to 22 of the polonium isotopes. The exponent is 2.7 times that of $^{212}\mathrm{Po}$, and the half-life is 24 powers of ten longer.
:::

::: answer exr:sch-dye-ten
(a) $E_1 = \qty{0.195}{eV}$, and the jump from 5 to 6 is $11E_1 = \qty{2.14}{eV}$. (b) $\qty{579}{nm}$; it absorbs yellow light.
:::

::: solution exr:sch-dye-ten
(a) $L = 10 \times \qty{0.139}{nm} = \qty{1.39}{nm}$, so $E_1 = h^2/(8m_\mathrm{e}L^2) = \qty{0.1946}{eV}$. Ten electrons fill the levels 1 to 5. The jump from 5 to 6 takes $(36 - 25)E_1 = 11E_1 = \qty{2.141}{eV}$. (b) $\lambda = hc/\Delta E = \qty{1239.8}{eV.nm}/\qty{2.141}{eV} = \qty{579}{nm}$. The dye absorbs yellow light, and the light that is left looks blue to violet. Two more electrons and two more bonds moved the band from $\qty{453}{nm}$ to $\qty{579}{nm}$.
:::

::: answer exr:sch-dye-fit
(a) $\qty{0.815}{nm}$, $\qty{1.066}{nm}$, $\qty{1.316}{nm}$, $\qty{1.570}{nm}$. (b) $L_0 = \qty{0.814}{nm}$, $s = \qty{0.251}{nm}$, residuals within $\qty{0.0015}{nm}$. (c) $\qty{728}{nm}$.
:::

::: solution exr:sch-dye-fit
(a) $L = \sqrt{\lambda h(N + 1)/(8m_\mathrm{e}c)}$ with $N + 1 = 7$, 9, 11 and 13 gives $\qty{0.8152}{nm}$, $\qty{1.0656}{nm}$, $\qty{1.3159}{nm}$ and $\qty{1.5698}{nm}$. (b) With $\bar{k} = 1.5$ the least-squares slope is $s = \sum(k - \bar{k})(L - \bar{L})/\sum(k - \bar{k})^2 = \qty{0.2514}{nm}$, and $L_0 = \bar{L} - s\bar{k} = \qty{0.8145}{nm}$. The residuals are $+0.0007$, $-0.0003$, $-0.0015$ and $+0.0011$ in nanometres. (c) For $k = 4$, $L = \qty{1.820}{nm}$ and $N = 14$, so $\lambda = 8m_\mathrm{e}cL^2/(15h) = \qty{728}{nm}$, at the far red end of the visible.
:::

::: answer exr:sch-dot-colour
(a) $\qty{2.56}{nm}$ and $\qty{4.58}{nm}$. (b) $\qty{0.644}{eV}$ and $\qty{0.326}{eV}$.
:::

::: solution exr:sch-dot-colour
(a) Put $\lambda = 520$ and $\lambda = 600$ into @eq:sch-yu: $D = \qty{2.56}{nm}$ and $D = \qty{4.58}{nm}$. (b) The peak photons carry $\qty{1239.8}{eV.nm}/\qty{520}{nm} = \qty{2.384}{eV}$ and $\qty{2.066}{eV}$. Less the gap of $\qty{1.74}{eV}$, that is $\qty{0.644}{eV}$ and $\qty{0.326}{eV}$. The dot 1.8 times larger has half the energy above the gap, not a third as $1/D^2$ would give.
:::

::: answer exr:sch-polyene-gap
(a) $\Delta E = h^2/(8ml^2(N + 1))$. (b) $E_\mathrm{g} = \qty{1.92}{eV}$. (c) $\qty{216}{nm}$ and $\qty{489}{nm}$, within 3 percent.
:::

::: hint exr:sch-polyene-gap
Put $L = (N + 1)l$ into @eq:sch-dye. The jump of β-carotene is $hc/\qty{451}{nm}$, and the box with $N = 22$ by itself gives $\qty{1497}{nm}$.
:::

::: solution exr:sch-polyene-gap
(a) With $L = (N + 1)l$, $\Delta E = h^2(N + 1)/(8m(N + 1)^2l^2) = h^2/(8ml^2(N + 1))$. A longer chain has a smaller jump, without limit. (b) For $N = 22$ the box gives $\qty{1239.8}{eV.nm}/\qty{1497}{nm} = \qty{0.8282}{eV}$, and the band gives $\qty{1239.8}{eV.nm}/\qty{451}{nm} = \qty{2.749}{eV}$. So $E_\mathrm{g} = \qty{1.921}{eV}$. (c) The box part scales as $23/(N + 1)$. For butadiene it is $\qty{0.8282}{eV} \times 23/5 = \qty{3.810}{eV}$, so $\Delta E = \qty{5.731}{eV}$ and $\lambda = \qty{216}{nm}$, against $\qty{217}{nm}$. For dehydrolycopene it is $\qty{0.614}{eV}$, so $\Delta E = \qty{2.535}{eV}$ and $\lambda = \qty{489}{nm}$, 3 percent short of $\qty{504}{nm}$. The other five polyenes of the table also come out within 3 percent. As the chain grows, the jump falls towards $E_\mathrm{g}$, and the bands level off near $\qty{645}{nm}$.
:::

::: answer exr:sch-oscillator-first
(a) $E = \frac{3}{2}\hbar\omega$. (b) One, at $x = 0$. (c) It is @eq:sch-oscillator with $n = 1$.
:::

::: solution exr:sch-oscillator-first
(a) Let $g = e^{-x^2/(2b^2)}$. Then $\psi_1' = (1 - x^2/b^2)g$ and $\psi_1'' = (-3x/b^2 + x^3/b^4)g = (x^2/b^4 - 3/b^2)\psi_1$. Put into @eq:sch-tise and divided by $\psi_1$, the equation reads $-(\hbar^2/2m)(x^2/b^4 - 3/b^2) + \frac{1}{2}m\omega^2x^2 = E$. The terms with $x^2$ cancel for the same $b^2 = \hbar/(m\omega)$ as in @exr:sch-oscillator-check. The constant terms give $E = 3\hbar^2/(2mb^2) = \frac{3}{2}\hbar\omega$. (b) $\psi_1$ is zero only at $x = 0$, so it has one node. (c) $(1 + \frac{1}{2})\hbar\omega = \frac{3}{2}\hbar\omega$, one step $\hbar\omega$ above the lowest level.
:::

::: answer exr:sch-radial
(a) and (b) follow from the chain rule; (c) $(1/r)(r\psi)'' = (1/r)(2\psi' + r\psi'') = \psi'' + (2/r)\psi'$.
:::

::: solution exr:sch-radial
(a) By the chain rule, $\partial\psi/\partial x = \psi'\,x/r$. A second derivative acts on $\psi'$ and on $x/r$. The first gives $\psi''\,x^2/r^2$. The second gives $\psi'\,\partial(x/r)/\partial x = \psi'(1/r - x^2/r^3)$, since $\partial(1/r)/\partial x = -x/r^3$. (b) The terms along $y$ and $z$ have $y$ and $z$ in place of $x$. With $x^2 + y^2 + z^2 = r^2$ the sum is $\psi'' + (3/r - 1/r)\psi' = \psi'' + (2/r)\psi'$. (c) $(r\psi)' = \psi + r\psi'$ and $(r\psi)'' = 2\psi' + r\psi''$. Divided by $r$ this is $\psi'' + (2/r)\psi'$.
:::

::: answer exr:sch-h-shells
(a) The integral is $\frac{1}{2} \times 2 = 1$. (b) $5e^{-2} = 0.677$ beyond $a_0$, and $13e^{-4} = 0.238$ beyond $2a_0$.
:::

::: solution exr:sch-h-shells
(a) Let $u = 2r/a_0$, so $r = a_0u/2$ and $\mathrm{d}r = a_0\,\mathrm{d}u/2$. Then $P(r)\,\mathrm{d}r = \frac{1}{2}u^2e^{-u}\,\mathrm{d}u$, and with $X = 0$ the integral gives $\frac{1}{2} \times 2 = 1$. (b) Beyond the distance $R$ the probability is $\frac{1}{2}(X^2 + 2X + 2)e^{-X}$ with $X = 2R/a_0$. For $R = a_0$, $X = 2$ and the probability is $5e^{-2} = 0.677$, so 32 percent lie inside $a_0$, as in @sec:sch-oscillator-hydrogen. For $R = 2a_0$, $X = 4$ and the probability is $13e^{-4} = 0.238$. The electron is found beyond twice the Bohr radius in nearly a quarter of all measurements.
:::

::: answer exr:sch-he-ion
(a) $a = \qty{0.0265}{nm}$, $E = \qty{-54.42}{eV}$. (b) $\qty{54.415}{eV}$, $\qty{0.002}{eV}$ below the measured value.
:::

::: solution exr:sch-he-ion
(a) With $2e^2$ in place of $e^2$ in @eq:sch-h-check, the terms with $1/r$ cancel for $a = a_0/2 = \qty{0.0265}{nm}$. The constant terms give $E = -\hbar^2/(2m_\mathrm{e}a^2) = -4 \times \qty{13.606}{eV} = \qty{-54.42}{eV}$. (b) $E$ is proportional to the mass, so the reduced mass gives $\qty{54.4228}{eV}/(1 + 1/7294.3) = \qty{54.415}{eV}$. The measured $\qty{54.418}{eV}$ [@kramida2026] is $\qty{0.002}{eV}$ higher, 0.005 percent. The small rest comes from relativity and other small effects that this equation leaves out.
:::

::: answer exr:sch-lab-extract
(a) $\qty{0.031}{mg}$. (b) $\qty{1.6}{mg}$. (c) About 39 percent.
:::

::: solution exr:sch-lab-extract
(a) Across $\qty{1}{cm}$, $A = 0.529/6.5 = 0.0814$. By the law of Beer and Lambert the mass is $0.0814/2592 \times \qty{1}{g} = \qty{3.14e-5}{g}$, $\qty{0.031}{mg}$ in $\qty{100}{mL}$. (b) The teaspoon was diluted $255/5 = 51$ times, so the orange oil holds $51 \times \qty{0.0314}{mg} = \qty{1.60}{mg}$ in $\qty{100}{mL}$. (c) The $\qty{100}{mL}$ of oil took $\qty{1.60}{mg}$ of the $\qty{4.14}{mg}$ in the carrot, about 39 percent. The readings are simulated, so this fraction comes from the model; with your own readings it tells how well your extraction worked.
:::
