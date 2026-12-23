---
title: Misconceptions
---

A result can be measured well and still be reported badly. Six wrong ideas about reporting turn up in lab reports and in papers. Each comes here with the evidence of this chapter that settles it, and together they answer the Predict.

::: misconception mis:rpt-k-two (An interval of two standard uncertainties always holds 95 percent)
The rule holds when the output is close to normal and $u_\mathrm{c}$ is well known (@sec:rpt-expanded). This answers the first question of the Predict. A $t$ distribution with 4 degrees of freedom puts only 88.4 percent within $\pm 2u$. A rectangle puts all of its spread there. The caliper of @sec:rpt-dof, with $\nu_\mathrm{eff} = 6.9$, gets 90.8 percent from $k = 2$. Only for the milestone, with $\nu_\mathrm{eff} = 254.1$, does $k = 2$ give 95.34 percent, and the Monte Carlo run confirms it (@sec:rpt-milestone-lab). Find the shape and $\nu_\mathrm{eff}$ before you pick $k$.
:::

::: misconception mis:rpt-digits (Printing more digits makes a result more precise)
The digits of an uncertainty mean something only as far as the uncertainty is itself known. This answers the second question of the Predict. An uncertainty from $\nu$ degrees of freedom is uncertain by about $1/\sqrt{2\nu}$: 24 percent for ten readings and 4.3 percent for the milestone (@sec:rpt-rounding). So 0.014312944 m/s² carries two digits of information, and the other seven are noise that looks like precision. Print $u_\mathrm{c}$ and $U$ with at most two significant digits, and round the value to the same place.
:::

::: misconception mis:rpt-round-early (Rounding the intermediate steps to three digits does no harm)
Each early rounding adds an error that the budget does not hold. Rounding $T_0 = \qty{1.798621}{s}$ to 1.80 s moves $g$ by $\qty{0.015024}{m/s^2}$, 0.78 of its standard uncertainty (@sec:rpt-rounding). Even 1.799 s moves it by a fifth of $u_\mathrm{c}$. The final budget of @tbl:rpt-final adds eleven terms, and its $\nu_\mathrm{eff}$ depends on the fourth powers of each. Keep every digit until the last line, and round only what is printed.
:::

::: misconception mis:rpt-overlap (Results whose error bars do not overlap disagree)
Bars of $\pm u$ stop touching at $\zeta = 1.41$, while the test of @eq:cmb-compatible allows $\lvert \zeta \rvert$ up to 2 (@sec:rpt-plots). This answers the third question of the Predict. In @fig:rpt-overlap two results $2.4u$ apart have separate bars, yet $\zeta = 1.70$, and they are compatible. Two results $3.4u$ apart with bars of $\pm 2u$ overlap, yet $\zeta = 2.40$. Bars of $s$, of $s/\sqrt{n}$ and of $U$ differ by a factor of up to 3.2, so a plot must say which it shows. Compute $\zeta$, with the covariance where there is one.
:::

::: misconception mis:rpt-notebook (A notebook is only for the one who keeps it)
The notebook is the record that lets someone else check a result, or you a year later (@sec:rpt-notebook). The lab of Chapter 12 could reuse the drops of Chapter 8 only because they were kept as read. The final budget needed each input with its $u$ and its degrees of freedom, and these come from the notebook, not from memory. A reading struck out with its reason, written before the mean was known, shows that the result did not steer the choice.
:::

::: misconception mis:rpt-agreement (Agreement with a reference value shows that the budget is right)
Agreement shows only that the gap is small next to the uncertainty. This answers the fourth question of the Predict. The milestone agrees with normal gravity at 49.21° with $\zeta = 0.85$ (@sec:rpt-milestone-lab). Yet its band $g \pm U$ meets the curve of $\gamma_0$ at every latitude from 30.4° to the pole. A budget twice too large would also pass, and so would one that misses an effect smaller than $U$. A failed comparison is more telling: a reader in Hanoi with the same value would get $\zeta = 2.46$ and know that something is missing.
:::
