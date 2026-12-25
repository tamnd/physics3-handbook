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
(a) The current is the charge for each second, so $R = I/e = \qty{1.0e-9}{A}/\qty{1.602e-19}{C} = \qty{6.24e9}{s^-1}$.

(b) By @eq:wfn-beam the number on each metre is $R/v = 6.24 \times 10^9/(1.64 \times 10^8) = 38$. The mean distance is $\qty{1}{m}/38 = \qty{2.6}{cm}$.

(c) The sample is $\qty{100}{nm}$ thick, and the electrons are $\qty{2.6}{cm}$ apart. The chance that a second one is in the sample at the same time is about $10^{-7}/0.026 = 4 \times 10^{-6}$. The pictures of a microscope also build up from single electrons.
:::

::: answer exr:wfn-two-counters
(a) 0.0037. (b) 0.0036. (c) $s = 2.014 \pm 0.014$. (d) Its weight is ten times smaller.
:::

::: solution exr:wfn-two-counters
(a) The weights are $1/0.0038^2 = 69300$ and $1/0.0119^2 = 7060$. The mean is
$$ \frac{69300 \times 0.0034 + 7060 \times 0.0064}{69300 + 7060} = 0.0037 . $$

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
