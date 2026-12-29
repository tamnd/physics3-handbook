---
title: Solutions
---

## Check yourself

::: answer chk:vwk-bound
1. The first one, $-\qty{12.9}{eV}$. The true level lies below both, so the lower one is closer. Its wave function need not be the better one. A guess with a larger share of the ground state can have a higher energy, if its small wrong part lies high.
2. $(1 + 0.04 \times 4)/1.04 = 1.115$. The wrong share is $0.04/1.04 = 0.0385$. The limit is $0.115/3 = 0.0385$. The two agree, because the whole wrong part sits at $E_2$.
3. No. The theorem speaks about the mean value of many measurements. One measurement gives one of the levels, and often this is $E_1$, which lies below the mean.
:::

::: answer chk:vwk-first-guesses
1. The constant is not zero at the walls, and outside the box the wave function is zero. So it has a jump at each wall, a slope without limit, and an infinite kinetic energy. The mean energy is infinite, which is not below $E_1$. It is an error to put only the flat part into @eq:vwk-kinetic and to find zero.
2. No. It gives the lowest energy. The largest overlap belongs to a slightly different value.
3. The exact value is $\pi^2/2 = 4.93$ in units of $\hbar^2/mL^2$. In the middle the local energy is 4, so it is too low there. It equals 4.93 where $x(L - x) = 0.203L^2$, that is, at $0.28L$ and $0.72L$. Closer to the walls it is too high.
:::

::: answer chk:vwk-helium
1. $\zeta = 3 - \frac{5}{16} = 2.6875$, and the energy is $-2 \times 7.223 \times \qty{13.606}{eV} = -\qty{196.5}{eV}$. The measured value is $-\qty{198.1}{eV}$.
2. For $Z = 2$. The attraction grows with $Z^2$ and the repulsion only with $Z$. So for a large $Z$ the repulsion is a small part of the energy.
3. The guess gives an upper limit. The true energy lies lower, and it may lie below the energy of the atom. Nothing is proved yet. A better guess can decide it.
:::

::: answer chk:vwk-bond
1. $\psi_-$ has a node between the protons, so it is steeper there and has more kinetic energy. Its density in the middle is zero, so the electron is seldom where it feels both protons strongly.
2. The overlap $S$ stands in the denominators, $1 + S$ and $1 - S$. It makes the gain smaller and the loss larger. Without an overlap the two states would lie at equal distances from the middle.
3. Yes. Two electrons go into $\psi_+$ and one into $\psi_-$. One loss is left against two gains, so a bond remains. It is weaker than a bond with two electrons.
:::

::: answer chk:vwk-wkb
1. The momentum is twice as large. So the wavelength is half as long, and the density is half as high.
2. Away from the turning points the wavelength stays near $10^{-32}\ \unit{m}$ along a path of centimetres. So the left side of @eq:vwk-slow is tiny there. The marble moves as the old mechanics says.
3. The derivation left out $A''$, and with it every reflection. A slow change sends a little wave back from each place, but these waves have all possible phases and cancel each other.
:::

::: answer chk:vwk-levels
1. The wave may leak a little beyond the turning point. So it has more room, by an eighth of a wavelength. The wave can be longer, and a longer wave means less momentum and less energy.
2. $(5 - \frac14)\pi = 4.75\pi$.
3. The distance gets smaller, because it is $h$ divided by the period. The numbers of the computer agree: 0.444, 0.306 and $\qty{0.283}{eV}$.
:::

::: answer chk:vwk-neutrons
1. The height goes with $g^{-1/3}$, so it grows by the factor $6^{1/3} = 1.8$.
2. One of its two walls is hard: the mirror. A hard wall takes nothing off the phase, and a soft one takes $\frac14\pi$.
3. The frequency of the step should lie between the two bounce rates, 226 and $\qty{300}{Hz}$. It does. The middle of the two is $\qty{263}{Hz}$, 4 percent above the exact value.
:::

::: answer chk:vwk-tunnel
1. Both edges are sharp, so the factor is $16\,\varepsilon(1 - \varepsilon)$. This is 4 for $\varepsilon = \frac12$ and 1.44 for $\varepsilon = \frac{1}{10}$.
2. With a slope less of the hill lies above the energy, so $G$ is smaller. The exponent counts more than a factor that is never above 2.
3. A marble would come to rest on the top. The electron gets through in half of all cases, and in the other half it is reflected.
:::

::: answer chk:vwk-lab
1. It makes every rate a little larger. The small rates near the start grow most in percent, so the line starts further to the left. With the numbers of the table $X$ falls from 13.0 to $\qty{12.8}{\micro m}$.
2. Only if every height were too large by the same $\qty{13}{\micro m}$. Then the slit would be closed at $h = \qty{13}{\micro m}$. But light passes it at this height, and the group sets the height to about a micrometre.
3. The levels stay where they are. But the neutrons spend twice the time in the slit. So a thinner tail at the rough plate is enough to lose them, and the rate starts to grow at a greater height.
:::

## Exercises

::: answer exr:vwk-trapezoid
(a) The one with $w = 0.10$. (c) $w = \frac38$; 8.1 percent. (d) $w = \frac14$.
:::

::: solution exr:vwk-trapezoid
(a) The guess with $w = 0.10$. It has the steepest sides, and the slope enters with its square. The narrow width of the sides does not make up for this.

(b) Let the roof have the height 1. The slope is $1/wL$ on two pieces of the width $wL$, so the integral of the squared slope is $2/wL$. The integral of $\phi^2$ is $L(1 - 2w)$ for the roof and $\frac13wL$ for each side. Together this is $L(1 - \frac43w)$. The first integral divided by the second gives the formula.

(c) The energy is lowest where $w(1 - \frac43w)$ is largest. This is a parabola with zeros at $w = 0$ and $w = \frac34$. Its top lies halfway, at $w = \frac38$, and has the value $\frac{3}{16}$. So $\langle E\rangle = \frac{32}{3}\,\hbar^2/2mL^2$. With $\pi^2$ for the true level the ratio is $10.67/9.87 = 1.081$, which is 8.1 percent too high.

(d) The parabola has the same value at two places with equal distances from the top. $\frac12$ lies $\frac18$ above $\frac38$. The other place is $\frac14$. In the figure these are the second and the third guess.
:::

::: answer exr:vwk-spring
(b) $\langle E\rangle = \hbar^2\kappa^2/2m + m\omega^2/(4\kappa^2)$. (c) $\kappa^2 = m\omega/(\sqrt2\,\hbar)$; $0.707\,\hbar\omega$, 41 percent too high. (e) $\frac12\hbar\omega$.
:::

::: solution exr:vwk-spring
(a) The slope of $\phi$ is $\mp\kappa\phi$. So $(\phi')^2 = \kappa^2\phi^2$ at every place, and @eq:vwk-kinetic gives $\hbar^2\kappa^2/2m$. This form counts the sharp tip in the right way.

(b) On the right side you need $\int_0^\infty x^2e^{-2\kappa x}\,\mathrm{d}x = 2/(2\kappa)^3$ and $\int_0^\infty e^{-2\kappa x}\,\mathrm{d}x = 1/(2\kappa)$. Their ratio is $2/(2\kappa)^2 = 1/(2\kappa^2)$. The left side gives the same. So the potential energy is $m\omega^2/(4\kappa^2)$, and
$$ \langle E\rangle = \frac{\hbar^2\kappa^2}{2m} + \frac{m\omega^2}{4\kappa^2} . $$

(c) The first term grows with $\kappa^2$ and the second falls. The sum is lowest where the two are equal: $\kappa^4 = m^2\omega^2/(2\hbar^2)$. Each term is then $\hbar\omega/(2\sqrt2)$, and the sum is $\hbar\omega/\sqrt2 = 0.707\,\hbar\omega$. This is 41 percent above $\frac12\hbar\omega$.

(d) In the middle and far out. The true state is round at $x = 0$, and the tent has a tip. Far out the true state falls like $e^{-x^2/2x_0^2}$, much faster than the tent. There the spring costs much energy.

(e) $\frac12\hbar\omega$. The true ground state is a member of this family. The best member cannot do better than the true state, and the true state itself is there.
:::

::: answer exr:vwk-odd
(b) $42\,\hbar^2/2mL^2$, which is 6.4 percent above $E_2$. (c) The first one.
:::

::: solution exr:vwk-odd
(a) The guess changes its sign at the middle of the box. The ground state is symmetric about the middle. So the guess contains nothing of $\psi_1$, and its mean energy is a mean over $E_2$ and higher levels.

(b) Take $L = 1$. Then $\phi = x - 3x^2 + 2x^3$ and $\phi' = 1 - 6x + 6x^2$. The integrals are
$$ \int_0^1\phi^2\,\mathrm{d}x = \frac{1}{210} , \qquad \int_0^1(\phi')^2\,\mathrm{d}x = \frac15 . $$
So $\langle E\rangle = 42\,\hbar^2/2mL^2$. The true value is $E_2 = 4\pi^2 = 39.48$ in the same unit. The guess is 6.4 percent too high.

(c) The first one. The function $x^2(L - x)$ has no symmetry, so it contains a part of $\psi_1$. Its energy is $14\,\hbar^2/2mL^2$, or $1.42\,E_1$, which is already below $E_2$. With more free numbers it sinks towards $E_1$. A guess for a higher level must have something that keeps it away from the lower ones.
:::

::: answer exr:vwk-share
(a) 0.20. (b) About $+\qty{34}{eV}$. (c) It is made of states of a free electron.
:::

::: solution exr:vwk-share
(a) $(13.61 - 11.55)/(13.61 - 3.40) = 2.06/10.21 = 0.20$.

(b) The wrong share is 0.043. The mean energy is made of the two parts:
$$ -11.55 = 0.957 \times (-13.61) + 0.043\,E_\chi . $$
So $E_\chi = (-11.55 + 13.02)/0.043 \approx \qty{34}{eV}$. The wrong share is only a fifth of the limit in (a), because $E_\chi$ lies far above the second level.

(c) All bound states have negative energies. So the wrong part consists mostly of states in which the electron is free. This fits the error of the guess. A Gaussian has no tip at the proton, and to mend such a sharp thing you need short waves with much energy.
:::

::: answer exr:vwk-ions
(a) $-\qty{1608.1}{eV}$; 1.9 percent for helium and 0.16 percent for O⁶⁺. (c) The growth of the kinetic energy at high speed: relativity.
:::

::: solution exr:vwk-ions
(a) For $Z = 8$ the best charge is $8 - \frac{5}{16} = 7.6875$. The energy is $-2 \times 7.6875^2 \times \qty{13.606}{eV} = -\qty{1608.1}{eV}$. The error is $\qty{2.6}{eV}$, or 0.16 percent. For helium it is $\qty{1.5}{eV}$ of 79.0, or 1.9 percent.

(b) The repulsion goes with $1/r$, and the lengths go with $1/Z$. So the repulsion grows like $Z$. The distances of the levels grow like $Z^2$. The formula treats the repulsion well in first order, and its error is of the second order: the square of the repulsion, divided by a distance. This is $Z^2/Z^2$, a constant.

(c) In oxygen the speed is 6 percent of the speed of light. The small terms of @sec:ptb-fine pull the level down, and they grow like $Z^4$. The formula does not contain them, so it lies too high by more and more. At $Z = 8$ this already costs about $\qty{1}{eV}$.
:::

::: answer exr:vwk-sun
(a) $\qty{1644}{nm}$. (b) $\qty{1.50}{eV}$. (c) About $\qty{3400}{nm}$; no.
:::

::: solution exr:vwk-sun
(a) $\qty{1239.8}{eV.nm}/\qty{0.754}{eV} = \qty{1644}{nm}$, in the infrared.

(b) The photon has $1239.8/550 = \qty{2.25}{eV}$. The electron keeps $2.25 - 0.75 = \qty{1.50}{eV}$.

(c) $1239.8/0.36 \approx \qty{3400}{nm}$. Both limits lie far beyond red light, which ends near $\qty{750}{nm}$. So the answer for visible light is right: all of it can free the electron. This is what happens near the surface of the Sun. A few H⁻ ions there swallow the light from below, and the light that we see starts its way above them.
:::

::: answer exr:vwk-count
(a) $\mathrm{H_2^+}$: 1 and 0. $\mathrm{H_2}$: 2 and 0. $\mathrm{He_2^+}$: 2 and 1. (b) Yes: 1, 2 and 1. (d) A weak bond, like $\mathrm{He_2^+}$.
:::

::: solution exr:vwk-count
(a) $\mathrm{H_2^+}$ has one electron, in $\psi_+$. $\mathrm{H_2}$ has two, both in $\psi_+$. $\mathrm{He_2^+}$ has three. Two of them fill $\psi_+$, and the third one has to go into $\psi_-$.

(b) The differences are 1, 2 and 1. The largest one belongs to the strongest and shortest bond. The two molecules with the difference 1 have nearly the same length and nearly the same strength.

(c) The two electrons of $\mathrm{H_2}$ repel each other, and this takes back a part of the gain. The protons are also closer together, so they repel each other more strongly.

(d) Three electrons again: two in $\psi_+$ and one in $\psi_-$. So you expect a bond like that of $\mathrm{He_2^+}$, weaker than that of $\mathrm{H_2}$. The count does not ask whether the third electron stays. In fact this ion soon loses it, because $\mathrm{H_2}$ with a free electron has less energy.
:::

::: hint exr:vwk-stretch
For (a) use the slopes of @eq:vwk-kinetic, and ask what happens to a slope and to $1/r$ if every length is divided by $s$. For (b) you have a parabola in $s$.
:::

::: answer exr:vwk-stretch
(b) $s = -U/2T$ and $E = -U^2/4T$. (d) $s = 0.844$, so $\zeta = 1.69$ and $E = -\qty{77.5}{eV}$. (e) $s = 1.24$, $E = -\qty{15.96}{eV}$, and the distance shrinks to $2.01a_0$.
:::

::: solution exr:vwk-stretch
(a) If all lengths are divided by $s$, every slope becomes $s$ times as steep. The kinetic energy contains squares of slopes, so it becomes $s^2T$. All electric terms go with 1 divided by a distance. So they become $sU$.

(b) $E(s) = s^2T + sU$ is a parabola in $s$, and $U$ is negative. The lowest point is at $s = -U/2T$. There
$$ E = \frac{U^2}{4T} - \frac{U^2}{2T} = -\frac{U^2}{4T} . $$

(c) The new kinetic energy is $s^2T = U^2/4T$, and the new electric energy is $sU = -U^2/2T$. The second is $-2$ times the first. We used nothing about the form of the guess. So a poor guess has this property too, if it has the best size. The rule is no proof that a guess is good.

(d) $s = 183.7/217.6 = 0.844$. The cloud must grow. The charge $\zeta = 2$ becomes $2 \times 0.844 = 1.69$, and the energy is $-183.7^2/(4 \times 108.8) = -\qty{77.5}{eV}$. Both are the numbers of @sec:vwk-helium.

(e) $s = 25.78/20.82 = 1.24$, and the energy is $-25.78^2/(4 \times 10.41) = -\qty{15.96}{eV}$. All lengths shrink, and the distance of the protons is one of them. It becomes $2.49a_0/1.238 = 2.01a_0$. This is almost the last row of the table, found with one line of arithmetic.
:::

::: answer exr:vwk-read-wave
(a) Fast on the left. (b) 0.43 and $\qty{0.87}{nm}$; 8 and $\qty{2}{eV}$; the potential is 2 and $\qty{8}{eV}$. (c) 1.41. (d) At most about 0.05; hardly any.
:::

::: solution exr:vwk-read-wave
(a) On the left it is fast. There the waves are short, and they are low. On the right they are long and high.

(b) On the left five waves take about $\qty{2.17}{nm}$, so $\lambda = \qty{0.43}{nm}$. On the right two waves take about $\qty{1.73}{nm}$, so $\lambda = \qty{0.87}{nm}$. The kinetic energy is $0.0381 \times (2\pi/\lambda)^2$. This is $\qty{8}{eV}$ on the left and $\qty{2}{eV}$ on the right. With $E = \qty{10}{eV}$ the potential is 2 and $\qty{8}{eV}$.

(c) The height goes with $1/\sqrt{p}$, which is the same as $\sqrt{\lambda}$. The factor is $\sqrt{0.87/0.43} = 1.41$. In the figure the crests grow from about 1.0 to 1.4.

(d) In the middle the wavelength grows from about 0.46 to $\qty{0.71}{nm}$ while $x$ grows by $\qty{1}{nm}$. So the left side of @eq:vwk-slow is $0.25/2\pi \approx 0.04$. At the steepest place it is a little more. This is well below 1, so hardly any electron turns back.
:::

::: answer exr:vwk-ladders
(b) A: $k = 4$. B: $k = 1$. C: $k = 2$. (d) $(n - \frac12)^2$, a box. (e) The power $-2$ is right, the shift $\frac12$ is not.
:::

::: solution exr:vwk-ladders
(a) The turning point is at $a = (E/c)^{1/k}$. Measure $x$ in units of $a$. Then the integral of $\sqrt{2m(E - c|x|^k)}$ is $\sqrt{2mE}\cdot a$ times a fixed number. It goes with $E^{1/2 + 1/k}$, and this must grow like $n - \frac12$. The power of the energy is $(k + 2)/2k$, so $E_n$ goes with the power $2k/(k + 2)$.

(b) The powers are $\frac23$, 1 and $\frac43$ for $k = 1$, 2 and 4. For $k = 2$ the steps are equal: ladder C. For $k = 4$ they grow: ladder A. For $k = 1$ they shrink: ladder B.

(c) From level 3 to level 5 the bracket grows by $4.5/2.5 = 1.8$.

| Ladder | $E_5/E_3$ in the figure | Rule |
| --- | --- | --- |
| A | $8.13/3.73 = 2.18$ | $1.8^{4/3} = 2.19$ |
| B | $9.64/6.50 = 1.48$ | $1.8^{2/3} = 1.48$ |
| C | $9.0/5.0 = 1.80$ | $1.80$ |

(d) The power goes to 2. For a huge $k$ the valley is flat inside and rises like a wall: a box. The true levels of the box go with $n^2$. The rule gives $(n - \frac12)^2$, because it takes the walls for soft ones. A wall that rises within a small part of a wavelength is a hard wall, and each of the two gives back $\frac14$.

(e) The power is $-2/1 = -2$. So the energies go with 1 divided by a square, as in hydrogen. But the true levels go with $1/n^2$ and not with $1/(n - \frac12)^2$. At the nucleus the potential has no smooth turning point, so the rule for soft walls does not fit there. For large $n$ the difference does not matter.
:::

::: hint exr:vwk-average
Look at how $p = \sqrt{2m(E - U - H')}$ changes if $E$ and $H'$ both change a little. Then use $\mathrm{d}t = \mathrm{d}x/v$. In (c) the energy of the spring fixes the largest distance, $A^2 = 2E/m\omega^2$, and $x_0^2 = \hbar/m\omega$.
:::

::: answer exr:vwk-average
(d) The rule gives 0.375, 9.375 and $165.375\,b\hbar\omega$. First order gives 0.75, 9.75 and $165.75\,b\hbar\omega$.
:::

::: solution exr:vwk-average
(a) If $E$ grows by $\Delta E$ and the potential by $H'$, then $p^2/2m$ grows by $\Delta E - H'$. So $p$ grows by $(\Delta E - H')\,m/p = (\Delta E - H')/v$. The integral over a full period must not change:
$$ 0 = \oint\frac{\Delta E - H'}{v}\,\mathrm{d}x = \oint(\Delta E - H')\,\mathrm{d}t . $$
The turning points move a little too, but $p$ is zero there, so this adds nothing. The first part of the integral is $\Delta E\cdot T$, and the formula follows.

(b) First order takes the mean of $H'$ over the density $|\psi|^2$. The WKB wave has a density that goes with $1/p$, if you average over its humps. The time that a particle spends on $\mathrm{d}x$ goes with $1/v$ too. So the two means are the same.

(c) The particle moves as $x = A\cos\omega t$. The mean of $x^4$ over a period is $\frac38A^4$. With $E = \hbar\omega(n + \frac12)$ the hint gives $A^2/x_0^2 = 2(n + \frac12)$. So
$$ \Delta E = b\,\hbar\omega \times \tfrac38 \times 4\left(n + \tfrac12\right)^2 = \tfrac32\,b\,\hbar\omega\left(n + \tfrac12\right)^2 . $$

(d) In units of $b\hbar\omega$:

| $n$ | WKB | First order |
| --- | --- | --- |
| 0 | 0.375 | 0.75 |
| 2 | 9.375 | 9.75 |
| 10 | 165.375 | 165.75 |

The difference is $\frac38$ for every $n$. For the ground state it is half of the whole shift. For $n = 10$ it is 0.2 percent.
:::

::: answer exr:vwk-moon
(a) $\qty{24.8}{\micro m}$. (b) $\qty{0.42}{peV}$. (c) The slit is easier on the Moon, the energies are harder.
:::

::: solution exr:vwk-moon
(a) In @eq:vwk-heights the height goes with $g^{-1/3}$. So it grows by $(9.81/1.62)^{1/3} = 1.82$, from 13.6 to $\qty{24.8}{\micro m}$.

(b) $E = mgh$. On the Earth $mg$ is $\qty{0.1025}{peV}$ for each micrometre. On the Moon it is $0.1025 \times 1.62/9.81 = \qty{0.0169}{peV}$. Times $\qty{24.8}{\micro m}$ this is $\qty{0.42}{peV}$.

(c) The slit may be almost twice as high, so a grain of dust or an error of a micrometre does less harm. The steps between the levels go with $g^{2/3}$, so on the Earth they are $1.82^2 = 3.3$ times as large. On the Moon the neutrons need 3.3 times as much time over the mirror for the same relative blur. With $\qty{20}{ms}$ the blur is some hundredths of a peV, and this is still small. So the levels would be easier to see on the Moon, if you could bring the reactor there.
:::

::: answer exr:vwk-room
(a) 2. (b) About 470. (c) About $1.5 \times 10^7$. (d) $\qty{45}{nm}$.
:::

::: solution exr:vwk-room
(a) Solve for the number: $n = (h/\qty{16.5}{\micro m})^{3/2} + \frac14$. For $\qty{30}{\micro m}$ this is $2.45 + 0.25 = 2.7$. So two states lie below.

(b) $(1000/16.5)^{3/2} = 472$.

(c) $(10^6/16.5)^{3/2} = 1.5 \times 10^7$.

(d) The height goes with $n^{2/3}$, so one step in $n$ changes it by $\frac23h/n$. This is $\frac23 \times \qty{1}{m}/(1.5 \times 10^7) = \qty{45}{nm}$, less than a wavelength of light. No one drops a neutron with this precision. You always have a mixture of thousands of levels, and such a mixture moves like a ball.
:::

::: answer exr:vwk-weigh
(b) $9.86 \pm 0.04$ and $9.87 \pm \qty{0.04}{m/s^2}$. (c) 9.80 and $\qty{9.81}{m/s^2}$. (d) No.
:::

::: solution exr:vwk-weigh
(a) By @eq:vwk-heights the heights go with $g^{-1/3}$. The energies $mgh$ go with $g \cdot g^{-1/3} = g^{2/3}$, and so do the frequencies. The exact heights have the same form, with other numbers in front.

(b) So $g$ goes with the power $\frac32$ of a tone:
$$ g = 9.805 \times \left(\frac{464.8}{462.9}\right)^{3/2} = \qty{9.865}{m/s^2} , \qquad g = 9.805 \times \left(\frac{649.8}{647.1}\right)^{3/2} = \qty{9.866}{m/s^2} . $$
The error in percent is $\frac32$ times that of the tone: $\frac32 \times 1.3/464.8 = 0.42$ percent, and the same for the second tone. This is $\qty{0.04}{m/s^2}$.

(c) $9.805 \times (464.8/465.0)^{3/2} = 9.80$ and $9.805 \times (649.8/649.4)^{3/2} = \qty{9.81}{m/s^2}$.

(d) No. The rule makes the tones 0.4 percent too high. The measured tones are also 0.4 percent too high, by chance or because of something in the experiment. The two errors cancel by luck. We know the size of the error of the rule, so we must use the exact levels. Then the result lies 1.5 times its error above the true $g$, and this happens now and then.
:::

::: answer exr:vwk-which-state
(a) $n = 5$. (b) $\qty{46.6}{\micro m}$. (c) $\qty{3.0}{cm/s}$ and $\qty{13}{\micro m}$; half of it fits. (d) The neutron is slower there.
:::

::: solution exr:vwk-which-state
(a) The density has 5 humps, so $n = 5$.

(b) $\qty{16.5}{\micro m} \times 4.75^{2/3} = \qty{46.6}{\micro m}$. This place lies on the outer side of the last hump.

(c) A ball that falls from $h_5$ has $v = \sqrt{2gh_5}$ at the mirror. With $h_5 = \qty{4.66e-5}{m}$ this is $\qty{0.0302}{m/s}$. The wavelength is $h/mv = 6.63 \times 10^{-34}/(1.675 \times 10^{-27} \times 0.0302) = \qty{13.1}{\micro m}$. The zeros should be half a wavelength apart, $\qty{6.5}{\micro m}$. In the figure the first ones are at 0, 6.8 and $\qty{14.2}{\micro m}$. The distances are a little larger, because the neutron gets slower on its way up.

(d) Towards the top the neutron is slower. So its wavelength is longer, and the humps are wider. It also spends more time there, so the humps are higher.
:::

::: answer exr:vwk-hills
(b) 11.6, 7.7 and 7.7. (c) 3.6, 1.9 and 1; $T = 3.3 \times 10^{-5}$, $8.3 \times 10^{-4}$ and $4.4 \times 10^{-4}$. (d) For C.
:::

::: solution exr:vwk-hills
(a) A lets the fewest electrons through, because it is $\qty{2}{eV}$ above their energy on the whole width. B and C have the same width and the same largest value, and in both $\kappa$ falls to zero along slopes. So they have equal exponents. B has one sharp edge, and this gives it a larger front factor. The order is B, C, A.

(b) At the highest point $U - E = \qty{2.0}{eV}$, so $\kappa_0 = 5.123 \times \sqrt2 = \qty{7.245}{nm^{-1}}$. For A it is $G = 2 \times 7.245 \times 0.80 = 11.6$. For B and C it is $\frac23$ of this, 7.7.

(c) A sharp edge has $\varepsilon = \frac13$, so $s = 4\sqrt{\frac13 \times \frac23} = 1.89$. A slope has $s = 1$.

| Hill | Front factor | $e^{-G}$ | $T$ |
| --- | --- | --- | --- |
| A | $1.89^2 = 3.56$ | $9.2 \times 10^{-6}$ | $3.3 \times 10^{-5}$ |
| B | 1.89 | $4.4 \times 10^{-4}$ | $8.3 \times 10^{-4}$ |
| C | 1 | $4.4 \times 10^{-4}$ | $4.4 \times 10^{-4}$ |

(d) For C, where the rule is 21 percent too low. For B it is 6 percent too high, and for A it is right. The rule for soft edges needs a slope that is long compared with the length $\ell$ of @eq:vwk-soft-length. For C this is $\ell = (0.0381/5)^{1/3} = \qty{0.20}{nm}$, and each slope is only $\qty{0.40}{nm}$ long above the energy. The sharp top does not fit the rule either. The slope of B is only half as steep and twice as long.
:::

::: answer exr:vwk-tip
(a) Sharp and soft; $s = 1.95$. (b) $1.6 \times 10^{-7}$ and $4.2 \times 10^{-6}$. (c) 4 percent. (d) For the current it is a factor of 2, for the field it is little.
:::

::: solution exr:vwk-tip
(a) The surface is a sharp edge. Its height over the floor of the metal is $7.0 + 4.5 = \qty{11.5}{eV}$, so $\varepsilon = 7.0/11.5 = 0.609$ and $s = 4\sqrt{0.609 \times 0.391} = 1.95$. At the far end the potential falls evenly, so this is a soft edge with $s = 1$.

(b) At $\qty{4.0}{V/nm}$ the barrier is $4.5/4.0 = \qty{1.125}{nm}$ wide. The exponent is
$$ G = \tfrac43 \times 5.123 \times \sqrt{4.5} \times 1.125 = 16.3 . $$
So $T = 1.95 \times 8.3 \times 10^{-8} = 1.6 \times 10^{-7}$. At $\qty{5.0}{V/nm}$ the exponent is 13.0, and $T = 1.95 \times 2.2 \times 10^{-6} = 4.2 \times 10^{-6}$.

(c) The friend explains the factor 1.95 with a smaller exponent, by $\ln 1.95 = 0.67$. This is 4 percent of 16.3. The exponent goes with 1 divided by the field, so the field comes out 4 percent too large.

(d) It depends on the question. If you want the current from the field, you need the factor. If you want the field from the current, the exponent does the work.
:::

::: answer exr:vwk-nuclei
(a) Better for thorium, uranium and radium, worse for the two kinds of polonium. (b) By 24 powers of ten; $s$ by a factor of 1.3.
:::

::: solution exr:vwk-nuclei
(a) The table shows the computed half-life divided by the measured one.

| Nucleus | Without $s$ | With $s$ |
| --- | --- | --- |
| thorium 232 | 3.9 | 2.8 |
| uranium 238 | 3.7 | 2.6 |
| radium 226 | 2.6 | 1.7 |
| polonium 210 | 0.11 | 0.07 |
| polonium 212 | 0.79 | 0.42 |

A good value is near 1. It gets better for the first three. It gets worse for the two others, where the rule was too fast already.

(b) $4.4 \times 10^{17}/(2.9 \times 10^{-7}) = 1.5 \times 10^{24}$, so 24 powers of ten. The factor $s$ grows from 1.40 to 1.88, by 1.34.

(c) The exponent $G$ runs from 34 to 91 and explains the 24 powers of ten. The factor $s$ is nearly the same for all five nuclei. It cannot change their order, and it moves each half-life by less than a factor of 2.
:::
