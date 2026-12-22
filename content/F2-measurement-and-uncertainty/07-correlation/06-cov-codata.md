---
title: Correlated constants
---

Look up the mass of the proton and the mass of the electron, and then their ratio. The ratio is known better than either mass. How can a ratio be surer than the two numbers it divides? The answer is a shared error, on the largest scale in physics. CODATA, the task group that recommends the values of the fundamental constants, adjusts them all together from hundreds of measurements [@mohr2025]. So many constants come from the same few experiments, and their uncertainties are not independent. For this reason CODATA publishes the correlation coefficient of every pair. The data set `codata-correlations` holds 17 constants and 10 of these pairs, as NIST serves them.

## Why two masses share an error

Where does the electron get its mass in the tables? Since 2019 the Planck constant $h$ and the speed of light $c$ are exact. So the mass of the electron comes from the Rydberg constant $R_\infty$ and the fine-structure constant $\alpha$, as $m_\mathrm{e} = 2hR_\infty/(c\,\alpha^2)$. $R_\infty$ is known to about 1 part in $10^{12}$, and it hardly matters. $\alpha$ is known to 1.5 parts in $10^{10}$, and its square doubles that in $m_\mathrm{e}$, to 3.07 parts in $10^{10}$.

The proton follows the electron. Penning traps measure the ratio of the two masses as a ratio of frequencies, far better than either mass. Its mass is then that of the electron times this ratio. So the error of $\alpha$ enters both masses in full, like the scale factor of the tape in @sec:cov-shared-error.

Now divide. The ratio $m_\mathrm{p}/m_\mathrm{e}$ has the powers $1$ and $-1$, so by @eq:cov-power a strong positive correlation cancels in it. The calibration of the scale cancelled in the same way in @ex:cov-ratio.

::: example ex:cov-codata (The ratio of the proton and electron masses)
`codata-correlations` gives $m_\mathrm{e} = 9.1093837139(28) \times 10^{-31}$ kg and $m_\mathrm{p} = 1.67262192595(52) \times 10^{-27}$ kg, with $r(m_\mathrm{e}, m_\mathrm{p}) = 0.99845$. The digits in brackets are the standard uncertainty in the last digits. Find $u_\mathrm{r}(m_\mathrm{p}/m_\mathrm{e})$ with the correlation and without it.

*Estimate.* Each mass is known to about 3 parts in $10^{10}$. With $r$ near 1, the ratio keeps only the part that is not shared. That is about $\sqrt{2(1 - r)} = 0.056$ of each, or near 2 parts in $10^{11}$.

*Solve.* $u_\mathrm{r}(m_\mathrm{e}) = 28/91093837139 = 3.0738 \times 10^{-10}$ and $u_\mathrm{r}(m_\mathrm{p}) = 52/167262192595 = 3.1089 \times 10^{-10}$. By @eq:cov-power with the powers $-1$ and $1$, in units of $10^{-20}$,
$$ u_\mathrm{r}^2\Bigl( \frac{m_\mathrm{p}}{m_\mathrm{e}} \Bigr) = 3.0738^2 + 3.1089^2 - 2 \times 0.99845 \times 3.0738 \times 3.1089 = 0.03086 , $$
so $u_\mathrm{r}(m_\mathrm{p}/m_\mathrm{e}) = 1.757 \times 10^{-11}$. What if we had treated the masses as independent? They would give $\sqrt{3.0738^2 + 3.1089^2} \times 10^{-10} = 4.37 \times 10^{-10}$, 25 times as large.

*Check.* CODATA gives the ratio itself as $m_\mathrm{p}/m_\mathrm{e} = 1836.152673426(32)$, with $u_\mathrm{r} = 32/1836152673426 = 1.74 \times 10^{-11}$. The two agree to 1 percent, and the small gap has a cause. Our result is a small difference of two numbers near 19, so the rounding of the inputs shows in it. Half a unit more in the 28 of $m_\mathrm{e}$ moves it to $1.748 \times 10^{-11}$. @fig:cov-codata draws the pair.
:::

::: figure fig:cov-codata {fig=f2-07-codata width=1}
Correlated constants from `codata-correlations`. (a) The ellipse of the relative errors of $m_\mathrm{e}$ and $m_\mathrm{p}$, in parts in $10^{10}$, for $r = 0.99845$: a thin ellipse along the diagonal. Dashed lines of constant $m_\mathrm{p}/m_\mathrm{e}$ run parallel to it, and the ellipse crosses few of them. (b) The relative standard uncertainty of four ratios of constants, on a log scale, as published (bars) and as it would be from independent constants (open circles): $m_\mathrm{p}/m_\mathrm{e}$, $m_\mathrm{n}/m_\mathrm{p}$, $A_\mathrm{r}(\mathrm{e})$ and $A_\mathrm{r}(\mathrm{p})$.
:::

## Use the published value when there is one

That 1 percent gap is a warning. When $r$ is close to $\pm 1$, the formula subtracts two nearly equal numbers. Then the rounding of $r$ and of the uncertainties to a few digits decides the answer. Take the deuteron and the proton, with $r = 0.99991$. The five published digits of $r$ give a $u_\mathrm{r}$ of their ratio three times the one CODATA publishes. So compute with the full matrix when you have it, and use the published value of a ratio when CODATA gives one.

A less extreme pair behaves well. For the neutron and the proton, $r = 0.61281$. The formula gives $u_\mathrm{r}(m_\mathrm{n}/m_\mathrm{p}) = 4.0 \times 10^{-10}$, the published value to two digits, against $5.95 \times 10^{-10}$ without the correlation.

Can two constants move in opposite directions? Yes. $\alpha$ and $m_\mathrm{e}$ have $r = -0.99999$, because $m_\mathrm{e}$ goes as $1/\alpha^2$: an error that raises $\alpha$ lowers $m_\mathrm{e}$. This time the product gains. $\alpha^2 m_\mathrm{e} = 2hR_\infty/c$ keeps only the uncertainty of $R_\infty$.

::: check chk:cov-codata
1. Two constants are each known to 4 parts in $10^{10}$, with $r = 0.98$. Find $u_\mathrm{r}$ of their ratio.
2. Why does a negative correlation between $\alpha$ and $m_\mathrm{e}$ help in the product $\alpha^2 m_\mathrm{e}$, while a positive one helps in the ratio $m_\mathrm{p}/m_\mathrm{e}$?
:::
