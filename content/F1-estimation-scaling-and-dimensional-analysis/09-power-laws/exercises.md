---
title: Exercises
---

## Reading a log-log plot

::: exercise exr:pwl-exponents {level=1 kind=computation}
(a) $y$ grows by the factor 8 each time $x$ doubles. Find the exponent of the power law. (b) $y$ falls by the factor 100 when $x$ grows by the factor 1000. Find the exponent. (c) A power law has the exponent $-1/2$. By what factor does $y$ change when $x$ goes from 4 to 400? (d) Find the exponent of the line through $(2, 50)$ and $(200, 5)$ with natural logarithms, and compare it with the result in $\log_{10}$.
:::

::: exercise exr:pwl-close-planets {level=2 kind=data}
Venus goes round the Sun at $\qty{1.082e8}{km}$ in 224.7 days, and the Earth at $\qty{1.496e8}{km}$ in 365.2 days [@williams2026]. (a) Find the exponent of $T \propto a^{\alpha}$ from these two planets. (b) Suppose that the period of Venus were wrong by 1 %. By how much would the exponent change? (c) Find the change for the same error in the pair Earth and Neptune of @ex:pwl-two-points. (d) What does this say about the choice of two points?
:::

::: exercise exr:pwl-local-slopes {level=2 kind=derivation}
The three laws of @fig:pwl-three-laws are $y = x^{-1.1}$, $y = e^{-(\ln x)^{2}/18}/x$ and $y = e^{-(x-1)/50}/x$. (a) Show that the local slope of the log-normal curve is $-1 - (\ln x)/9$. (b) Show that the local slope of the curve with the cut-off is $-1 - x/50$. Use $\mathrm{d}/\mathrm{d}\ln x = x \, \mathrm{d}/\mathrm{d}x$. (c) Find the change of each local slope from $x = 1$ to $x = 10$. (d) At which $x$ is each local slope $-2$?
:::

## Fitting a line on log scales

::: exercise exr:pwl-fit-by-hand {level=2 kind=data}
The yearly numbers of earthquakes of magnitude $M$ or more of `usgs-comcat` are 475.4, 139.4, 40.4 and 13.6 at $M = 5.5$, 6.0, 6.5 and 7.0. (a) Fit @eq:pwl-gr to these four points by @eq:pwl-lsq, and find $b$ and $a$. (b) Find $s$ and $u(b)$. (c) Compare your result with @ex:pwl-b-value. Why is $u(b)$ larger here?
:::

::: exercise exr:pwl-residual-patterns {level=1 kind=data}
@fig:pwl-exr-residuals shows the residuals of three fits of a line on log scales, each against $X = \log_{10} x$. For each plot, say which condition of @sec:pwl-least-squares fails, or what else is wrong, and what it does to the fitted line.
:::

::: figure fig:pwl-exr-residuals {fig=f1-09-exr-residuals width=1}
The residuals of three fits to made-up data, for @exr:pwl-residual-patterns.
:::

::: exercise exr:pwl-band-width {level=2 kind=computation}
Use the five mammals of @ex:pwl-five-points, with $t = 3.18$, $s = 0.0360$, $\bar X = 0.4585$ and $S_{XX} = 12.432$. (a) Find the half-width of the 95 % band of @eq:pwl-band at the mouse, $X = -1.7447$, and give it as a factor in $P$. (b) At which two masses is the half-width twice its value at $\bar X$?
:::

## The Gutenberg-Richter law

::: exercise exr:pwl-year-b {level=2 kind=data}
Fits of @eq:pwl-gr to each year of `usgs-comcat` by itself, from magnitude 5.5 to 7.0, give these $b$-values with the uncertainties of least squares.

| Year | 2019 | 2020 | 2021 | 2022 | 2023 |
| --- | --- | --- | --- | --- | --- |
| $b$ | $1.128 \pm 0.019$ | $1.113 \pm 0.011$ | $0.987 \pm 0.033$ | $1.008 \pm 0.017$ | $0.942 \pm 0.016$ |

(a) Find the mean and the standard deviation of the five $b$-values. (b) How many combined standard uncertainties apart are the values of 2019 and 2023? (c) Can the uncertainties of the table be right? Give the reason from @sec:pwl-gutenberg-richter.
:::

::: exercise exr:pwl-energy-share {level=2 kind=derivation}
Take $b = 1$ and @eq:pwl-energy. (a) Show that the earthquakes of each unit of magnitude, all together, release $10^{1/2}$ times the energy of the earthquakes of the unit below. (b) Of the energy of all earthquakes from magnitude 5 to 8, what share comes from those from 7 to 8? (c) For which $b$ would each unit of magnitude release the same energy?
:::

::: exercise exr:pwl-return-times {level=1 kind=computation}
Use the fit of @ex:pwl-b-value, $a = 8.324$ and $b = 1.030$. (a) Find the return time of the earthquakes of magnitude 6 or more, of 7.5 or more and of 9 or more. (b) How many earthquakes of magnitude 9 or more does the law predict in 120 years? (c) Gutenberg and Richter found that the counts above magnitude 8.5 fall faster than the law. Is your answer to (b) too large or too small?
:::
