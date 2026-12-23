---
title: Solutions
---

## Check yourself

::: answer chk:sys-ready
1. $s/\sqrt{10} = 1.5/\sqrt{10}\ \mathrm{mm} = \qty{0.474}{mm}$.
2. The middle, 0.3 ms, with $u = 0.6/\sqrt{12}\ \mathrm{ms} = \qty{0.173}{ms}$.
3. $\zeta = 0.12/\sqrt{0.03^2 + 0.04^2} = 0.12/0.05 = 2.4$. That is beyond the limit of 2 in @eq:cmb-compatible, so they fail the test, and you should look for a cause.
4. There are $5 - 1 = 4$ degrees of freedom, so $R_\mathrm{B} = \sqrt{20/4} = 2.24$.
:::

::: answer chk:sys-what
1. Both tend to $\mu + \qty{2.0}{g}$, since the offset is in every reading. The mean of 4 scatters by $0.5/\sqrt{4}\ \mathrm{g} = \qty{0.25}{g}$, and the mean of 400 by $0.5/\sqrt{400}\ \mathrm{g} = \qty{0.025}{g}$.
2. The coefficient of expansion, 0.427 mm against 0.327 mm from the temperature. Halving $u(\alpha)$ halves that part, to 0.213 mm, and gives $u(c) = \qty{0.391}{mm}$.
3. The shift is the same in every reading, so it moves all the dots together. The spread of the dots depends only on the differences between readings, and the shift cancels in each difference.
:::

::: answer chk:sys-finding
1. By $\theta_0^2/8$, with $\theta_0 = \qty{0.3491}{rad}$: 1.52 percent. The exact period gives 1.516 percent.
2. A calibration error of the scale multiplies every reading by the same factor $1 + \epsilon$. The density is the ratio $m\rho_\mathrm{w}/m_\mathrm{w}$, so the factor appears above and below and cancels.
3. Both can share an error. Examples are the same tape for both lengths, the same constant in both models, or the same amplitude of a pendulum that neither corrects.
:::


::: answer chk:sys-michelson
1. By @eq:sys-michelson $\varphi$ is inversely proportional to $V$, so it changes by $150/299\,852 = 5.0 \times 10^{-4}$ of itself. For a small angle the deflection changes by the same fraction, $114 \times 5.0 \times 10^{-4}$ mm $= \qty{0.057}{mm}$.
2. The values of one day share an error that changes from day to day. So the daily means scatter by more than $s/\sqrt{n}$ of the values within a day. The 100 values then carry less information than 100 independent readings.
3. That the listed errors were all the errors, and that the 100 values were independent, so that their mean had a small probable error. The day-to-day effect and the two errors of 1891 broke both.
:::

::: answer chk:sys-history
1. $z = (6.674\,30 - 6.674\,08)/0.000\,31 = 0.71$. The shift is well inside the old uncertainty.
2. Four shifts that come from one cause count as four entries but are one piece of evidence. So the 60 values hold fewer independent tests than 60, and the counts of 33, 9 and 5 are less sure than the histogram suggests.
3. Not by itself. Among Bailey's constants 14 percent of the pairs disagree by more than 3, and 7.8 percent by more than 5. So a gap of 4 happens about one time in ten. It is a reason to look for an error, not to discard the result.
:::

## Systematic errors and how to find them

::: answer exr:sys-predict-check
(a) No. (b) No: his result lay 151.5 km/s above $c$. (c) No: 33 of the 60 shifts exceeded 1, where a normal law predicts 19.0.
:::

::: solution exr:sys-predict-check
(a) No. The mean of $n$ readings tends to $\mu + b$, and only the scatter falls as $1/\sqrt{n}$ (@sec:sys-what). (b) No. His 299 944 km/s lay 151.5 km/s above $c$, three times his bound of 51 km/s (@sec:sys-michelson). (c) No. Of 60 shifts, 33 exceeded one old uncertainty where a normal law predicts 19.0, and 5 exceeded three, where it predicts 0.16 (@sec:sys-history).
:::

::: answer exr:sys-mse
(b) 1.530 mm, 0.561 mm, 0.335 mm and 0.304 mm. (c) At $n = 25$.
:::

::: solution exr:sys-mse
(a) From @eq:sys-model, $\bar{x} = \mu + b + \bar{e}$, so $\bar{x} - \mu = b + \bar{e}$. Square and average: $\langle (b + \bar{e})^2 \rangle = b^2 + 2b\langle \bar{e} \rangle + \langle \bar{e}^2 \rangle = b^2 + \sigma^2/n$. (b) $\sqrt{0.30^2 + 1.5^2/n}$ mm gives 1.530 mm, 0.561 mm, 0.335 mm and 0.304 mm. (c) At $n = (\sigma/b)^2 = 25$, where both terms are 0.09 mm². Beyond it the error of the mean can fall only from 0.424 mm to 0.30 mm, however many readings you take.
:::

::: answer exr:sys-cold-tape
(a) $c = \qty{-1.401}{mm}$ and $L = \qty{15.22860}{m}$. (b) $u(c) = \qty{0.213}{mm}$.
:::

::: solution exr:sys-cold-tape
(a) $\Delta t = -8.0$ °C, so $c = \bar{x}\,\alpha\,\Delta t = 15.2300 \times 11.5 \times 10^{-6} \times (-8.0)\ \mathrm{m} = \qty{-1.401}{mm}$. The cold tape is shorter and reads long, and $L = \qty{15.22860}{m}$. (b) The temperature gives $\bar{x}\,\alpha\,u(t) = \qty{0.175}{mm}$ and the coefficient $\bar{x}\,u(\alpha)\,\lvert \Delta t \rvert = \qty{0.122}{mm}$, so $u(c) = \qty{0.213}{mm}$. (c) The part of $u(\alpha)$ grows with $\lvert \Delta t \rvert$ and with the length. Both are smaller here: 8.0 °C against 15.0 °C, and 15.23 m against 28.45 m.
:::

::: answer exr:sys-amplitude-15
(a) 1.0085857. (b) Low by 0.855 percent. (c) $u = 0.0023$, or 0.23 percent.
:::

::: solution exr:sys-amplitude-15
(a) $\theta_0 = \qty{0.2618}{rad}$ and $\theta_0^2/16 = 0.0042837$, so the factor is 1.0085857. (b) Low by 0.855 percent, from the exact period. The first approximation $\theta_0^2/8$ gives 0.857 percent. (c) The derivative of the factor is $2(1 + \theta_0^2/16)\,\theta_0/8 = 0.06573$ per radian. With $u(\theta_0) = \qty{0.03491}{rad}$, the factor has $u = 0.0023$, or 0.23 percent. That is less than a third of the error of 0.86 percent that the correction removes.
:::

::: answer exr:sys-coin-stacks
(a) No. (b) The method: weigh the coins in water. (c) One coin holds the same fraction of air as the stack.
:::

::: solution exr:sys-coin-stacks
(a) No. Each coin adds the same air, so the fraction of air, and the density, stay the same for every stack. (b) Change the method rather than the count: weigh the coins in water, as in @ex:sys-coin. The number of coins is a condition that this error does not depend on. (c) The caliper on the rim reads the thickest part of the coin. The relief and the hollows of the face lie inside that thickness. So one coin holds the same fraction of air as the stack.
:::

::: answer exr:sys-drift
(a) $\qty{0.0030}{g}$. (b) Yes: the slope is 13 times its standard uncertainty. (c) The reading near the middle of the run; the residual scatter of 0.0081 g. (d) Let the scale warm up first, or weigh the mass against a known mass in turn.
:::

::: solution exr:sys-drift
(a) $s/\sqrt{40} = \qty{0.0030}{g}$. (b) Yes. The slope is 13 times its standard uncertainty. (c) The mean estimates the reading near the middle of the run, at about 20 minutes, not a property of the mass. The residual scatter of 0.0081 g describes the scale at rest. The value of (a) is not a valid uncertainty, since the readings do not scatter about one value. (d) Let the scale warm up until the readings stop climbing, or set it to zero before each reading. Better still, weigh the mass against a known mass in turn, so that the drift is common to both.
:::

## Michelson and the history of the constants

::: answer exr:sys-michelson-temp
(a) 2.7 standard uncertainties, and 77 km/s over the run. (b) Within the days the slope is compatible with zero, but the data cannot rule the effect out. (c) For example the radius, the adjustment of the mirrors or the hour of the readings. (d) Change the temperature within a day, in a random order.
:::

::: solution exr:sys-michelson-temp
(a) $2.42/0.89 = 2.7$ standard uncertainties, and $2.42 \times 32$ km/s $= \qty{77}{km/s}$ over the run. (b) Within the days the slope is $0.34 \pm 1.08$ km/s per °F, compatible with zero. The effect lives in the differences between days. But the within-day slope is also only 1.9 of its uncertainties below 2.42, so the data cannot rule the effect out either. (c) Anything that changed with the day: the radius, the adjustment of the mirrors, the hour of the readings or the eye of the observer. The radius changed only in the later days. (d) Change the temperature on purpose within a day, in a random order. Heat the apparatus, or read in the cool morning and the warm noon.
:::

::: answer exr:sys-alpha-term
(b) $\delta\alpha/\alpha = +4.66 \times 10^{-9}$. (c) The term predicts $-4.66 \times 10^{-9}$; the other $0.25 \times 10^{-9}$ came from other new theory and data.
:::

::: solution exr:sys-alpha-term
(a) Hold $a_\mathrm{e}$ fixed: $0 = \delta a_\mathrm{e} = \delta\alpha/(2\pi) + \delta A\,(\alpha/\pi)^4$. So $\delta\alpha = -2\pi\,\delta A\,(\alpha/\pi)^4$, and dividing by $\alpha$ gives $\delta\alpha/\alpha = -2\,\delta A\,(\alpha/\pi)^3$. (b) $\delta A = -0.1861$ and $(\alpha/\pi)^3 = 1.253 \times 10^{-8}$, so $\delta\alpha/\alpha = +4.66 \times 10^{-9}$. Then $\alpha^{-1}$ falls by $4.66 \times 10^{-9}$ of itself, 6.8 times the relative uncertainty of 2006, $6.86 \times 10^{-10}$. (c) The term predicts $-4.66 \times 10^{-9}$ against the $-4.41 \times 10^{-9}$ observed. The rest, $0.25 \times 10^{-9}$, came from the other new theory and data of 2010.
:::

::: hint exr:sys-alpha-term
Differentiate $a_\mathrm{e}$ with respect to $\alpha$ and to the coefficient. Keep only $\tfrac12(\alpha/\pi)$ in the first derivative, and set the sum of the two changes to zero.
:::

::: answer exr:sys-viscosity
(a) $1831.4 \times 10^{-7}$, 0.41 percent above Millikan's value. (b) $4.798 \times 10^{-10}$ esu, 81 percent of the gap. (c) 0.49 percent in $e$.
:::

::: solution exr:sys-viscosity
(a) $\eta = 1824 \times (4.803\,20/4.774)^{2/3} \times 10^{-7} = 1831.4 \times 10^{-7}$, only 0.41 percent above Millikan's value. (b) $e = 4.774 \times (1830.0/1824)^{3/2} \times 10^{-10}$ esu $= 4.798 \times 10^{-10}$ esu. It closes 81 percent of the gap and leaves 0.12 percent. (c) A 0.33 percent error in $\eta$ gives 0.49 percent in $e$, five times the part in a thousand that Millikan quoted. Repeating the drops could not reveal it, because every drop used the same $\eta$. Only an uncertainty for $\eta$ in the budget would have shown it.
:::

::: answer exr:sys-rydberg
(a) $-5.35$. (b) The adjustments share their inputs, and so their error. (c) $\lvert\zeta\rvert = 5.31$.
:::

::: solution exr:sys-rydberg
(a) $(3 - 351)/65 = -5.35$. (b) Each adjustment used most of the inputs of the one before, the same hydrogen spectra and the same radius of the proton. Values that share their inputs share their error, so their agreement tests nothing. (c) $\lvert\zeta\rvert = 351/\sqrt{65^2 + 12^2} = 5.31$.
:::

::: answer exr:sys-tails
(a) 52 times and $1.9 \times 10^{21}$ times. (b) 0.160 and $4.29 \times 10^{-4}$. (c) The fraction beyond 3, not the one beyond 10.
:::

::: solution exr:sys-tails
(a) At $z = 3$, $0.14/0.0027 = 52$ times as often. At $z = 10$, $0.029/(1.5 \times 10^{-23}) = 1.9 \times 10^{21}$ times. (b) Beyond 3: $\tfrac12(0.0027) + \tfrac12(0.317) = 0.160$. Beyond 10, the wide half gives $\tfrac12 P(\lvert Z \rvert > 3.33) = 4.29 \times 10^{-4}$, and the narrow half nothing. (c) It explains the fraction beyond 3, 0.16 against 0.14. Beyond 10 it gives 68 times too few. So some of the missed errors must be ten or more times the stated uncertainties: their sizes spread over a wide range.
:::

::: hint exr:sys-tails
Each half adds half of its own fraction. For the half with standard deviation 3, a disagreement of $z$ is $z/3$ in units of its own standard deviation.
:::

::: answer exr:sys-kj
(a) $1.018\,000\,109$ V. (b) It rose by $1.96 \times 10^{-7}$. (c) The conventional values gave every laboratory the same answer, and that mattered more than the offset.
:::

::: solution exr:sys-kj
(a) The conventional volt is smaller than the SI volt by the factor $K_\mathrm{J}/K_\mathrm{J\text{-}90}$, since $K_\mathrm{J\text{-}90}$ is too large by $1.067 \times 10^{-7}$. So the cell has $1.018 \times (1 + 1.067 \times 10^{-7})$ V $= 1.018\,000\,109$ V, 0.109 µV more. (b) $V^2$ rises by $2 \times 1.067 \times 10^{-7}$ and $R$ by $1.78 \times 10^{-8}$, so the power rises by $1.96 \times 10^{-7}$. (c) The two effects reproduced the volt and the ohm far better than anyone could relate them to the SI. Every laboratory got the same answer from the conventional values, and that agreement mattered more than the small offset.
:::
