---
title: A load cell
---

A load cell turns a force into an electrical reading, and its maker calibrates it by hanging known loads and recording the response. The NIST data set Pontius holds such a calibration, 40 readings in two runs over 20 loads from 150 000 to 3 000 000 [@nist-strd-pontius]. The file states no units for the load $x$ or the response $y$. The response climbs from 0.110 to 2.168, and a plot of it looks straight. Is it?

## The line and the quadratic

The file gives no uncertainty for each reading, but the two runs give one. At each load the two readings differ only by the scatter of the cell. Half the squared difference of a pair estimates the variance, and the 20 pairs together give the pure-error standard deviation
$$ s_\mathrm{pe} = \sqrt{\frac{1}{20} \sum_{k=1}^{20} \frac{(y_{k,1} - y_{k,2})^2}{2}} = 2.147 \times 10^{-4} , $$ {#eq:gof-pure-error}
with 20 degrees of freedom. It assumes that the scatter is the same at every load and that the two runs share no drift. We take $u(y_i) = s_\mathrm{pe}$ for every reading. This $u$ is itself uncertain by about $1/\sqrt{2 \times 20}$, or 16 percent, so any $\chi^2$ computed with it is uncertain by about 32 percent. That is far below the differences that follow.

The unweighted line gives residuals up to 0.0043, which is 19.9 times $s_\mathrm{pe}$ (@fig:gof-pontius). They form an arch, negative at both ends and positive in the middle, and each run of readings traces the same arch. So $\chi^2 = 3885$ for $\nu = 38$. In the order of the file, the signs show 5 runs where 20.2 are expected. The probability of 5 runs or fewer is $1.1 \times 10^{-7}$.

::: figure fig:gof-pontius {fig=f2-10-pontius width=1}
The NIST data set Pontius, 40 readings of a load cell in two runs over 20 loads, in the units of the file. (a) The response $y$ against the load $x$ from 150 000 to 3 000 000, with the line and the quadratic, which look the same at this scale. (b) The residuals of the line in units of $s_\mathrm{pe}$, against $x$: run 1 (circles) and run 2 (squares) trace the same arch, from $-19.9$ at the lowest load to about $+11$ and back to $-19.4$ at the highest; $\chi^2 = 3885$ for $\nu = 38$. (c) The residuals of the quadratic in units of $s_\mathrm{pe}$: scatter within $\pm 2.1$ with no pattern; $\chi^2 = 33.8$ for $\nu = 37$.
:::

::: example ex:gof-pontius (The quadratic term of the load cell)
Add the term $Cx^2$ to the line. Find $\Delta\chi^2$ and $C$, and compare the fit with the certified values of NIST.

*Estimate.* The line misses by 20 times $s_\mathrm{pe}$ at the ends. A curve that removes that miss should bring $\chi^2$ down to about $\nu$, so $\Delta\chi^2$ should be in the thousands.

*Solve.* The unweighted quadratic gives $\chi^2 = 33.8$ for $\nu = 37$, so $\Delta\chi^2 = 3885 - 33.8 = 3852$ for one added parameter. The fitted term is $C = -3.1608 \times 10^{-15}$. Its uncertainty $u(C) = 0.0487 \times 10^{-15}$ comes from the scatter about the quadratic, $s = 2.052 \times 10^{-4}$. The ratio $C/u(C)$ is $-65$. With $u = s_\mathrm{pe}$ in place of $s$, it is $-62.1$, and its square is $\Delta\chi^2$, as @sec:gof-model-choice says.

*Check.* The program of this chapter reproduces the seven certified values, the three parameters, their standard deviations and $s$, to 11 digits or more. The probability of a chi-square of 33.8 or more for $\nu = 37$ is 0.62, and the residuals show 19 runs where 20.6 are expected.

*Meaning.* The cell is not linear. At the top load the quadratic term is 1.3 percent of the reading, and at the middle the curve sags 0.0064 below its chord. That sag is small to the eye but 30 times $s_\mathrm{pe}$. A calibration with the line would misread the response near the middle and the ends by up to 20 times the scatter. The quadratic passes both tests of this chapter, $\chi^2$ and the runs.
:::

Two remarks keep this honest. First, the curve comes from the cell, not from a law of physics, so the quadratic is a calibration curve and not a theory. A cubic term would be the next test, and @exr:gof-pontius-cubic tries it. Second, the certified values check the arithmetic of the program, as Norris did in @sec:lsq-millikan. The decision between the line and the quadratic comes from $\chi^2$ and the residuals, which NIST does not certify.

::: check chk:gof-pontius
1. Why can the two runs of Pontius give an uncertainty for each reading when the file states none?
2. The quadratic has $s = 2.052 \times 10^{-4}$ and the pure error $s_\mathrm{pe} = 2.147 \times 10^{-4}$. Do these agree, and what does that say about the model?
:::
