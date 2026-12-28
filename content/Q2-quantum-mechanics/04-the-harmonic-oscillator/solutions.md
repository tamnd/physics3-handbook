---
title: Solutions
---

## Check yourself

::: answer chk:qho-everywhere
1. For small $x$, $1 - \cos qx \approx \frac12q^2x^2$. So $k = \qty{3}{eV} \times q^2 = 3 \times 400 = \qty{1200}{eV/nm^2}$.
2. The first one. Its reduced mass is $m/2$. In the second molecule the heavy atom hardly moves, and the reduced mass is close to $m$. The first one swings faster by the factor $\sqrt2$.
3. Near the bond length this is true. Farther out the well opens to the right, and its slope gets smaller again. The slope is the force, so the bond pulls back less and less. With enough energy it breaks.
:::

::: answer chk:qho-equation
1. The frequency goes with $\sqrt k$, so it doubles, and so does the zero-point energy. $x_0$ goes with $1/\sqrt\omega$. It shrinks by $\sqrt2$, to 0.71 of its old size.
2. $e^{-x^2/(2x_0^2)} = e^{-1}$ at $x = \sqrt2\,x_0$, so $x_0 = \qty{9.9}{nm}$. Then $\hbar\omega = \hbar^2/(m_\mathrm{e}x_0^2) = 0.0762/98 = \qty{0.78}{meV}$, and $E_0 = \qty{0.39}{meV}$.
3. For example: at absolute zero the molecule has given away all the energy that it can. The swing of its atoms still has $\qty{0.135}{eV}$, and the length of the bond has a spread of $\qty{3.4}{pm}$.
:::

::: answer chk:qho-series
1. $n = 4$. It has four nodes, it is even, and the highest power is $\xi^4$.
2. It is a solution, but not a state, because it does not come back to zero. The levels next to it are 6.5 and 7.5.
3. The even chain ends, but the odd one does not end at this energy. So far out the curve runs away like $e^{\xi^2/2}$. A small coefficient only delays it. It goes down on the right and up on the left, because $a_3$ and all later odd coefficients are negative.
:::

::: answer chk:qho-states
1. Six bumps have five nodes between them, so $n = 5$. The energy is $5.5\,\hbar\omega$, and the turning points are at $\pm\sqrt{11}\,x_0 = \pm3.3\,x_0$.
2. In a state with one sharp energy nothing runs to and fro. The density stands still. And where something does swing on a spring, it always needs the same period, whatever its energy is.
3. After a quarter its mean position is in the middle, after a half it is on the left, after a whole period it is back. For the half and the whole period even the shape is known for every packet: first the mirror image, then the start itself. After a quarter the shape can be a different one.
:::

::: answer chk:qho-ladder
1. $\hat{a}^\dagger\hat{a}\,\psi_5 = 5\,\psi_5$ and $\hat{a}\,\hat{a}^\dagger\,\psi_5 = 6\,\psi_5$. The state stays the same, and only the number in front depends on the order.
2. Go down from $2\hbar\omega$. The next rungs are at $\hbar\omega$ and at 0, and 0 is less than $\frac12\hbar\omega$. So the ladder must have ended before. But it can end only on a state with $\hat{a}\,\psi = 0$, and this one has $\frac12\hbar\omega$. No whole number of steps leads from there to $2\hbar\omega$.
3. The derivative of $\sqrt2\,\xi\psi_0$ is $\sqrt2\,(1 - \xi^2)\,\psi_0$. Add $\xi$ times $\psi_1$, which is $\sqrt2\,\xi^2\psi_0$. The sum is $\sqrt2\,\psi_0$, and with the factor $1/\sqrt2$ we get $\hat{a}\,\psi_1 = \psi_0$. The formula says $\sqrt1\;\psi_0$.
:::

::: answer chk:qho-means
1. $1.58^2 = 2.5$, so $n + \frac12 = \frac52$ and $n = 2$. The product of the spreads is $\frac52\hbar$, so $\Delta p = 1.58\,\hbar/x_0$.
2. The first one is $\frac{x_0}{\sqrt2}\sqrt4 = \sqrt2\,x_0$. The second one is zero, because $x$ leads only to neighbours.
3. The energy of the lowest state is $\qty{0.135}{eV}$. Half of it, $\qty{0.067}{eV}$, is energy of motion, and the other half is energy of the spring.
:::

::: answer chk:qho-coherent
1. $\bar{n} = d^2/(2x_0^2) = 2$. The probability of $n = 0$ is $e^{-2} = 0.135$.
2. In the middle, at $x = 0$. There the momentum is largest, and a large momentum means a short wave.
3. $\hbar\omega\,\bar{n} = \hbar\omega\,d^2/(2x_0^2)$. With $x_0^2 = \hbar/(m\omega)$ this is $\frac12m\omega^2d^2$, the energy of a ball that is let go at $d$. The rest is $\frac12\hbar\omega$.
:::

::: answer chk:qho-molecules
1. The steps shrink by $\qty{20}{cm^{-1}}$ each time, so $2\chi\,\hbar\omega = 20$. The first step is $\hbar\omega$ less 20, so $\hbar\omega = \qty{1020}{cm^{-1}}$ and $\chi = 20/2040 = 0.0098$. The steps reach zero near $n + 1 = 1/(2\chi) = 51$, so there are about 50 rungs.
2. The depth comes from the charges of the electrons and the nuclei, and a neutron has no charge. But the molecule starts from its lowest level. This level lies lower in the heavy molecule, so more energy is needed to break it.
3. Such a well has a negative $b$. So $\langle x\rangle$ is negative and grows downwards with $n$. The mean place moves to the flat side again.
:::

::: answer chk:qho-lab
1. By @eq:qho-shrink the step is $\hbar\omega\,[1 - 2\chi\,(n + 1)]$. So the line meets the value $\hbar\omega$ at $n + 1 = 0$. If you plot against $n$, the slope is the same, but at $n = 0$ you read the first step, $\qty{2143}{cm^{-1}}$, and not $\hbar\omega$.
2. The two springs pull at the same bottle, so their forces add, and so do the stiffnesses. $\omega^2$ is stiffness divided by mass. The frequencies themselves do not add.
3. The masses must have the right ratio. For carbon monoxide it is 12 to 16, for example 0.75 and 1 litre. For hydrogen chloride it is 1 to 35. Even half a litre and a full bucket of 10 litres have only the ratio 1 to 20. There the heavy one practically stands still.
:::

## A minimum is a spring

::: answer exr:qho-gases
(a) 2295, 1177 and $\qty{470}{N/m}$. (b) The order agrees. The ratio is 4.9 to 2.5 to 1, and not 3 to 2 to 1. (c) No.
:::

::: solution exr:qho-gases
(a) The reduced mass is half of the mass of one atom. For nitrogen $\mu = \qty{7.0015}{u} = \qty{1.1626e-26}{kg}$ and $\omega = 2\pi c/\lambda = \qty{4.443e14}{s^{-1}}$, and $k = \mu\omega^2$. (b) A bond with more lines is stiffer, but the lines are only a way to count electron pairs. Fluorine has a weak bond, because its atoms carry many other electrons that push each other away. (c) The two atoms are alike, and no end is charged. The field of the light has nothing to pull at.
:::

::: answer exr:qho-read
(a) 0.195 and $\qty{0.134}{eV}$. The well is steeper on the left. (b) The mean is $\qty{0.1645}{eV}$, and $k = \qty{527}{N/m}$. (c) About $\qty{3020}{cm^{-1}}$, 1 % too high. (d) In principle yes, but the reading becomes worse.
:::

::: solution exr:qho-read
(b) $k = 2U/x^2 = 2 \times 0.1645 \times \qty{1.602e-19}{J}/(\qty{1.0e-11}{m})^2$. The term with $x^3$ is positive on one side and equally negative on the other. In the mean it cancels, and only the smaller term with $x^4$ stays. A single point would give 623 or $\qty{429}{N/m}$. (c) $\mu = 1.008 \times 34.969/35.977 = \qty{0.980}{u}$, and $\omega = \sqrt{k/\mu} = \qty{5.69e14}{s^{-1}}$. (d) At $\pm\qty{5}{pm}$ the exact mean is $\qty{0.0405}{eV}$, and this gives $\qty{519}{N/m}$, close to the true 516. But if you read the graph only to $\qty{0.002}{eV}$, you have an error of 5 % there. At $\pm\qty{10}{pm}$ the same error is only 1 %.
:::

::: answer exr:qho-morse
(a) 0 and $D$. (b), (c) See the solution. (d) $b = \qty{2.30e10}{m^{-1}}$, and $x = 0.10/b = \qty{4.3}{pm}$.
:::

::: solution exr:qho-morse
With $e^{-bx} = 1 - bx + \frac12b^2x^2 - \dots$ the bracket is $bx - \frac12b^2x^2 + \dots = bx\,(1 - \frac12bx + \dots)$. Its square is $b^2x^2(1 - bx + \dots)$. So $U = Db^2x^2 - Db^3x^3 + \dots$ The first term is $\frac12kx^2$ with $k = 2Db^2$, and the second one is $-bx$ times the first. (d) $b = \sqrt{k/(2D)} = \sqrt{1902/(2 \times 11.2 \times 1.602 \times 10^{-19})}\;\unit{m^{-1}}$.
:::

## The equation without units

::: answer exr:qho-ion
(a) $x_0 = \qty{15.9}{nm}$, and $\Delta x = x_0/\sqrt2 = \qty{11.2}{nm}$. (b) $\qty{4.1e-9}{eV}$. (c) $\qty{48}{\micro K}$. (d) Four times as high, $\qty{4.0}{MHz}$.
:::

::: solution exr:qho-ion
$m\omega = \qty{6.64e-26}{kg} \times \qty{6.283e6}{s^{-1}} = \qty{4.17e-19}{kg/s}$. Divide $\hbar$ by it and take the root. (c) $T = \hbar\omega/k_\mathrm{B} = 4.14 \times 10^{-9}/(8.617 \times 10^{-5})\,\unit{K}$. To bring an ion into its lowest state you must cool it below this. Laser light can do it. (d) $x_0$ goes as $1/\sqrt\omega$.
:::

::: answer exr:qho-field
(a) $U = \frac12m\omega^2(x - d)^2 - \frac12m\omega^2d^2$ with $d = F/(m\omega^2)$. (b) $E_n = (n + \frac12)\hbar\omega - F^2/(2m\omega^2)$. The wave functions are the old ones, moved by $d$. The light is the same as before. (c) $d = x_0$, and the levels lie lower by $\frac12\hbar\omega$. So $F = \hbar\omega/x_0$. (d) $\qty{61}{nm}$, almost four times $x_0$.
:::

::: solution exr:qho-field
(a) Multiply out: $\frac12m\omega^2(x - d)^2 = \frac12m\omega^2x^2 - m\omega^2d\,x + \frac12m\omega^2d^2$. The middle term is $-Fx$ if $d = F/(m\omega^2)$. (b) A parabola that has only moved has the same steps. (c) In units of $x_0$ and $\hbar\omega$ the distance is $d = F$, and the shift is $-\frac12F^2$. Both readings give $F = 1$, so they agree. (d) $m\omega^2 = \qty{2.62e-12}{N/m}$, and $F = \qty{1.60e-19}{N}$. A spring of this kind is so soft that a field of one volt per metre is a strong pull. People who trap ions spend much time on cancelling stray fields.
:::

::: hint exr:qho-quartic
The motion of a wave with the spread $s$ costs at least $\hbar^2/(8ms^2)$ (@der:qho-cheapest), and a Gaussian costs exactly this. Add the mean of $U$ and look for the lowest point of the sum.
:::

::: answer exr:qho-quartic
(a) $\langle E\rangle = \hbar^2/(8ms^2) + 3\beta s^4$. (b) $s^6 = \hbar^2/(48m\beta)$. (c) 1.082, too high by 2 %. It can never be too low. (d) The lowest state of the spring is a Gaussian.
:::

::: solution exr:qho-quartic
(b) Set the derivative to zero: $-\hbar^2/(4ms^3) + 12\beta s^3 = 0$. In the units of (c) $\hbar^2/2m = 1$ and $\beta = 1$. Then $\langle E\rangle = 1/(4s^2) + 3s^4$ and $s^6 = 1/24$, so $s = 0.589$. The motion costs 0.721 and the bowl 0.361. (c) The Gaussian is a sum of the true states. Its mean energy is the mean of their levels, each with its weight. A mean of numbers is never below the smallest of them. (d) For the spring the same steps give $s = x_0/\sqrt2$ and $\frac12\hbar\omega$. There the search includes the true state, so it finds it. This way to estimate a level becomes a method of its own in Chapter 12.
:::

## A series that must end

::: answer exr:qho-by-hand
(a) $g = \xi - \frac23\xi^3$. (b) $g = 1 - 4\xi^2 + \frac43\xi^4$. (c) They are $H_3$ divided by $-12$ and $H_4$ divided by 12. (d) For (a) at 0 and $\pm1.22$, for (b) at $\pm0.52$ and $\pm1.65$.
:::

::: solution exr:qho-by-hand
(a) $a_3 = (3 - 7)/6 = -\frac23$, and $a_5 = (7 - 7)/20 \times a_3 = 0$. (b) $a_2 = (1 - 9)/2 = -4$, $a_4 = (5 - 9)/12 \times (-4) = \frac43$, and $a_6 = 0$. (d) For (b) solve $\frac43z^2 - 4z + 1 = 0$ with $z = \xi^2$. The roots are $z = 0.275$ and 2.725.
:::

::: answer exr:qho-shots
(a) The one in panel (b). (b) Two nodes, $\varepsilon = \frac52$. (c) The one in panel (a). (d) Between $\frac52$ and $\frac92$.
:::

::: solution exr:qho-shots
(b) The curve starts with the slope 0, so the state is even. It has one node on the right, and by the mirror one on the left. (c) After the valley all three curves bend back towards the axis. With too little energy the curve bends too weakly. It does not get back to the axis, and then it bends away from it. This is the curve in panel (a), which stays below. The curve in panel (c) has bent too strongly. It crosses the axis once more and runs up. (d) On the right it has one node more than the state in panel (b). The next even state, with four nodes in all, is not yet reached.
:::

::: answer exr:qho-half
(a) The odd ones. (b) $\frac32$, $\frac72$, $\frac{11}{2}$ and so on, times $\hbar\omega$. The steps are $2\hbar\omega$. (c) Multiply each wave function by $\sqrt2$. (d) $2\omega$.
:::

::: solution exr:qho-half
(a) At a hard wall the wave function must be zero. The odd states are zero at $x = 0$, and for $x > 0$ they already solve the equation. No others are needed, because a state with the wall can be continued as an odd state of the whole spring. (c) Only half of the density is left, and it must add up to 1. (d) From the wall out and back the ball needs half a period of the full swing. So it comes back with the frequency $2\omega$, and $\hbar$ times this is the step. For high levels this always holds: the step is $\hbar$ times the frequency of the ball.
:::

::: hint exr:qho-power
The kinetic energy in the middle is $E$. The number of half waves is about the width times the momentum, divided by $h/2$.
:::

::: answer exr:qho-power
(a) $E^{1/p}$ and $E^{1/2}$. (b) See the solution. (c) $p = 2$ gives $E \propto n$, and an endless $p$ gives $E \propto n^2$. (d) For $p < 2$. The well of a molecule opens faster than a parabola.
:::

::: solution exr:qho-power
(b) $n \propto E^{1/p + 1/2} = E^{(p + 2)/(2p)}$, and you solve this for $E$. The local momentum is smaller than the largest one, but the ratio changes with $x$ in the same way for all $E$. So it only gives a fixed factor. (c) For $p \to \infty$ the walls get steeper and steeper, and $2p/(p + 2) \to 2$. No well of this kind has steps that grow faster than in a box. (d) The steps shrink if the exponent is below 1. For $|x|$ it is $\frac23$. On its right side the molecule finds more and more room as the energy grows.
:::

## The states and the spring

::: answer exr:qho-peaks
(a) At $\pm x_0$. The turning points are at $\pm1.73\,x_0$. (b) At $\pm1.58\,x_0$, with the turning points at $\pm2.24\,x_0$. The outer bumps are higher by the factor 1.31. (c) See the solution.
:::

::: solution exr:qho-peaks
(a) $\psi_1 \propto \xi e^{-\xi^2/2}$ has the derivative $(1 - \xi^2)\,e^{-\xi^2/2}$. (b) $(1 - 2\xi^2)\,e^{-\xi^2/2}$ has the derivative $\xi(2\xi^2 - 5)\,e^{-\xi^2/2}$. It is zero at 0 and at $\xi^2 = \frac52$. The densities there stand as 1 to $16e^{-2.5} = 1.31$. (c) At a bump the curve bends towards the axis. Outside the turning point it always bends away from the axis. So there can be no bump there.
:::

::: answer exr:qho-density
(a) $n = 3$. (b) The outer nodes are at $\pm\qty{19.5}{nm}$, so $x_0 = \qty{15.9}{nm}$. (c) $\qty{1.0}{MHz}$. (d) $3.5\,\hbar\omega = \qty{1.4e-8}{eV}$, and $\pm\sqrt7\,x_0 = \pm\qty{42}{nm}$. (e) $\qty{16}{nm}$.
:::

::: solution exr:qho-density
(b) $19.5/\sqrt{1.5} = 15.9$. (c) $\omega = \hbar/(mx_0^2) = \qty{1.055e-34}{J.s}/(\qty{6.64e-26}{kg} \times \qty{2.53e-16}{m^2}) = \qty{6.28e6}{s^{-1}}$. If you read 19 or $\qty{20}{nm}$, you get 1.05 or $\qty{0.95}{MHz}$. (e) One bump means $n = 0$, and $e^{-x^2/x_0^2}$ has fallen to $1/e$ at $x_0$.
:::

::: answer exr:qho-tail
(a), (b) See the solution. (c) $0.0143 + 0.0973 = 0.112$. (d) The one with $n = 1$.
:::

::: solution exr:qho-tail
(a) By @ex:qho-norm $\psi_1^2 = \frac{2}{\sqrt\pi\,x_0}\,\xi^2e^{-\xi^2}$, and $\mathrm{d}x = x_0\,\mathrm{d}\xi$. (b) The turning points are at $\xi = \pm\sqrt3$. Write $\xi^2e^{-\xi^2} = \xi \times \xi e^{-\xi^2}$, and $\xi e^{-\xi^2}$ is the derivative of $-\frac12e^{-\xi^2}$. So
$$ \int_{\sqrt3}^{\infty}\xi^2e^{-\xi^2}\,\mathrm{d}\xi = \tfrac12\sqrt3\,e^{-3} + \tfrac12\int_{\sqrt3}^{\infty}e^{-\xi^2}\,\mathrm{d}\xi . $$
Multiply by $2 \times 2/\sqrt\pi$, once for each side. (d) Its turning points lie farther out. The chance is smaller only when you count from there.
:::

::: answer exr:qho-sum
(a), (b) See the solution. (c) $\hbar\omega$. The ball would swing to $\sqrt2\,x_0$, twice as far as the mean position. (d) No, the mean position stays in the middle. The density gets wider and narrower, twice in each period.
:::

::: solution exr:qho-sum
(a) By @ex:qho-norm $\psi_1 = \sqrt{2/(\sqrt\pi\,x_0)}\;\xi e^{-\xi^2/2}$, and the factor of $\psi_0$ is $\sqrt{1/(\sqrt\pi\,x_0)}$. (b) By @eq:sst-beat the density is $\frac12\psi_0^2 + \frac12\psi_1^2 + \psi_0\psi_1\cos\omega t$. The first two terms are even and give no mean position. The third one gives
$$ \langle x\rangle = x_0\cos\omega t\int\xi\,\psi_0\psi_1\,\mathrm{d}x = \sqrt2\,x_0\cos\omega t\int\xi^2\psi_0^2\,\mathrm{d}x = \frac{x_0}{\sqrt2}\cos\omega t . $$
(c) The mean energy is $\frac12(\frac12 + \frac32)\hbar\omega$. Even at the turning point the mean of $x$ is only a mean. The particle is found on both sides of it. (d) Both states are even, so the density is even at all times. The levels lie $2\hbar\omega$ apart, so the density changes with $2\omega$.
:::

::: answer exr:qho-warm
(a) $3.4 \times 10^{-5}$. (b) At $\qty{670}{K}$. (c) 0.36, and 64 % are in the lowest state. (d) Iodine would, if light could make it swing.
:::

::: solution exr:qho-warm
(a) The step is $\qty{0.2657}{eV}$, which is 10.28 times $\qty{0.02585}{eV}$. (b) $\ln 100 = 4.605$, so $k_\mathrm{B}T = 0.2657/4.605 = \qty{0.0577}{eV}$. (c) The step is $\qty{0.0265}{eV}$. With the factor $q$ the levels have the parts $1$, $q$, $q^2$ and so on. Their sum is $1/(1 - q)$, so the lowest level holds the part $1 - q$. (d) In iodine many molecules start from $n = 1$, 2 or 3, and their steps are a little smaller. But its two atoms are alike, as in nitrogen, and infrared light does not move them. One sees the swing of iodine in other ways, for example in the colours of its violet vapour.
:::

## The ladder

::: answer exr:qho-rungs
(a) $3\,\psi_8$ and $4\,\psi_{16}$. (b) $\sqrt6\,\psi_1$ and zero. (c) $4\,\psi_4$ and $5\,\psi_4$. The difference is $\psi_4$, as it must be. (d) 13 steps, and the factor is $\sqrt{13} = 3.6$.
:::

::: solution exr:qho-rungs
(b) The first step gives $\sqrt3\,\psi_2$ and the second one $\sqrt3\sqrt2\,\psi_1$. In the other case two steps lead from $\psi_2$ to $\sqrt2\,\psi_0$. The third one gives zero, because $\hat{a}\,\psi_0 = 0$. (d) $\frac{27}{2} = 13 + \frac12$.
:::

::: answer exr:qho-order
(a) See the solution. On $\psi_0$ it gives $\hbar\omega\,(1 - \frac12)\,\psi_0$. (b) $\hat{a}\hat{a} + \hat{a}\hat{a}^\dagger + \hat{a}^\dagger\hat{a} + \hat{a}^\dagger\hat{a}^\dagger$. (c) Only the two in the middle, and $\langle x^2\rangle = \frac12x_0^2\,(2n + 1)$. (d) See the solution.
:::

::: solution exr:qho-order
(a) Put $\hat{a}^\dagger\hat{a} = \hat{a}\,\hat{a}^\dagger - 1$ into @eq:qho-hamiltonian. The product in the new order is larger by 1, so $\frac12$ must be taken away. (c) $\hat{a}\hat{a}$ leads two rungs down and $\hat{a}^\dagger\hat{a}^\dagger$ two rungs up. The result has no overlap with $\psi_n$. The two in the middle give $n + 1$ and $n$. (d) Bring $\hat{a}$ to the right, one place at a time. $\hat{a}\,\hat{a}^\dagger\hat{a}^\dagger = (\hat{a}^\dagger\hat{a} + 1)\,\hat{a}^\dagger = \hat{a}^\dagger\,(\hat{a}\,\hat{a}^\dagger) + \hat{a}^\dagger = \hat{a}^\dagger\,(\hat{a}^\dagger\hat{a} + 1) + \hat{a}^\dagger$. That is $(\hat{a}^\dagger)^2\,\hat{a} + 2\hat{a}^\dagger$. Each $\hat{a}^\dagger$ that $\hat{a}$ passes leaves one term behind, as the derivative of $\xi^2$ is $2\xi$.
:::

## Mean values and light

::: answer exr:qho-shake
(a) $\qty{12.3}{pm}$. (b) $\qty{8.7}{pm}$, 12 % of the bond, and $\qty{15.1}{pm}$, 20 %. (c) $\qty{7.2}{km/s}$. (d) See the solution.
:::

::: solution exr:qho-shake
(a) $\omega = 2\pi c/\lambda = \qty{8.29e14}{s^{-1}}$ and $\mu = \qty{8.37e-28}{kg}$, and $x_0 = \sqrt{\hbar/(\mu\omega)}$. (b) The spreads are $x_0\sqrt{1/2}$ and $x_0\sqrt{3/2}$. (c) $\Delta p = \hbar/(\sqrt2\,x_0) = \qty{6.05e-24}{kg.m/s}$. Divide by $\mu$. (d) With $\omega = \sqrt{k/\mu}$ the length is $x_0 = \hbar^{1/2}/(k\mu)^{1/4}$. The spring of hydrogen is softer by a factor of 3.3, and its reduced mass is smaller by a factor of 13.6. Together this is a factor of 45, and its fourth root is 2.6. So both help, but the small mass does more.
:::

::: answer exr:qho-crooked
(a) $x^2\,\psi_0 = \frac12x_0^2\,(\psi_0 + \sqrt2\,\psi_2)$. (b) From 0 to 2. (c) See the solution. (d) $cx_0 = 0.088$. The well is not a parabola either.
:::

::: solution exr:qho-crooked
(a) This is the formula of @ex:qho-x4 with $n = 0$. (c) The factor of $\psi_1$ in $x\,\psi_0$ is $x_0/\sqrt2$. The factor of $\psi_2$ in $cx^2\,\psi_0$ is $cx_0^2/\sqrt2$. The quotient is $cx_0$, and its square is $c^2x_0^2$. (d) $1/\sqrt{130} = 0.088$. In a real well the states are not exactly the $\psi_n$ of the spring. The true state "2" contains a little of $\psi_1$, and so even a straight push leads to it. Both effects are of the same size, and they can help or hinder each other.
:::

## The state that swings

::: answer exr:qho-weights
(a) 0.205 divided by 0.082 is 2.5, so $\bar{n} = 2.5$. (b) The law gives 0.257 and 0.214, as drawn. (c) $d = \sqrt5\,x_0 = \qty{36}{nm}$. (d) $\bar{n} = 10$. The hill moves to 10 and gets twice as wide, and the bar at 0 is practically gone.
:::

::: solution exr:qho-weights
(a) By @eq:qho-poisson each bar is the one before times $\bar{n}/n$. So the bar for 1 is $\bar{n}$ times the bar for 0. (b) $0.205 \times 2.5/2 = 0.2563$ and $0.2563 \times 2.5/3 = 0.214$. (c) A moved trap and a moved wave are the same thing, seen from the trap. From @eq:qho-mean-n $d = \sqrt{2\bar{n}}\,x_0$. (d) $\bar{n}$ goes with $d^2$. The scatter is $\sqrt{\bar{n}}$, so it grows from 1.6 to 3.2. The chance of the lowest state falls from 0.08 to $e^{-10} = 5 \times 10^{-5}$.
:::

::: hint exr:qho-breathing
$x^2\,\psi_n$ contains only $\psi_{n-2}$, $\psi_n$ and $\psi_{n+2}$. For (c) look at the part with $\psi_n$. Its factor is $(n + \frac12)\,x_0^2$, and this is $E_n/(m\omega^2)$.
:::

::: answer exr:qho-breathing
(a), (b), (c) See the solution. (d) $(\Delta x)^2 = s^2 + \bigl(\frac{\hbar t}{2ms}\bigr)^2$. (e) $\qty{22}{nm}$, after a quarter of a period.
:::

::: solution exr:qho-breathing
(a) In the integral of $\Psi^*x^2\Psi$ only pairs with the same $n$, or with numbers that differ by 2, are not zero. A pair with $n$ and $n + 2$ carries the factor $e^{\pm2i\omega t}$. (b) A real start has real $c_n$. So each pair and its mirror pair together give a real number times $\cos2\omega t$, and no sine. (c) The constant part comes from the pairs with the same $n$. It is $A = \sum c_n^2\,(n + \frac12)\,x_0^2$. With $x_0^2 = \hbar\omega/(m\omega^2)$ this is the mean energy divided by $m\omega^2$. The mean energy we know from the start: $E = \frac12m\omega^2s^2 + \hbar^2/(8ms^2)$, because a Gaussian has $\Delta p = \hbar/(2s)$. So
$$ A = \frac{E}{m\omega^2} = \tfrac12\Bigl(s^2 + \frac{\hbar^2}{4m^2\omega^2s^2}\Bigr) . $$
At the start $A + B = s^2$. With $\cos2\omega t = \cos^2\omega t - \sin^2\omega t$ the result is $(A + B)\cos^2\omega t + (A - B)\sin^2\omega t$, and $A - B = 2A - s^2$ is the second term of @eq:qho-breathing. The centre stays at 0, so $\langle x^2\rangle = (\Delta x)^2$. (d) For small $\omega t$ the cosine is 1 and the sine is $\omega t$, and $\omega$ drops out. The free packet spreads without end. (e) After a quarter of a period the spread is $\hbar/(2m\omega s) = x_0^2/(2s)$. With $s = \frac12x_0/\sqrt2$ this is $\sqrt2\,x_0$, twice the spread of the lowest state.
:::

## Real molecules

::: answer exr:qho-oxygen
(a) $\qty{7.200}{u}$ and 0.97584. (b) $\qty{2092.1}{cm^{-1}}$. (c) The oxygen, but only by a little: 51 against $\qty{47}{cm^{-1}}$.
:::

::: solution exr:qho-oxygen
(a) $12 \times 17.999/29.999 = 7.200$, and $\sqrt{6.856/7.200} = 0.9758$. (b) $2169.81 \times 0.97584 = 2117.39$, and $13.288 \times 0.97584^2 = 12.654$. The step is $2117.39 - 2 \times 12.654$. (c) The light atom moves more, so a neutron counts more there. $1/\mu$ is the sum of $1/m$ for both atoms. One neutron takes 0.0064 from $1/12$, and two neutrons take 0.0070 from $1/16$.
:::

::: answer exr:qho-chloride
(a) $\qty{52}{cm^{-1}}$. (b) $\qty{2990}{cm^{-1}}$ and 0.0174. (c) $\qty{5.33}{eV}$. (d) See the solution.
:::

::: solution exr:qho-chloride
(a) Twice the first band is $\qty{5772}{cm^{-1}}$. The second band is lower by 104, and this is $2\chi\,\hbar\omega$. (b) The first step is $\hbar\omega - 2\chi\,\hbar\omega$, so $\hbar\omega = 2886 + 104$. (c) $2990/(4 \times 0.0174) = \qty{4.30e4}{cm^{-1}}$. (d) The value is too large by 15 %. The line of the steps meets zero near $n + 1 = 29$, and you have only two points of it, at 1 and 2. In @lab:qho-molecule the data reach to 10 of 82. In both cases most of the line is a guess. Which way a real well leaves the model near its top differs from molecule to molecule. The good agreement for carbon monoxide is partly luck.
:::

::: hint exr:qho-area
Each step is a strip of the width 1. Put it between $n + \frac12$ and $n + \frac32$ on the axis, with its middle at $n + 1$.
:::

::: answer exr:qho-area
(a) Each step starts where the last one ended. (b), (c) See the solution. The strip on the left is the zero-point energy. (d) They are smaller than the line says.
:::

::: solution exr:qho-area
(b) The line starts at the height $\hbar\omega$ and meets zero at $n + 1 = 1/(2\chi)$. The area is $\frac12 \times \hbar\omega \times 1/(2\chi) = \hbar\omega/(4\chi) = D$. (c) The strips have their middles at 1, 2, 3 and so on. The first one starts at $\frac12$. For a straight line each strip has exactly the area under the line. So the piece from 0 to $\frac12$ is missing. Its area is $\frac12\hbar\omega - \frac14\chi\hbar\omega$. By @eq:qho-anharmonic this is $E_0$. So the triangle is measured from the bottom of the well, and the sum of the steps from the lowest state. (d) The area under the true steps is smaller. The first ones lie on the line, so the later ones must lie below it, at least in the mean.
:::
