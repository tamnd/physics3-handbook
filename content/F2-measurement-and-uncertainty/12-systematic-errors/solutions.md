---
title: Solutions
---

## Check yourself

::: answer chk:sys-what
1. Both tend to $\mu + \qty{2.0}{g}$, since the offset is in every reading. The mean of 4 scatters by $0.5/\sqrt{4}\ \mathrm{g} = \qty{0.25}{g}$, and the mean of 400 by $0.5/\sqrt{400}\ \mathrm{g} = \qty{0.025}{g}$.
2. The coefficient of expansion, 0.427 mm against 0.327 mm from the temperature. Halving $u(\alpha)$ halves that part, to 0.213 mm, and gives $u(c) = \qty{0.391}{mm}$.
3. The shift is the same in every reading, so it moves all the dots together. The spread of the dots depends only on the differences between readings, and the shift cancels in each difference.
:::

::: answer chk:sys-finding
1. By $\theta_0^2/8$, with $\theta_0 = \qty{0.3491}{rad}$: 1.52 percent. The exact period gives 1.516 percent.
2. A calibration error of the scale multiplies every reading by the same factor $1 + \epsilon$. The density is the ratio $m\rho_\mathrm{w}/m_\mathrm{w}$, so the factor appears above and below and cancels.
3. Both can share an error, such as the same tape for both lengths, the same constant in both models, or the same amplitude of a pendulum that neither corrects.
:::

## Systematic errors and how to find them

::: answer exr:sys-mse
(a) From @eq:sys-model, $\bar{x} = \mu + b + \bar{e}$, so $\bar{x} - \mu = b + \bar{e}$. Square and average: $\langle (b + \bar{e})^2 \rangle = b^2 + 2b\langle \bar{e} \rangle + \langle \bar{e}^2 \rangle = b^2 + \sigma^2/n$. (b) $\sqrt{0.30^2 + 1.5^2/n}$ mm gives 1.530 mm, 0.561 mm, 0.335 mm and 0.304 mm. (c) At $n = (\sigma/b)^2 = 25$, where both terms are 0.09 mm². Beyond it the error of the mean can fall only from 0.424 mm to 0.30 mm, however many readings you take.
:::

::: answer exr:sys-cold-tape
(a) $\Delta t = -8.0$ °C, so $c = \bar{x}\,\alpha\,\Delta t = 15.2300 \times 11.5 \times 10^{-6} \times (-8.0)\ \mathrm{m} = \qty{-1.401}{mm}$. The cold tape is shorter and reads long, and $L = \qty{15.22860}{m}$. (b) The temperature gives $\bar{x}\,\alpha\,u(t) = \qty{0.175}{mm}$ and the coefficient $\bar{x}\,u(\alpha)\,\lvert \Delta t \rvert = \qty{0.122}{mm}$, so $u(c) = \qty{0.213}{mm}$. (c) The part of $u(\alpha)$ grows with $\lvert \Delta t \rvert$ and with the length, and both are smaller here: 8.0 °C against 15.0 °C, and 15.23 m against 28.45 m.
:::

::: answer exr:sys-amplitude-15
(a) $\theta_0 = \qty{0.2618}{rad}$ and $\theta_0^2/16 = 0.0042837$, so the factor is 1.0085857. (b) Low by 0.855 percent, from the exact period. The first approximation $\theta_0^2/8$ gives 0.857 percent. (c) The derivative of the factor is $2(1 + \theta_0^2/16)\,\theta_0/8 = 0.06573$ per radian. With $u(\theta_0) = \qty{0.03491}{rad}$, the factor has $u = 0.0023$, or 0.23 percent. That is less than a third of the error of 0.86 percent that the correction removes.
:::

::: answer exr:sys-coin-stacks
(a) No. Each coin adds the same air, so the fraction of air, and the density, stay the same for every stack. (b) Change the method rather than the count: weigh the coins in water, as in @ex:sys-coin. The number of coins is a condition that this error does not depend on. (c) The caliper on the rim reads the thickest part of the coin, and the relief and the hollows of the face are inside that thickness. So one coin holds the same fraction of air as the stack.
:::

::: answer exr:sys-drift
(a) $s/\sqrt{40} = \qty{0.0030}{g}$. (b) Yes. The slope is 13 times its standard uncertainty. (c) The mean estimates the reading near the middle of the run, at about 20 minutes, not a property of the mass. The residual scatter of 0.0081 g describes the scale at rest. The value of (a) is not a valid uncertainty, since the readings do not scatter about one value. (d) Let the scale warm up until the readings stop climbing, or set it to zero before each reading. Better still, weigh the mass against a known mass in turn, so that the drift is common to both.
:::
