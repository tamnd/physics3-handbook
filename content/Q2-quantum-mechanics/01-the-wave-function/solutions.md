---
title: Solutions
---

## Check yourself

::: answer chk:wfn-two-slits
1. With $\cos 60^\circ = 1/2$, @eq:wfn-cross-term gives $P_{12} = 1 + 1 + 2 \times 1/2 = 3$. This is more than the sum 2, because the two arrows still point mostly the same way.
2. At one electron a second there is nearly always no other electron in the apparatus. So an electron from slit 1 has no partner to hit, and the pattern comes out the same. No electron is lost. The bright places get more than $P_1 + P_2$, and this makes up for the dark places.
3. An extra phase common to both waves changes nothing. If only the wave of slit 1 gets $90^\circ$, the relative phase changes by $90^\circ$. The stripes then move by a quarter of the distance between two stripes, under a hump that stays in place.
:::

::: answer chk:wfn-density
1. The probability is the density times the length: $0.4 \times 0.5 = 0.20$. The unit of $\Psi$ is $\unit{nm^{-1/2}}$. The whole area is $0.4 \times 2.5 = 1$, as it must be.
2. No. The standard deviation is about $\sqrt{400} = 20$, and 375 is $25/20 = 1.25$ standard deviations low. That happens often.
3. $|\Psi|^2$ is a probability for each unit of length. Only its product with a length is a probability, and this product is never larger than 1. The density of a particle in a box $\qty{0.1}{nm}$ wide is $\qty{10}{nm^-1}$.
:::

::: answer chk:wfn-normalization
1. The integral of 1 over $\qty{4}{nm}$ is $\qty{4}{nm}$, so $N = 1/\sqrt{\qty{4}{nm}} = \qty{0.5}{nm^{-1/2}}$.
2. Both are right. The two waves differ by the factor $-1 = e^{i\pi}$, a phase common to the whole wave. No count depends on it.
3. Neither. The area under $f^2 = 1$ grows without end as you take more of the line, and the area under $e^{2x/b}$ grows even faster. The first is a limit of long wave trains and is still useful. The second grows without limit at large $x$ and describes no particle.
:::

::: answer chk:wfn-three-slits
1. Four slits have $4 \times 3/2 = 6$ pairs, so there are six pair terms. No term joins three ways: a square multiplies only two factors.
2. By @eq:wfn-three-sum, $P_{ABC} = 0 + 2 + 2 - 1 - 1 - 1 = 1$. The amplitudes of $A$ and $B$ cancel, and slit $C$ gives its own count.
3. The detector also counts in the dark, and this count $P_0$ is part of every other count. In $\varepsilon$ four counts have a plus and three have a minus, so one $P_0$ remains. You must measure it and subtract it.
:::

::: answer chk:wfn-expectation
1. The mean is $15/5 = \qty{3}{nm}$. The squares of the distances are 4, 1, 1, 0 and 16, with the mean 4.4, so the standard deviation is $\qty{2.1}{nm}$. The place that came out most often is $\qty{2}{nm}$. The single result at $\qty{7}{nm}$ pulls the mean to the right.
2. By symmetry $\langle x \rangle = \qty{2}{nm}$. For an even box $\Delta x = a/\sqrt{12} = \qty{1.15}{nm}$.
3. The friend finds the first place again and again, because the first measurement leaves the electron in a narrow state there. To find $\langle x \rangle$, prepare a hundred electrons in the state of the box, and measure each of them once.
:::

::: answer chk:wfn-current
1. By @eq:wfn-books, $j(x_2) = 0.010 + 0.025 = \qty{0.035}{fs^-1}$. More flows out on the right than comes in on the left.
2. The lowest state is a real function times a phase common to all places, so $j = 0$ everywhere. It is a sum of a wave to the right and an equal wave to the left. The two currents cancel.
3. Not in general. The density at this moment does not tell the phase. One of the particles may move to the right and the other to the left.
:::

::: answer chk:wfn-momentum
1. $\Delta p = \hbar/(2s)$ falls to a third. The mean kinetic energy goes with $(\Delta p)^2$ and falls to a ninth.
2. It is $\hbar k$. The real function has the mean momentum zero, and the factor $e^{ikx}$ adds $\hbar k$ to each of its plane waves.
3. The mean is zero because momenta to the left and to the right are equally probable. A measurement still finds one of them, and the mean kinetic energy is not zero. No normalized state has a kinetic energy of zero, since a wave that never changes with $x$ cannot be normalized.
:::

::: answer chk:wfn-newton
1. For the first three. The force of $U = Cx^4$ does not grow evenly with $x$, so the mean force differs from the force at the mean.
2. The mean is near $x = 0$. Each measurement finds the particle near $\qty{-10}{nm}$ or near $\qty{10}{nm}$, each about half of the time, and never near the mean.
3. The mass grows with the third power of the diameter, so it is 1000 times larger, and so is the time. It becomes 4000 days, about eleven years.
:::

::: answer chk:wfn-lab
1. The stripes come half as far apart, since their distance is $\lambda L/d$. The wide patch depends on the width of a slit. It stays the same if the edges cut lines of the same width.
2. The mark of the centre. The middle of the wide patch stays on it, whichever slit is open.
3. The two amplitudes have different lengths there, so they cannot cancel fully. What is left is $(\sqrt{P_1} - \sqrt{P_2})^2$, as in @exr:wfn-unequal.
:::

## Problems

::: answer exr:wfn-faster-electrons
(a) $\qty{25.0}{pm}$. (b) $\qty{0.0920}{mrad}$ and $\qty{0.0460}{mrad}$. (c) No.
:::

::: solution exr:wfn-faster-electrons
(a) The momentum $p = \sqrt{2m_\mathrm{e}E}$ grows with the root of the energy, so it doubles. The wavelength $\lambda = h/p$ is half as large: $\qty{50.07}{pm}/2 = \qty{25.0}{pm}$.

(b) The angle between two stripes is $\lambda/d$, so it is half of $\qty{0.1841}{mrad}$, which is $\qty{0.0920}{mrad}$. The first dark place is at half of this, $\qty{0.0460}{mrad}$.

(c) The hump ends at $\lambda/a$, and the stripes are $\lambda/d$ apart. Their ratio $d/a = 4.4$ does not contain the wavelength. The whole pattern shrinks by the factor 2, and the number of stripes under the hump stays the same.
:::

::: answer exr:wfn-unequal
(a) 9 and 1. (b) 16 and 4. (c) 10 and 13. (d) The short arrow cannot cancel the long one.
:::

::: solution exr:wfn-unequal
(a) The counts are the squares: $3^2 = 9$ and $1^2 = 1$.

(b) The sum is longest when the arrows point the same way: $(3 + 1)^2 = 16$. It is shortest when they are opposite: $(3 - 1)^2 = 4$.

(c) @eq:wfn-cross-term gives $P_{12} = 9 + 1 + 2 \times 3 \times 1 \times \cos\delta = 10 + 6\cos\delta$. At $90^\circ$ the cosine is 0 and the count is 10. At $60^\circ$ it is $1/2$ and the count is 13.

(d) The end of the sum lies on the circle in part (a) of the figure. The circle has the radius 1 about a point at the distance 3 from the start, and it never reaches the start. A dark place needs two arrows of equal length.
:::

::: answer exr:wfn-third
(a) For $\delta$ between $120^\circ$ and $240^\circ$. (b) One third. (c) Between $\qty{0.061}{mrad}$ and $\qty{0.123}{mrad}$.
:::

::: solution exr:wfn-third
(a) With equal slits $P_{12} = 2P_1(1 + \cos\delta)$. The count goes down if this is less than $P_1$, so if $\cos\delta < -1/2$. That holds for $\delta$ between $120^\circ$ and $240^\circ$.

(b) This range is $120^\circ$ of the $360^\circ$ of one stripe, so one third.

(c) By @eq:wfn-delta one turn of $\delta$ belongs to $\lambda/d = \qty{0.1841}{mrad}$. The region goes from one third to two thirds of this angle, from $\qty{0.061}{mrad}$ to $\qty{0.123}{mrad}$. The first dark place, at $\qty{0.092}{mrad}$, is in its middle.
:::

::: answer exr:wfn-total
(b) About 3100. (c) Half.
:::

::: solution exr:wfn-total
(a) The terms $P_1$ and $P_2$ do not depend on $\delta$. The mean of the third term contains
$$ \frac{1}{2\pi}\int_0^{2\pi}\cos\delta\,\mathrm{d}\delta = \frac{1}{2\pi}\left[\sin\delta\right]_0^{2\pi} = 0 . $$
So the mean of $P_{12}$ is $P_1 + P_2$.

(b) Over whole stripes the interference moves electrons but does not change their number. Two equal slits send twice as many as one, so one slit sends about $6200/2 = 3100$.

(c) The count is above the sum where $\cos\delta > 0$. That is half of each turn, so half of each stripe.
:::

::: answer exr:wfn-phase-voltage
(a) In the tube the kinetic energy is $E + eV_0$. The change of energy is small, so $eV_0 = \Delta(p^2/2m_\mathrm{e}) = v\,\Delta p$, and $\Delta k = \Delta p/\hbar = eV_0/(\hbar v)$. Over the length $l$ the phase grows by $\Delta k\,l$ more than without the tube. This is $\varphi$. (b) $\varphi = \pi$ needs $V_0 = \pi\hbar v/(el) = \qty{30}{mV}$. (c) A twentieth of the distance between stripes is $\varphi = 2\pi/20$, and this needs $V_0 = \qty{3.0}{mV}$. The potential must be constant to about this value while the picture builds up. (d) Patches of dirt or charge on the walls easily make potentials of this size. This is one reason for a thin coat of gold on such slits: a metal keeps its whole surface close to one potential.
:::

::: hint exr:wfn-phase-voltage
How does the wave number $k$ in the tube differ from the one outside? The phase of a wave grows by $kl$ over the length $l$. Use that $eV_0$ is tiny compared with $E$.
:::

::: answer exr:wfn-read-density
(b) 0.30 and 0.30. (c) $\qty{0.548}{nm^{-1/2}}$. (d) The phase.
:::

::: solution exr:wfn-read-density
(a) Add the areas of the three steps: $0.10 \times 1 + 0.30 \times 2 + 0.15 \times 2 = 1.00$.

(b) From 1 to $\qty{2}{nm}$ the area is $0.30 \times 1 = 0.30$. From 2.5 to $\qty{4}{nm}$ it has two parts, $0.30 \times 0.5 + 0.15 \times 1 = 0.30$.

(c) $|\Psi| = \sqrt{\qty{0.30}{nm^-1}} = \qty{0.548}{nm^{-1/2}}$.

(d) The density gives only the absolute value of $\Psi$. The phase can change from place to place, and the figure does not show it.
:::

::: answer exr:wfn-strip-scatter
(a) $287 \pm 16$. (b) 2.1 below. (c) $573 \pm 23$.
:::

::: solution exr:wfn-strip-scatter
(a) The expected number is $Np = 5240 \times 0.0547 = 286.6$. By @eq:wfn-scatter the standard deviation is $\sqrt{286.6 \times 0.9453} = 16.5$.

(b) The difference is $286.6 - 252 = 34.6$, which is $34.6/16.5 = 2.1$ standard deviations. A distance of two or more happens in about one of twenty strips. With 50 strips on the screen you expect a few such cases.

(c) Twice the electrons give twice the expected number, 573. The standard deviation grows only by $\sqrt{2}$, to 23.
:::

::: answer exr:wfn-how-many
(a) The two ideas differ by $(1 - q)p_0N$ counts, and the scatter is about $\sqrt{p_0N}$. Five standard deviations need $N = 25/[p_0(1 - q)^2]$. (b) About 1700, 3800 and 94000 electrons. (c) Half an hour, one hour and 26 hours. (d) The four strips together have four times the counts at the same $q$, so you need a quarter of the electrons.
:::

::: hint exr:wfn-how-many
Follow the steps to @eq:wfn-needed, with $p_1 = qp_0$. For part (d), treat the four strips as one strip with $4p_0$ in place of $p_0$.
:::

::: answer exr:wfn-cryo
(a) 4.5, which is 22 percent. (b) No. (c) About 500.
:::

::: solution exr:wfn-cryo
(a) The scatter is $\sqrt{20} = 4.5$, and $4.5/20 = 0.22$.

(b) No. A change of 5 percent is one electron, and the count scatters by more than four. The protein in one picture is hidden in the noise.

(c) The sum of $M$ pictures has $20M$ electrons on each square, with the relative scatter $1/\sqrt{20M}$. For 0.01 you need $20M = 10^4$, so $M = 500$. In practice the molecules lie in many directions and some pictures are bad, and the programs use far more.
:::

::: answer exr:wfn-tent
(a) $N = \sqrt{3/(2b)} = \qty{0.866}{nm^{-1/2}}$. (b) $7/8 = 0.875$.
:::

::: solution exr:wfn-tent
(a) The two sides are equal, so
$$ \int_{-b}^{b}\left(1 - \frac{|x|}{b}\right)^2\mathrm{d}x = 2\int_0^b\left(1 - \frac{x}{b}\right)^2\mathrm{d}x = 2 \times \frac{b}{3} = \frac{2b}{3} . $$
So $N = \sqrt{3/(2b)}$. For $b = \qty{2.0}{nm}$ this is $\sqrt{\qty{0.75}{nm^-1}} = \qty{0.866}{nm^{-1/2}}$.

(b) The outer part, from $b/2$ to $b$ on both sides, has the same shape with half the width and half the height. Its square is a quarter as high and half as wide, so it holds $1/8$. The inner part holds $7/8$. The integral from 0 to $b/2$ gives the same: $1 - (1/2)^3 = 7/8$.

(c) The friend used $\Psi$ as if it were the density. The square makes the high middle count more and the low edges count less, so the true probability of the middle is larger.
:::

::: answer exr:wfn-behind-slits
(a) $N = 1/\sqrt{2a} = \qty{0.0898}{nm^{-1/2}}$. (b) $1/2$ for every $\varphi$.
:::

::: solution exr:wfn-behind-slits
(a) $|\Psi|^2$ is $N^2$ over both openings, because $|e^{i\varphi}| = 1$. The integral is $2aN^2 = 1$, so $N = 1/\sqrt{2a} = 1/\sqrt{\qty{124}{nm}} = \qty{0.0898}{nm^{-1/2}}$.

(b) The probability is $N^2a = 1/2$. It does not depend on $\varphi$.

(c) Directly behind the wall the two waves do not overlap. At each place at least one of them is zero, so the third term of @eq:wfn-cross-term is zero. On the way to the screen both waves spread. There they overlap, and the relative phase decides between bright and dark.
:::

::: answer exr:wfn-tails
(a) $N = \sqrt{b/\pi}$. (b) $1/2$. (c) $n > 1/2$.
:::

::: solution exr:wfn-tails
(a) The integral over the whole line is
$$ \int_{-\infty}^{\infty}\frac{\mathrm{d}x}{x^2 + b^2} = \frac{1}{b}\left[\arctan\frac{x}{b}\right]_{-\infty}^{\infty} = \frac{1}{b}\left(\frac{\pi}{2} + \frac{\pi}{2}\right) = \frac{\pi}{b} . $$
So $N = \sqrt{b/\pi}$.

(b) Between $-b$ and $b$ the bracket is $\pi/4 + \pi/4 = \pi/2$, half of the whole. The probability is $1/2$.

(c) The density falls as $x^{-2n}$. The integral of $x^{-2n}$ from some place to $X$ is proportional to $X^{1 - 2n}$ plus a constant. It stays finite for large $X$ if $1 - 2n < 0$, so if $n > 1/2$. For $n = 1/2$ the integral is a logarithm, and it grows without limit.

(d) A wave function that falls as $|x|^{-1/4}$ goes to zero, but its square falls as $|x|^{-1/2}$. The area grows as $\sqrt{X}$, without limit.
:::

::: answer exr:wfn-beam-current
(a) $6.2 \times 10^9$. (b) 38 on each metre, $\qty{2.6}{cm}$ apart. (c) No.
:::

::: solution exr:wfn-beam-current
(a) The current is the charge for each second, so $R = I/e = \qty{1.0e-9}{A}/\const{e} = \qty{6.24e9}{s^-1}$.

(b) By @eq:wfn-beam the number on each metre is $R/v = 6.24 \times 10^9/(1.64 \times 10^8) = 38$. The mean distance is $\qty{1}{m}/38 = \qty{2.6}{cm}$.

(c) The sample is $\qty{100}{nm}$ thick, and the electrons are $\qty{2.6}{cm}$ apart. The chance that a second one is in the sample at the same time is about $10^{-7}/0.026 = 4 \times 10^{-6}$. The pictures of a microscope also build up from single electrons.
:::

::: answer exr:wfn-two-counters
(a) 0.0037. (b) 0.0036. (c) $s = 2.014 \pm 0.014$. (d) Its weight is ten times smaller.
:::

::: solution exr:wfn-two-counters
(a) The weights are $1/0.0038^2 = 69300$ and $1/0.0119^2 = 7060$. The mean is $\frac{69300 \times 0.0034 + 7060 \times 0.0064}{69300 + 7060} = 0.0037$.

(b) The standard deviation is $1/\sqrt{69300 + 7060} = 0.0036$.

(c) $s - 2 = 0.0037/0.26 = 0.014$, and $0.0036/0.26 = 0.014$. So $s = 2.014 \pm 0.014$. The square lies one standard deviation away, in agreement with Born's rule.

(d) The second result has a standard deviation three times as large, so its weight is ten times smaller. It moves the mean by only a tenth of the difference of the two.
:::

::: answer exr:wfn-eight-runs
(a) $\varepsilon = 120$. (b) 157. (c) $\kappa = 0.019 \pm 0.025$, in agreement with zero. (d) About 640 times longer.
:::

::: solution exr:wfn-eight-runs
(a) $\varepsilon = 9330 - (4028 + 4110 + 4133) + (1040 + 1012 + 1061) - 52 = 120$.

(b) A sign does not change a variance, so all eight add: the sum of all the counts is 24766. The standard deviation is $\sqrt{24766} = 157$.

(c) Each pair term is the pair minus its two single counts plus the dark count, because a dark count is subtracted once too often. So $I_{AB} = 4028 - 1040 - 1012 + 52 = 2028$, $I_{BC} = 2089$ and $I_{AC} = 2084$. Their sum is $\delta_2 = 6201$. Then $\kappa = 120/6201 = 0.019$, with the standard deviation $157/6201 = 0.025$. Zero lies within one standard deviation, so the counts agree with Born's rule.

(d) The relative scatter falls as one over the root of the time. From 0.0254 to 0.001 it must fall by the factor 25.4, so the time grows by $25.4^2$, about 640. The class would then have to look for errors that are the same in every round.
:::

::: answer exr:wfn-dead-time
(a) In one second the counter registers about $r$ photons and is blind for the time $r\tau$. The photons of this time, a part $r\tau$ of all, are lost. (b) At the centre the true rates are $r_1$, $4r_1$ and $9r_1$. The loss in $\varepsilon$ is $r_1^2\tau(9^2 - 3 \times 4^2 + 3 \times 1^2) = 36r_1^2\tau$, and $\delta_2$ is about $6r_1$. So $\kappa = -6r_1\tau$. (c) With $9r_1 = \qty{1.0e5}{s^-1}$, $\kappa = -6 \times 1.11 \times 10^4 \times 5.0 \times 10^{-8} = -0.0033$. (d) $6r_1\tau < 0.001$ gives $9r_1 < \qty{3.0e4}{s^-1}$.
:::

::: hint exr:wfn-dead-time
The true rates at the centre are in the ratio $1 : 4 : 9$. Put $r - r^2\tau$ into $\varepsilon$ for each case. The terms with $r$ cancel, and the terms with $r^2$ do not.
:::

::: answer exr:wfn-read-mean
(a) $\qty{2.45}{nm}$. (b) $\langle x^2 \rangle = \qty{7.53}{nm^2}$ and $\Delta x = \qty{1.24}{nm}$. (c) About 153. (d) No.
:::

::: solution exr:wfn-read-mean
(a) The three steps hold the probabilities 0.10, 0.60 and 0.30, and their middles are at 0.5, 2 and $\qty{4}{nm}$. The sum $0.10 \times 0.5 + 0.60 \times 2 + 0.30 \times 4$ is 2.45, so $\langle x \rangle = \qty{2.45}{nm}$.

(b) Over a step from $x_1$ to $x_2$ the integral of $x^2$ is $(x_2^3 - x_1^3)/3$. The differences $x_2^3 - x_1^3$ of the three steps are 1, 26 and $\qty{98}{nm^3}$. With the heights 0.10, 0.30 and $\qty{0.15}{nm^-1}$ the sum of the products is $\qty{22.6}{nm^2}$. A third of it is $\langle x^2 \rangle = \qty{7.53}{nm^2}$. Subtract $2.45^2 = 6.00$ and take the root: $\Delta x = \qty{1.24}{nm}$.

(c) From $\Delta x/\sqrt{N} = \qty{0.10}{nm}$ follows $N = (1.237/0.10)^2 = 153$.

(d) No. The place $\qty{4.4}{nm}$ lies in the last step, where 30 percent of the particles are found. It is 1.6 standard deviations from the mean, and one result says little about a mean.
:::

::: answer exr:wfn-exponential-mean
(a) $\langle x \rangle = 0$ and $\Delta x = b/\sqrt{2}$. (b) 0.757.
:::

::: solution exr:wfn-exponential-mean
(a) The density $e^{-2|x|/b}/b$ is the same on both sides, so it balances at 0. Then
$$ \langle x^2 \rangle = \frac{2}{b}\int_0^{\infty} x^2e^{-2x/b}\,\mathrm{d}x = \frac{2}{b} \times \frac{b^3}{4} = \frac{b^2}{2} , $$
and $\Delta x = b/\sqrt{2}$.

(b) The probability to be farther than $x$ from the centre is $e^{-2x/b}$. With $x = b/\sqrt{2}$ this is $e^{-\sqrt{2}} = 0.243$. So 0.757 lies inside.

(c) The few results far out in the tails count strongly in $\langle x^2 \rangle$ and make $\Delta x$ large. The range $\pm\Delta x$ then covers more of the high middle. So "two thirds lie within one standard deviation" is a rule for the Gaussian, not for every density.
:::

::: answer exr:wfn-marks
(a) From $A$ to $B$ it falls by $\qty{0.020}{fs^-1}$. From $B$ to $C$ it grows by $\qty{0.040}{fs^-1}$, and from $C$ to $D$ by $\qty{0.020}{fs^-1}$. (b) It grows by $\qty{0.040}{fs^-1}$. (c) By about 0.08. (d) At $D$ probability flows to the left.
:::

::: solution exr:wfn-marks
(a) What comes in at the left mark minus what goes out at the right mark: $0.030 - 0.050 = -0.020$ for $A$ to $B$, $0.050 - 0.010 = 0.040$ for $B$ to $C$, and $0.010 - (-0.010) = 0.020$ for $C$ to $D$, all in $\unit{fs^-1}$.

(b) The sum of the three is $-0.020 + 0.040 + 0.020 = 0.040$. The two outer marks give the same: $0.030 - (-0.010) = 0.040$. The currents at $B$ and $C$ drop out, because what leaves one stretch enters the next.

(c) If the currents do not change much in this time, $0.040 \times 2.0 = 0.08$.

(d) The probability passes $D$ from the right to the left. So the stretch from $C$ to $D$ gets probability through both of its ends.
:::

::: answer exr:wfn-mirror
(a) 16 percent. (b) 84 percent of the incoming current. (c) $\qty{0.194}{nm}$. (d) The density swings between 0 and 4, and the current is zero.
:::

::: solution exr:wfn-mirror
(a) Let the incoming wave have $|A| = 1$. The density swings between $(1 - |B|)^2$ and $(1 + |B|)^2$. The roots of 0.36 and 1.96 are 0.6 and 1.4, so $|B| = 0.4$. The part that comes back is $|B|^2 = 0.16$.

(b) By @ex:wfn-two-way the current is $v(|A|^2 - |B|^2)$. That is $1 - 0.16 = 0.84$ of the incoming current. These electrons pass the foil or stay in it.

(c) The two waves are $e^{ikx}$ and $e^{-ikx}$, so their relative phase changes by $2k$ for each unit of length. A bright stripe follows after $\pi/k$, half a wavelength. For $\qty{10}{eV}$ the wave number is $k = \sqrt{2mE}/\hbar = \qty{16.2}{nm^-1}$, and $\pi/k = \qty{0.194}{nm}$.

(d) Then $|B| = 1$. The density swings between 0 and 4, and between the stripes there are places with no electrons at all. The current is zero: as many electrons go to the left as to the right.
:::

::: answer exr:wfn-spreading-current
(b) Away from the centre on both sides, and at the centre it is zero. (c) The place $\sigma$ itself moves outwards, as fast as the probability there. (d) $\tau = \qty{17.3}{fs}$, and the velocity is $s/\tau = \hbar/(2ms) = \Delta p/m = \qty{5.8e4}{m/s}$.
:::

::: hint exr:wfn-spreading-current
For (a), compute $\partial\rho/\partial t$ and $\partial j/\partial x$, and compare them. In (c), a mark that moves with the velocity $u$ is passed by $j - \rho u$ in each second. In (d), $\sigma$ is close to $st/\tau$ when $t$ is much larger than $\tau$.
:::

::: answer exr:wfn-squeeze
(a) $\qty{1.05e-24}{kg m/s}$ and $\qty{3.81}{eV}$. (b) $\qty{5.27e-20}{kg m/s}$ and $\qty{5.19}{MeV}$. (c) The formula gives $\qty{9.5}{GeV}$, far above the rest energy $\qty{0.511}{MeV}$, so it does not hold. The right energy is about $\qty{99}{MeV}$.
:::

::: solution exr:wfn-squeeze
(a) By @eq:wfn-gaussian-dp, $\Delta p = \hbar/(2 \times \qty{0.050}{nm}) = \qty{1.05e-24}{kg m/s}$. The energy $(\Delta p)^2/(2m)$ is $\qty{3.81}{eV}$, four times the value of @ex:wfn-gaussian-energy, because the state is half as wide.

(b) The same steps with $s = \qty{1.0}{fm}$ and the mass of a proton give $\Delta p = \qty{5.27e-20}{kg m/s}$ and $\qty{5.19}{MeV}$. Energies in nuclei are of this size.

(c) The momentum is the same as in (b), and the mass is 1836 times smaller, so the formula gives $\qty{9.5}{GeV}$. The formula $p^2/(2m)$ holds only for energies far below $mc^2$. For a momentum this large the energy is close to $pc$, which is $\qty{99}{MeV}$.

(d) An electron in the nucleus would need an energy of about $\qty{100}{MeV}$. The electrons that come out in beta decay have a few MeV at most, and no known force would hold an electron with 100. So they are made at the moment of the decay.
:::

::: answer exr:wfn-screen-momentum
(a) $\qty{2.44e-27}{kg m/s}$ and $\qty{1.22e-27}{kg m/s}$. (b) $p_x = nh/d$ with a whole number $n$. The energy does not appear. (c) Zero. (d) In $|\Phi|^2$.
:::

::: solution exr:wfn-screen-momentum
(a) The bright stripe is at the angle $\qty{0.1841}{mrad}$, so $p_x = p\,\theta = \qty{1.323e-23}{kg m/s} \times 1.841 \times 10^{-4} = \qty{2.44e-27}{kg m/s}$. The first dark place is at half the angle and has half of this momentum.

(b) The bright stripes are at $\theta = n\lambda/d$, and $\lambda = h/p$. So $p_x = p\,\theta = nh/d$. The momentum of the beam drops out. Faster electrons get the same sideways momenta from the slits, and the angles are smaller only because the forward momentum is larger.

(c) The pattern is the same on both sides, so the mean is zero.

(d) In $|\Psi|^2$ directly behind the slits you see two boxes, whatever $\varphi$ is. The stripes on the far screen move with $\varphi$, and they are the graph of $|\Phi|^2$. The momentum density shows what the density in position hides, and the other way round.
:::

::: answer exr:wfn-boost
(a) $j = (\hbar k_0/m)f^2$. (b) $\langle p \rangle = \hbar k_0$. (d) $K_0 = \qty{0.0095}{eV}$, about 1 percent.
:::

::: solution exr:wfn-boost
(a) The absolute value of $e^{ik_0x}$ is 1, so $|\Psi|^2 = f^2$. The angle of the arrow is $k_0x$, and @eq:wfn-current-phase gives $j = (\hbar k_0/m)f^2$.

(b) The first law of @eq:wfn-ehrenfest came from $\langle p \rangle = m\int j\,\mathrm{d}x$. With $\int f^2\,\mathrm{d}x = 1$ this is $\hbar k_0$.

(c) The derivative is $\partial\Psi/\partial x = (f' + ik_0f)\,e^{ik_0x}$. Since $f$ is real, the square of its absolute value is $f'^2 + k_0^2f^2$. Put this into @eq:wfn-kinetic. The first term gives $K_0$, and the second gives $\hbar^2k_0^2/(2m)$.

(d) For a Gaussian $K_0 = \hbar^2/(8ms^2)$, by @eq:wfn-gaussian-dp. For an electron with $s = \qty{1.0}{nm}$ this is $\qty{0.0095}{eV}$, a hundredth of the value in @ex:wfn-gaussian-energy. The mean energy is $\qty{1.01}{eV}$, and $K_0$ is about 1 percent of it.
:::

::: answer exr:wfn-neutron-fall
(a) $\qty{15.9}{cm}$. (b) $\Delta x = \qty{5.7}{mm}$. (c) No. (d) To $\qty{0.057}{mm}$.
:::

::: solution exr:wfn-neutron-fall
(a) The flight takes $t = 180/1000 = \qty{0.180}{s}$. The force is constant, so the centre falls like a stone, $\frac12gt^2 = \qty{0.159}{m}$.

(b) The momentum spread is $\Delta p = \hbar/(2s)$, and it gives velocities that scatter by $\hbar/(2ms) = \qty{0.0315}{m/s}$. In $\qty{0.180}{s}$ this becomes $\qty{5.7}{mm}$. The starting width of $\qty{1.0}{\micro m}$ does not matter any more.

(c) No. By @eq:wfn-ehrenfest the centre feels the mean force $-mg$, however broad the packet is.

(d) The mean of $N$ results scatters by $\Delta x/\sqrt{N} = \qty{5.7}{mm}/100 = \qty{0.057}{mm}$. That is less than a thousandth of the fall. In the real experiment the size and the directions of the beam matter much more.
:::

::: answer exr:wfn-quartic
(b) $\Delta x$ may be at most $0.058\,X$. (c) The two forces are equal for every width. (d) Zero.
:::

::: hint exr:wfn-quartic
Write $x = X + u$, where $u$ is the distance from the centre. For a symmetric packet $\langle u \rangle = \langle u^3 \rangle = 0$, and $\langle u^2 \rangle = (\Delta x)^2$.
:::

::: answer exr:wfn-lab-data
(a) $d = \qty{0.20}{mm}$, and the paper is $\qty{0.10}{mm}$ thick. (b) $\qty{0.040}{mm}$. (c) Nine. (d) 44.3 lux at the centre and 0.5 lux at the dark place.
:::

::: solution exr:wfn-lab-data
(a) From the third stripe above to the third below there are six stripes, so one takes $82/6 = \qty{13.7}{mm}$. Then $d = \lambda L/\qty{13.7}{mm} = \qty{0.20}{mm}$. One blade takes $\qty{0.10}{mm}$ of this, and the paper the other $\qty{0.10}{mm}$.

(b) The patch of one slit ends at the angle $\lambda/a$, so $a = \lambda L/\qty{68}{mm} = \qty{0.040}{mm}$.

(c) The patch ends after $68/13.7 = 5.0$ stripes on each side. The fifth bright stripe falls on the dark end of the patch and is missing. So you see the central stripe and four on each side, nine in all.

(d) First subtract the dark reading: 9.8 and 12.2 lux. The amplitudes are the roots, 3.130 and 3.493. In step they give $(3.130 + 3.493)^2 = 43.9$, and the sensor shows 0.4 more, 44.3 lux. Out of step they give $(3.493 - 3.130)^2 = 0.1$, and the sensor shows 0.5 lux. The hole in front of the sensor averages a little, so the real readings will be less extreme.
:::
