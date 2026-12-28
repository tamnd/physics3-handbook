---
title: Solutions
---

## Check yourself

::: answer chk:hyd-one-particle
1. The kinetic energy splits into one part for the centre of mass and one for the distance (@eq:hyd-split). The attraction depends on the distance only. So the two parts do not know of each other, and the second one is an equation for one particle.
2. By @eq:hyd-units $a$ goes as $\hbar^2$, so the atom is 4 times as large. The energy goes as $\hbar^2/a^2$, that is as $1/\hbar^2$, so it is a quarter.
3. $\varepsilon = -\frac19$. The bottom of the bowl must lie lower, so $l(l + 1) < 9$. This allows $l = 0$, 1 and 2, and it rules out 3 and all larger values.
:::

::: answer chk:hyd-ends
1. $\kappa$ goes as the root of the binding energy. The ratio of the energies is 4, so the tail of the second state is twice as long.
2. It has no node on the way out, and a state without a node is the lowest one in its well.
3. $1/b^2 = 2.25$ and $2/b = 3$. The sum is $-0.75$ units, that is $-\qty{10.2}{eV}$. It is bound, but this is no state with a sharp energy.
:::

::: answer chk:hyd-series
1. $n - l - 1 = 2$ nodes. The series has the powers 0, 1 and 2.
2. Small coefficients are not enough. They get smaller only as those of $e^{2\kappa\rho}$ do, and far out this beats the tail.
3. For $n = 3$ the number $l$ is at most 2, and f means $l = 3$. The energy belongs to 3s, 3p and 3d.
:::

::: answer chk:hyd-counting
1. $2 \times 25 = 50$ states. With $l = 3$ there are $2 \times 7 = 14$.
2. For none of them. All three forces point to the centre, and no direction is special.
3. It is not exactly $1/r^2$. Another planet pulls too, or the law of the force is a little different near the centre.
:::

::: answer chk:hyd-radial
1. The two numbers answer different questions. $|\psi|^2$ is a chance per volume at one point. $|u|^2$ is the chance in a whole shell per length, and a shell with no radius has no volume.
2. For $l = 9$ it is $\frac12(300 - 90)\,a = 105\,a$. For $l = 0$ it is $150\,a$, which is 1.43 times as far.
3. 1s, and then 2s. Both have $l = 0$, so no hill stands in front of the proton.
:::

## One particle

::: answer exr:hyd-gravity
(b) $\qty{1.2e29}{m}$. (c) A thousand times larger. (d) $\qty{2.6e-78}{eV}$.
:::

::: solution exr:hyd-gravity
(a) The product $Gm_\mathrm{e}m_\mathrm{n}$, because the energy of the attraction is $-Gm_\mathrm{e}m_\mathrm{n}/r$.

(b) $a = \hbar^2/(\mu\,Gm_\mathrm{e}m_\mathrm{n})$. The mass $\mu$ is nearly $m_\mathrm{e}$. So
$$ a = \frac{(1.055 \times 10^{-34})^2}{6.67 \times 10^{-11} \times (9.11 \times 10^{-31})^2 \times 1.675 \times 10^{-27}}\;\mathrm{m} = \qty{1.2e29}{m} . $$

(c) The light has travelled $1.3 \times 10^{10} \times \qty{9.5e15}{m} = \qty{1.2e26}{m}$. The atom would be a thousand times larger than this.

(d) $E_\mathrm{R} = Gm_\mathrm{e}m_\mathrm{n}/2a = \qty{4.2e-97}{J}$, or $\qty{2.6e-78}{eV}$. Any other effect is stronger, so there is no such atom. In hydrogen the electric attraction is $2 \times 10^{39}$ times as strong as gravity. You may forget gravity there with a good conscience.
:::

::: answer exr:hyd-shares
(b) 1/1837. (c) $\qty{7.4}{meV}$. (d) One half each.
:::

::: solution exr:hyd-shares
(a) The whole atom has no momentum, so the two momenta are opposite and equally large.

(b) The kinetic energy is $p^2/2m$ with the same $p$. So the two energies are in the ratio $1/m_\mathrm{e}$ to $1/m_\mathrm{p}$, and the proton has the share $m_\mathrm{e}/(m_\mathrm{e} + m_\mathrm{p}) = 1/1837$.

(c) $\qty{13.6}{eV}/1837 = \qty{7.4}{meV}$. All the rest belongs to the electron.

(d) With equal masses each has one half.
:::

::: answer exr:hyd-whole-atom
(a) $\qty{0.18}{nm}$. (c) No.
:::

::: solution exr:hyd-whole-atom
(a) The mass is $M = \qty{1.674e-27}{kg}$. So $\lambda = h/Mv = \qty{6.626e-34}{J.s}/(\qty{1.674e-27}{kg} \times \qty{2200}{m/s}) = \qty{0.18}{nm}$.

(b) The distance between neighbours in a crystal is a few tenths of a nanometre. So the rows of atoms on the surface act as a grating. Besides the mirror beam you expect beams at other angles.

(c) No. The factor with $X$ holds only $M$ and not the state inside. The atom flies as one wave, whatever happens inside it.
:::

## The two ends

::: answer exr:hyd-kink
(a) $c = -1$. (d) Twice as steep. It tells the charge of the nucleus.
:::

::: solution exr:hyd-kink
(a) With $u = \rho + c\rho^2$ the second derivative starts with $2c$. On the other side, $-\frac2\rho\,u - \varepsilon u$ starts with $-2$. The term with $\varepsilon$ has at least one power of $\rho$. So $2c = -2$ and $c = -1$.

(b) $\psi \propto u/\rho = 1 - \rho$ for small $\rho$. The energy does not appear. On the first small step $\Delta\rho$ the function falls by the share $\Delta\rho$.

(c) For 2s the slope at zero, divided by the height, is $-\frac12$ from the bracket and $-\frac12$ from the exponential function. The sum is $-1$. For 3s it is $-\frac23 - \frac13 = -1$.

(d) The attraction is twice as large, $-4/\rho$ in the same units. So $c = -2$, and the kink is twice as steep. In a cloud of electrons each nucleus makes a kink, and its steepness tells the charge of the nucleus. So the kinks show where the nuclei are and which elements they are.
:::

::: answer exr:hyd-other-pulls
(a) A: $s = 1$. B: $s = \frac12$. C: $s = 3$. (b) A and B. (c) For $s > 2$. (d) $b = s^{-1/(2-s)}$.
:::

::: solution exr:hyd-other-pulls
(a) For small $b$ the larger power wins. With $s = 3$ the attraction beats the kinetic energy there, so the curve goes to minus infinity: this is curve C. With $s = 1$ the lowest value is $-1$ at $b = 1$: curve A. With $s = \frac12$ the sum is lowest at $b = 1.59$ with the energy $-1.19$, and far out it rises slowly: curve B.

(b) In the worlds with $s = \frac12$ and $s = 1$. There a best size exists.

(c) For $s > 2$. The kinetic energy goes as $1/b^2$ and cannot keep up. For $s = 2$ it depends on the strength of the attraction.

(d) The derivative is $-2/b^3 + 2s/b^{s+1} = 0$, so $b^{2 - s} = 1/s$ and $b = s^{-1/(2 - s)}$. For $s = 1$ this is $b = 1$. For $s = \frac12$ it is $2^{2/3} = 1.59$.
:::

::: hint exr:hyd-bell
Three equal directions share the kinetic energy, and for one direction you know the bell from the oscillator. For (b) you need $\int_0^\infty\rho\,e^{-2\alpha\rho^2}\,\mathrm{d}\rho = 1/4\alpha$. For (c) use $w = \sqrt\alpha$ as the variable.
:::

::: answer exr:hyd-bell
(c) $\alpha = 8/9\pi = 0.283$, $-\qty{11.5}{eV}$. (d) $\qty{2.1}{eV}$. (e) No.
:::

::: solution exr:hyd-bell
(a) $\psi$ is a product of three bells $e^{-\alpha x^2}$. For one of them the mean of $-\partial^2/\partial x^2$ is $\alpha$. You can check it with the lowest state of the oscillator, where $\alpha = \frac12$ and the mean of $-\partial^2/\partial\xi^2$ is $\frac12$. Three directions give $3\alpha$.

(b) The probability in a shell goes as $\rho^2\,e^{-2\alpha\rho^2}$. The norm is $\int\rho^2\,e^{-2\alpha\rho^2}\,\mathrm{d}\rho = \frac{1}{8\alpha}\sqrt{\frac{\pi}{2\alpha}}$. The mean of $1/\rho$ is $\frac{1}{4\alpha}$ divided by this, and that is $2\sqrt{2\alpha/\pi}$. Times $-2$ it is the result.

(c) With $w = \sqrt\alpha$ the energy is $3w^2 - 4\sqrt{2/\pi}\,w$. It is lowest at $w = \frac23\sqrt{2/\pi} = 0.532$, so $\alpha = 8/9\pi = 0.283$. There the energy is $-8/3\pi = -0.849$, that is $-\qty{11.5}{eV}$.

(d) You miss $\qty{2.1}{eV}$, or 15 %. The bell has no kink at the proton, so it is too low there. And far out it falls much faster than $e^{-\rho}$.

(e) No. The ground state is the lowest state. Any other function is a sum of states with this energy or a higher one, so its mean energy cannot be lower. Chapter 12 makes a method out of this.
:::

## The series

::: answer exr:hyd-third-level
(b) 3s: 1.90 and 7.10. 3p: 6. (c) The chain does not end.
:::

::: solution exr:hyd-third-level
(a) For $l = 0$: $c_1 = 2\,(\frac13 - 1)/2 = -\frac23$, $c_2 = 2\,(\frac23 - 1)/6 \times c_1 = -\frac19 \times (-\frac23) = \frac{2}{27}$, and the next factor is zero. For $l = 1$: $c_1 = 2\,(\frac23 - 1)/4 = -\frac16$, and then the chain ends. For $l = 2$ the first factor is already zero. So the series are $1 - \frac23\rho + \frac{2}{27}\rho^2$, $1 - \frac16\rho$ and 1.

(b) 3s: $\rho^2 - 9\rho + 13.5 = 0$ gives $\rho = 1.90$ and 7.10. 3p: $\rho = 6$.

(c) The first factor is $2\,(\frac43 - 1)/8$, which is not zero, and later ones are larger. The chain never ends, and there is no state.

(d) They are the brackets in the table.
:::

::: answer exr:hyd-which-energy
(a) 0, 1, 2, 2. (b) Below $-1$; between $-1$ and $-\frac14$; twice between $-\frac14$ and $-\frac19$. (c) Curve (d).
:::

::: solution exr:hyd-which-energy
(a) 0, 1, 2 and 2 nodes.

(b) A curve gets one more node each time the energy passes a level. With no node the energy is below $-1$. With one node it lies between $-1$ and $-\frac14$. With two nodes it lies between $-\frac14$ and $-\frac19$. The last two curves are both of this kind.

(c) Curve (d). After its last hill it comes back almost to the axis, and only then does it run away. The closer the energy is to a level, the later the curve leaves the tail. The four energies are $-1.05$, $-0.6$, $-0.2$ and $-0.1112$, and the last one is close to $-\frac19 = -0.1111$.

(d) A node is not enough. The curve must come back to the axis and stay there. Curve (b) runs away soon after its node, and it belongs to an energy far from both levels.
:::

::: answer exr:hyd-photons
(a) Nothing. (b) To $n = 3$. (c) The electron is free with $\qty{2.4}{eV}$. (d) 102.6, 656.5 and $\qty{121.6}{nm}$. (e) $\qty{365}{nm}$, not visible.
:::

::: solution exr:hyd-photons
(a) Nothing. The step to $n = 2$ needs $\qty{10.2}{eV}$, and there is no level at $\qty{10.0}{eV}$ above the ground state.

(b) $13.598 \times \frac89 = \qty{12.09}{eV}$. The atoms go to $n = 3$. A photon changes $l$ by one, so they go to 3p.

(c) The electron leaves with a kinetic energy of $16.0 - 13.6 = \qty{2.4}{eV}$.

(d) From 3 to 1: $\qty{102.6}{nm}$. From 3 to 2: $\qty{656.5}{nm}$, and after it from 2 to 1: $\qty{121.6}{nm}$.

(e) $\qty{3.40}{eV}$ or more, that is $\qty{365}{nm}$ or less. This is in the ultraviolet.
:::

## Counting

::: answer exr:hyd-names
(a) 2s, 4d, 5g. (b) 1, 3, 5, 7. (c) 3, 2, 1, 0. (d) 60.
:::

::: solution exr:hyd-names
(a) 2s, 4d and 5g exist. 1p needs $n \ge 2$, and 3f needs $n \ge 4$.

(b) One 4s, three 4p, five 4d and seven 4f. Together 16.

(c) $n - l - 1$: 3, 2, 1 and 0.

(d) $2 \times (1 + 4 + 9 + 16) = 60$.
:::

::: answer exr:hyd-next-levels
(a) 1.02 and $\qty{0.79}{eV}$. (b) $\qty{330}{nm}$. (c) To 3p, $\qty{1141}{nm}$. (d) $\qty{1.522}{eV}$.
:::

::: solution exr:hyd-next-levels
(a) 5s: $13.606/3.65^2 = \qty{1.02}{eV}$ below the limit. 5p: $13.606/4.14^2 = \qty{0.79}{eV}$. The figure has these levels at $-1.02$ and $-\qty{0.79}{eV}$.

(b) $5.139 - 1.386 = \qty{3.753}{eV}$. The wavelength is $1239.8/3.753 = \qty{330}{nm}$, in the ultraviolet.

(c) 4s has $l = 0$, so the new level has $l = 1$. The only p level below it is 3p. The photon has $3.035 - 1.948 = \qty{1.087}{eV}$, and the wavelength is $\qty{1141}{nm}$, in the infrared.

(d) $\qty{1.522}{eV}$. Hydrogen has $\qty{1.511}{eV}$ for $n = 3$. In 3d the hill keeps the electron out of the core, so it feels the charge $+e$ and nothing else.
:::

::: answer exr:hyd-room
(b) About 11. (c) About 79. (d) The last lines disappear.
:::

::: solution exr:hyd-room
(a) The mean distance to the next atom is about $N^{-1/3}$. So $\frac32n^2a = \frac12N^{-1/3}$, and $n = \bigl(3aN^{1/3}\bigr)^{-1/2}$. This goes as $N^{-1/6}$.

(b) $N^{-1/3} = \qty{21.5}{nm}$. So $n^2 = 21.5/(3 \times 0.0529) = 136$, and $n$ is about 11.6. Levels up to about 11 have room.

(c) $N^{-1/3} = \qty{1}{\micro m}$. So $n^2 = 6300$ and $n = 79$.

(d) The upper levels of the last lines have no room any more, so these lines get broad and disappear. The series ends earlier in a denser gas. From the last line you can see you can estimate the density.
:::

::: hint exr:hyd-turning-ellipse
The energy of the particle is the kinetic energy of the motion in and out plus the effective potential. Nothing else is needed for the distance as a function of the time. The angle grows at a rate that is proportional to $L/\rho^2$.
:::

::: answer exr:hyd-turning-ellipse
(c) $390°$, so it turns forwards by $30°$ in each round. (d) 0.104.
:::

::: solution exr:hyd-turning-ellipse
(a) The effective potential is $L^2/\rho^2 - \beta/\rho^2 - 2/\rho$, and this is ${L'}^2/\rho^2 - 2/\rho$. The distance as a function of the time depends only on the energy and on this potential. So it is the same as for a particle with $L'$ and no extra term.

(b) A particle with $L'$ and no extra term runs on an ellipse. From one closest point to the next its angle grows by $360°$. The rate of its angle is proportional to $L'/\rho^2$. The rate of the true angle is proportional to $L/\rho^2$, with the same $\rho$ at each time. So the true angle is larger by the factor $L/L'$.

(c) $L/L' = \sqrt{2/1.7} = 1.085$. From one closest point to the next the angle grows by $390°$. The ellipse turns forwards by $30°$ in each round.

(d) $\delta\,(3 - \delta) = 0.3$ gives $\delta = 0.104$.

(e) Both show that the attraction is not purely $1/r$: the ellipse does not close, and the levels with different $l$ move apart.
:::

## The distance

::: answer exr:hyd-two-p
(b) $4a$. (c) $5a$. (e) From $1.17a$ to $6.83a$.
:::

::: solution exr:hyd-two-p
We need $\int_0^\infty\rho^k\,e^{-\rho}\,\mathrm{d}\rho = k!$.

(a) $\frac{1}{24}\int\rho^4\,e^{-\rho}\,\mathrm{d}\rho = 24/24 = 1$.

(b) The derivative of $\rho^4\,e^{-\rho}$ is zero at $\rho = 4$. The distance is $4a = \qty{0.21}{nm}$.

(c) $\frac{1}{24}\int\rho^5\,e^{-\rho}\,\mathrm{d}\rho = 120/24 = 5$. The formula gives $\frac12(12 - 2) = 5$.

(d) The curve rises steeply and falls slowly. The long tail moves the mean outwards.

(e) $2/\rho^2 - 2/\rho = -\frac14$ gives $\rho^2 - 8\rho + 8 = 0$. So $\rho = 4 \pm \sqrt8$, that is from $1.17a$ to $6.83a$.
:::

::: answer exr:hyd-whose-counts
(a) 2, 3, 3. (b) 2s, 3d, 3p. (c) (a). (d) The column next to the proton.
:::

::: solution exr:hyd-whose-counts
(a) In (a) the counts end near $15a$, and most of them lie around $5a$. This is $n = 2$. In (b) and (c) they reach beyond $20a$, with most of them near $10a$ to $13a$. This is $n = 3$.

(b) The number of gaps is $n - l - 1$. In (a) there is one gap, so $l = 0$. In (b) there is none, so $l = 2$. In (c) there is one, so $l = 1$. The states are 2s, 3d and 3p.

(c) In experiment (a).

(d) The column next to the proton. In 2s it holds a few counts, in 2p almost none. By $2a$ both states have the same share, 5.3 %, so the sum of all counts below $2a$ would not help.
:::

::: answer exr:hyd-visits
(b) $5.4 \times 10^{-15}$, $6.7 \times 10^{-16}$, $8.5 \times 10^{-27}$. (c) 2s, upwards. (d) With a muon: $186^3 = 6 \times 10^6$ times as often.
:::

::: solution exr:hyd-visits
(a) For 1s $u^2 \approx 4\rho^2$, and the integral from 0 to $\rho_0$ is $\frac43\rho_0^3$. For 2s $u^2 \approx \frac12\rho^2$, which gives $\frac16\rho_0^3$. For 2p $u^2 \approx \frac{1}{24}\rho^4$, which gives $\frac{1}{120}\rho_0^5$.

(b) $\rho_0 = \qty{0.84}{fm}/\qty{52.9}{pm} = 1.59 \times 10^{-5}$. The chances are $5.4 \times 10^{-15}$, $6.7 \times 10^{-16}$ and $8.5 \times 10^{-27}$.

(c) The level 2s. Its electron is in the proton $10^{11}$ times as often. The attraction is weaker there than the equation assumes, so the level moves up a little.

(d) An atom with a muon. Its cloud is 186 times smaller, so $\rho_0$ is 186 times larger. The chance grows by $186^3$, that is by a factor of more than six million.
:::
