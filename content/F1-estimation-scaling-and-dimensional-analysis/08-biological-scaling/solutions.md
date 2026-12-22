---
title: Solutions
---

## Check yourself

::: answer chk:bio-ready
1. $\log_{10} 2000 = 3.30$ and $\log_{10} 0.05 = -1.30$.
2. $16^{3/4} = 8$, so $y$ grows by the factor 8.
3. The slope is $(\log_{10} 30 - \log_{10} 3)/(\log_{10} 100 - \log_{10} 1) = 1/2$.
:::

::: answer chk:bio-allometry
1. $3^{1.6} = 5.8$.
2. Allometric, because the exponent is not 1. The exponent is less than 1, so the part gets a smaller share of the body.
3. The diameter over the length grows as $m^{0.01}$, so by $1000^{0.01} = 1.07$. The bone is only 7 % thicker for its length.
:::

::: answer chk:bio-kleiber
1. $(600/50)^{3/4} = 12^{3/4} = 6.4$ times.
2. No. The law gives $3.475 \times 4^{3/4} = \qty{9.8}{W}$. The two species lie 22 % and 53 % above it, inside the scatter of a factor of 1.5 for one species.
3. The line of the mammals on log axes is curved. Its local slope is smaller for small masses, and Kleiber's table has few small animals and many large ones.
:::

::: answer chk:bio-models
1. $l \propto m^{1/4}$ and $d \propto m^{3/8}$. So the limbs are $16^{1/4} = 2$ times longer and $16^{3/8} = 2.83$ times thicker.
2. $\beta = 4^{-1/2} = 0.50$ and $\gamma = 4^{-1/3} = 0.63$.
3. The second assumption: the capillaries are the same in all animals. If large animals had larger capillaries, each would deliver more flow. The power would no longer be proportional to $N_\mathrm{c}$, and the exponent would change.
:::

::: answer chk:bio-life-times
1. $(70/0.025)^{1/4} = 2800^{1/4} = 7.3$ times.
2. Brody's law gives $217 \times 400^{-0.27} = \qty{43}{min^{-1}}$. The animal is 7 % below it, so it is near the law.
3. The heart rate falls as about $m^{-1/4}$, and the length of life grows as about $m^{1/4}$. In the product the two exponents nearly cancel. With the data, $-0.27 + 0.196 = -0.074$.
:::

::: answer chk:bio-kleiber-lab
1. $1632 \times 4184/86400 = \qty{79.0}{W}$.
2. The variance of one residual is $0.020/10 = 0.0020$, so the uncertainty is $\sqrt{0.0020/8.0} = 0.016$.
3. The two points differ by 1 in $X$, so the error is about $\sqrt{2} \times 0.033 = 0.05$.
:::

## Exercises

::: answer exr:bio-factors
(a) 9. (b) $1/4$.
:::

::: solution exr:bio-factors
(a) $27^{2/3} = 9$.

(b) $16^{\alpha} = 2$ gives $\alpha = \ln 2/\ln 16 = 1/4$.

(c) $y \propto m^{\alpha} \propto (L^{3})^{\alpha} = L^{3\alpha}$.
:::

::: answer exr:bio-crab-phase2
(a) $1.274 \pm 0.024$. (b) 0.8 standard uncertainties above Huxley's value, and much below 1.626. (c) 0.48 and 0.62. Yes.
:::

::: solution exr:bio-crab-phase2
(a) The fit by least squares to the 10 logarithms gives the slope $1.274 \pm 0.024$.

(b) $(1.274 - 1.255)/0.024 = 0.8$, so the fit agrees with Huxley. The slope is much smaller than the $1.626 \pm 0.015$ of the young crabs, so the claw grows more slowly after the change of phase.

(c) $417.6/872.4 = 0.48$ and $1380.0/2235.0 = 0.62$. The share still grows, because the slope is still more than 1. The growth is still allometric.
:::

::: answer exr:bio-rubner-man
(a) $\qty{2.09}{m^2}$. (b) 101 W. (c) Kleiber's law gives 84.1 W, so Rubner's rule is 20 % higher.
:::

::: solution exr:bio-rubner-man
(a) $A = 12.3 \times 70^{2/3} = 12.3 \times 16.98 = 209$ square decimetres, or $\qty{2.09}{m^2}$.

(b) The rule is $1000 \times 4184/86400 = \qty{48.4}{W}$ for each square metre. So $P = 2.09 \times 48.4 = \qty{101}{W}$.

(c) By @eq:bio-kleiber, $P = \qty{84.1}{W}$. The ratio is $101/84.1 = 1.20$. Rubner's rule came from dogs, and it does not carry over exactly to people.
:::

::: answer exr:bio-sphere
(b) 2.54 times. (c) For example, the legs, the arms and the ears add skin, and the body is long, not round.
:::

::: solution exr:bio-sphere
(a) Water has 1 kg in each cubic decimetre, so the sphere has the volume $V = m$ in cubic decimetres. Its radius is $r = (3V/(4\pi))^{1/3}$. So its area is $4\pi r^{2} = (36\pi)^{1/3} V^{2/3} = 4.84\, m^{2/3}$ square decimetres.

(b) $12.3/4.84 = 2.54$.

(c) A sphere has the least area for its volume. A person has limbs, ears and fingers that each add skin, and the trunk is long and flat, not round.
:::

::: answer exr:bio-residuals
(a) $-0.006$. (b) 0.019. (c) Yes, within half a standard uncertainty. (d) There are only three birds, from 0.15 kg to 2 kg.
:::

::: solution exr:bio-residuals
(a) The residuals of the hen, the pigeon and the ring dove are $-0.057$, $+0.007$ and $+0.031$. Their mean is $-0.019/3 = -0.006$.

(b) $s/\sqrt{3} = 0.033/\sqrt{3} = 0.019$.

(c) The mean is $0.006/0.019 = 0.3$ standard uncertainties from zero. The birds lie on the line of the mammals.

(d) The three birds span a factor of 13 in mass. A line for the birds by themselves could have a different slope and still pass near these three points. The test needs birds over a wide range of masses.
:::

::: answer exr:bio-local-exponent
(b) $0.864 \pm 0.024$ at 100 kg and $0.572 \pm 0.022$ at 10 g. (c) 0.023. (d) 2/3 at 0.20 kg and 3/4 at 2.8 kg.
:::

::: solution exr:bio-local-exponent
(a) Write $z = \log_{10} m$, so that $\log_{10} P = c_0 + c_1 z + c_2 z^{2}$. The local exponent is the slope on log axes, $\mathrm{d}(\log_{10} P)/\mathrm{d}z = c_1 + 2 c_2 z$.

(b) At 100 kg, $z = 2$ and the exponent is $0.7179 + 4 \times 0.0365 = 0.864$. Its variance is $u_{c_1}^{2} + 4z^{2} u_{c_2}^{2} + 4z \operatorname{cov}(c_1, c_2) = 5.82 \times 10^{-5} + 4.73 \times 10^{-4} + 5.7 \times 10^{-5}$. So the uncertainty is 0.024. At 10 g, $z = -2$ and the exponent is 0.572. The last term changes sign, so the uncertainty is 0.022.

(c) Without the covariance both give $\sqrt{5.82 \times 10^{-5} + 4.73 \times 10^{-4}} = 0.023$. The estimates of $c_1$ and $c_2$ are correlated, so their errors do not add as independent errors. Here the change is small, about 5 %.

(d) $c_1 + 2 c_2 z = 2/3$ gives $z = -0.70$, so $m = \qty{0.20}{kg}$. The value 3/4 gives $z = 0.44$, so $m = \qty{2.8}{kg}$.
:::

::: answer exr:bio-two-point-error
(a) 0.747. (b) 0.014. (c) It agrees with $0.738 \pm 0.007$.
:::

::: solution exr:bio-two-point-error
(a) The ratio of the heats is $6421/20.2 = 318$, and the ratio of the masses is $388/0.173 = 2243$. The exponent is $\ln 318/\ln 2243 = 0.747$.

(b) The two points differ by $\log_{10} 2243 = 3.35$ in $X$. The error is about $\sqrt{2} \times 0.033/3.35 = 0.014$.

(c) The difference from the fit is 0.009, less than the error of the pair. These two groups are far apart in mass, so they give a fair exponent.
:::

::: answer exr:bio-best-intercept
(c) $S_{XX} = 22.1$, and the standard uncertainty of the slope is 0.0071.
:::

::: hint exr:bio-best-intercept
(a) Set the derivative of $S$ with respect to $a$ to zero. (b) Put the best $a$ into $S$. Write each residual as $(Y - \bar Y) - \alpha (X - \bar X)$, and expand the square. (c) The uncertainty is $\sqrt{S_\text{min}/(n - 2)/S_{XX}}$, with $n = 13$.
:::

::: answer exr:bio-network-count
(a) 9. (b) $\beta = 0.577$ and $\gamma = 0.693$. (c) 59 049.
:::

::: solution exr:bio-network-count
(a) $3^{2} = 9$.

(b) $\beta = 3^{-1/2} = 0.577$ and $\gamma = 3^{-1/3} = 0.693$.

(c) $N_\mathrm{c} = 3^{10} = 59\,049$.

(d) Level $k$ has $3^{k}$ tubes of the radius $\beta^{k} r_0$. Their total cross-section is $3^{k} \pi \beta^{2k} r_0^{2} = (3\beta^{2})^{k} \pi r_0^{2} = \pi r_0^{2}$, because $3\beta^{2} = 1$.
:::

::: answer exr:bio-elastic
(b) 256. (d) 6.35.
:::

::: solution exr:bio-elastic
(a) $8^{2/3} = 4$, so the ratio of the lengths is the ratio of the diameters to the power 2/3.

(b) The mass grows as $l d^{2}$, so the ratio is $4 \times 8^{2} = 256$.

(c) $256^{3/8} = 8$ and $256^{1/4} = 4$. Both agree.

(d) For one shape, each length grows as $m^{1/3}$: $256^{1/3} = 6.35$. The column of elastic similarity is shorter and thicker than this.
:::

::: answer exr:bio-network-volume
(b) 4.85 for $n = 2$.
:::

::: hint exr:bio-network-volume
(a) Use $r_k = \beta^{k} r_0$ and $l_k = \gamma^{k} l_0$, and find $n \beta^{2} \gamma$. (b) The sum is a geometric series with the ratio $n^{-1/3}$. (c) Write $r_0 = r_N \beta^{-N}$ and $l_0 = l_N \gamma^{-N}$, and use $N_\mathrm{c} = n^{N}$.
:::

::: answer exr:bio-mouse-food
About 3 g of dry food each day, 16 % of its mass.
:::

::: solution exr:bio-mouse-food
At rest, $P = 3.475 \times 0.020^{3/4} = \qty{0.185}{W}$. The mean power is three times this, \qty{0.554}{W}. In a day this is $0.554 \times 86400 = \qty{47.9}{kJ}$, so the food is $47.9/15 = \qty{3.2}{g}$. That is 16 % of the 20 g of the mouse. The shrew of @ex:bio-shrew-elephant eats a much larger share, because it is smaller and its insects are wet. The answer is only as good as the factor 3 and the energy of the food.
:::

::: answer exr:bio-human-beats
(a) $2.95 \times 10^{9}$. (b) 69 per minute. (c) 2.2 times the median. (d) About 37 years.
:::

::: solution exr:bio-human-beats
(a) A year has $5.26 \times 10^{5}$ minutes. So $N_\mathrm{b} = 70 \times 80 \times 5.26 \times 10^{5} = 2.95 \times 10^{9}$.

(b) By @eq:bio-heart, $f = 217 \times 70^{-0.27} = \qty{68.9}{min^{-1}}$, close to the 70 of the person.

(c) $2.95 \times 10^{9}/(1.35 \times 10^{9}) = 2.2$.

(d) $1.35 \times 10^{9}/(70 \times 5.26 \times 10^{5}) = 37$ years.
:::
