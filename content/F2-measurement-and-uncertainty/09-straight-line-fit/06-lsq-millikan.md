---
title: Planck's constant from 1916
---

In 1916 Robert Millikan published the stopping potentials of light on sodium, to test Einstein's law of the photoelectric effect [@millikan1916]. The law is a line, $V = (h/e)\nu - \phi/e$, with the slope $h/e$. How well do his readings fix that slope, and how should a fit weigh them?

## Two stages of fitting

Millikan shone six lines of a mercury lamp on a fresh surface of sodium. For each line he set four or five potentials $P$ on the sodium and read the current as the deflection $D$ of an electrometer. The current falls to zero at the stopping reading $P_\mathrm{s}$, and near that point $\sqrt{D}$ is close to a line in $P$. So a first fit of $\sqrt{D}$ against $P$ gives $P_\mathrm{s} = -A_1/B_1$, where the line crosses zero. Volume Q1 does the same in its chapter on the photoelectric effect (@sec:pho-millikan). It finds the same six readings: $-2.029$, $-1.462$, $-1.294$, $-0.887$, $-0.332$ and $+0.595$ V.

The first fits also give the uncertainty of each $P_\mathrm{s}$, which Volume Q1 did not use. Each fit has equal weights, so $u(A_1)$, $u(B_1)$ and $u(A_1, B_1)$ come from its scatter by @eq:lsq-s. $P_\mathrm{s}$ is a ratio of the two parameters, so
$$ u^2(P_\mathrm{s}) = \frac{u^2(A_1) + P_\mathrm{s}^2\, u^2(B_1) + 2 P_\mathrm{s}\, u(A_1, B_1)}{B_1^2} . $$ {#eq:lsq-u-ps}
The six values of $u(P_\mathrm{s})$ lie between 0.014 and 0.034 V, and Millikan himself put the error of a stopping reading near 0.02 V. Without the covariance term the six values would be 0.05 to 0.26 V, ten to twenty times too large for the first three lines. The readings lie far from $P = 0$, so $A_1$ and $B_1$ are almost fully correlated, and only the covariance cancels that shared error.

Each first fit has only 2 or 3 degrees of freedom, so these $u(P_\mathrm{s})$ are themselves uncertain by 40 to 50 percent. They still serve to set the weights, since the fitted line depends only on their ratios.

## The weighted fit

The frequencies come from the wavelengths in air, $\nu = c/\lambda$, and are known far better than $P_\mathrm{s}$, so the first condition of @sec:lsq-weighted holds. @fig:lsq-millikan shows both stages.

::: figure fig:lsq-millikan {fig=f2-09-millikan width=1}
Millikan's readings for sodium, 1916. (a) The first stage: $\sqrt{D}$ against $P$ for the six lines of mercury. Each set of four or five points has its own least-squares line, extended to the axis $\sqrt{D} = 0$. The crossings are the six stopping readings. (b) The second stage: the stopping readings against the frequency, from $5.49 \times 10^{14}$ Hz to $11.83 \times 10^{14}$ Hz, and the weighted line. The bars, one standard uncertainty from the first fits, are smaller than the dots. (c) The residuals of panel (b) in units of their uncertainties, between $-2.3$ and $+1.3$.
:::

The unweighted fit reproduces Volume Q1: $h/e = (4.1712 \pm 0.0565) \times 10^{-15}$ V s, where the $u$ comes from the scatter, $s = 0.028$ V. With the modern $e$, that is $h = (6.683 \pm 0.091) \times 10^{-34}$ J s.

::: example ex:lsq-millikan (h/e from Millikan's sodium)
Fit $P_\mathrm{s} = A + B\nu$ to the six readings with the weights $1/u^2(P_\mathrm{s})$. Find $h/e$ with its uncertainty, and compare it with the exact value.

*Estimate.* From the first to the last line, $P_\mathrm{s}$ rises by 2.62 V while $\nu$ rises by $6.34 \times 10^{14}$ Hz. The slope is near $4.1 \times 10^{-15}$ V s.

*Solve.* The weights give the six lines 26.7, 18.9, 10.7, 21.9, 17.4 and 4.5 percent of the total, in order of frequency. The line 2535 Å has the largest $u$, and it gets the least weight. By @eq:lsq-b-w and @eq:lsq-u-b,
$$ B = h/e = (4.1588 \pm 0.0429) \times 10^{-15}\ \mathrm{V\,s} , \qquad A = (-4.3234 \pm 0.0332)\ \mathrm{V} , $$
with $r(A, B) = -0.976$. The exact value since 2019 is $h/e = 4.135668 \times 10^{-15}$ V s.

*Check.* The difference is $0.0231 \times 10^{-15}$ V s, or 0.54 of $u(B)$. The residuals, in units of $u(P_\mathrm{s})$, are $+0.78$, $-0.73$, $-2.33$, $+1.33$, $+0.13$ and $-0.01$. Their weighted sum of squares is 8.35 for 4 degrees of freedom.

*Meaning.* The weighted slope lies 0.56 percent above the exact value and the unweighted one 0.86 percent, both within their uncertainties. The sum 8.35 is larger than the 4 that independent errors with the right $u$ would give on average. So the $u(P_\mathrm{s})$ may be too small. The Birge ratio of Chapter 8, 1.45, would raise $u(B)$ to $0.062 \times 10^{-15}$ V s, and Chapter 10 makes this test exact.
:::

The intercept and the slope are strongly correlated, $r = -0.976$, because the frequencies lie far from $\nu = 0$. The intercept is $-\phi_\mathrm{C}/e$, set by the work function of the copper collector, while that of the sodium drops out, as Volume Q1 shows.

## A check with certified answers

A program computes the fit, and a program can be wrong. How do you know that yours is right? NIST publishes data sets with certified results, computed in arithmetic with 500 digits [@nist-strd-norris]. The set Norris, from a calibration of ozone monitors, has 36 points with $x$ from 0.2 to 999.0. Its certified line has the intercept $-0.262323073774029$ and the slope $1.00211681802045$, with standard uncertainties $u = 0.232818234301152$ and $u = 0.000429796848199937$, and $s = 0.884796396144373$.

The fit of this chapter, with equal weights and @eq:lsq-s, gives $-0.26232307377404$ and $1.00211681802045$, with $u = 0.23281823430115$ and $u = 0.00042979684819994$, and $s = 0.88479639614438$. Every value agrees with the certified one to at least 13 significant digits (@fig:lsq-norris). A program that passes this check computes the formulas of @sec:lsq-parameter-uncertainty correctly. It says nothing about whether a line is the right model for your data. Nor does it say that equal weights suit Norris. Its residuals lie between $-0.66$ and $+0.56$ below $x = 20$, but between $-2.35$ and $+1.79$ above $x = 700$. That is the funnel of @sec:lsq-residuals, and weights that fall with $x$ would suit these data better. NIST certifies the fit with equal weights, so the comparison tests the arithmetic only.

::: figure fig:lsq-norris {fig=f2-09-norris width=1}
The NIST data set Norris. (a) The 36 points and the fitted line; on this scale every point lies on the line. (b) The residuals against $x$, between $-2.35$ and $+1.79$. Their spread grows with $x$, from about $\pm 0.6$ near $x = 0$ to about $\pm 2$ near $x = 1000$. (c) The five certified values are the intercept $A$, the slope $B$, their standard uncertainties $u(A)$ and $u(B)$, and $s$. For each, a bar shows the number of significant digits that the fit of this chapter reproduces, between 13.3 and 14.4. A line at 15 marks the digits that NIST prints.
:::

Norris is the easiest of the NIST sets, and even the uncentred formula @eq:lsq-ab gives its slope to 14 digits. The harder sets have large $x$ with a small spread. There the uncentred sums lose most of their digits, so use @eq:lsq-b-centred.

::: check chk:lsq-millikan
1. Why does $u(P_\mathrm{s})$ need the covariance of $A_1$ and $B_1$, and why is it so large here?
2. Which line of Millikan's gets the least weight, and why?
3. A program reproduces Norris to 14 digits. Does that show that a straight line suits your data?
:::
