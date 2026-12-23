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

## The maximum-likelihood exponent

::: exercise exr:pwl-mle-ten {level=1 kind=computation}
Ten made-up values are 1.2, 1.5, 1.1, 3.4, 1.8, 2.6, 1.05, 7.9, 1.3 and 2.2. (a) Take $x_\text{min} = 1$, and find $\hat{\alpha}$ and $u(\hat{\alpha})$ by @eq:pwl-mle. (b) Take $x_\text{min} = 1.5$ and use only the values of 1.5 or more. Find $\hat{\alpha}$ and $u(\hat{\alpha})$ again. (c) Do the two results agree? What do both lack, by the rule of @sec:pwl-likelihood?
:::

::: exercise exr:pwl-tail-moments {level=2 kind=derivation}
Use the density of @eq:pwl-tail. (a) Integrate it from $x$ to infinity, and show @eq:pwl-ccdf. (b) Show that the mean is $x_\text{min} (\alpha - 1)/(\alpha - 2)$ for $\alpha > 2$. (c) For $\alpha = 2.5$ and $x_\text{min} = 1$, find the mean and the median. Why is the median smaller?
:::

::: exercise exr:pwl-b-six {level=2 kind=data}
`usgs-comcat` has 697 earthquakes of magnitude 6.0 or more in the five years, with the mean magnitude 6.362. (a) Find $b$ and $u(b)$ by @eq:pwl-b-mle. (b) Compare the result with @ex:pwl-b-mle. (c) Find $b$ again with $M_\text{c} = 6.0$, as if the magnitudes were exact. How large is the error of this mistake?
:::

## Fractal dimension

::: exercise exr:pwl-ruler {level=1 kind=data}
The walks of @fig:pwl-coastline give $L = 5410$ km for $G = 10$ km and $L = 2564$ km for $G = 160$ km. (a) Find $D_\text{f}$ from these two walks. (b) Use @eq:pwl-richardson to predict $L$ for $G = 1$ km. (c) Why can `coastline-gb` not test this prediction? What does this say about the question "How long is the coast of Britain?"
:::

::: exercise exr:pwl-cantor {level=1 kind=computation}
Take a segment of length 1 and remove its middle third. Then remove the middle third of each of the two pieces, and go on (@fig:pwl-exr-cantor). (a) How many pieces, and of what length, are left after $k$ steps? (b) Find the fractal dimension of the set that remains. (c) What is the total length after $k$ steps, and as $k$ grows without limit?
:::

::: figure fig:pwl-exr-cantor {fig=f1-09-exr-cantor width=0.8}
The first four steps of the set of @exr:pwl-cantor.
:::

::: exercise exr:pwl-sierpinski {level=1 kind=computation}
Take a filled equilateral triangle. Join the midpoints of its sides, and remove the middle triangle. Do the same to each of the three triangles that remain, and go on (@fig:pwl-exr-sierpinski). (a) How many triangles, and of what side, are left after $k$ steps? (b) Find the fractal dimension. (c) What happens to the filled area as $k$ grows?
:::

::: figure fig:pwl-exr-sierpinski {fig=f1-09-exr-sierpinski width=1}
The first three steps of the triangle of @exr:pwl-sierpinski.
:::

::: exercise exr:pwl-boxes {level=1 kind=data}
@fig:pwl-exr-boxes covers one wavy line with two grids. (a) Count the shaded boxes in each grid. (b) Find the dimension from the two counts by @eq:pwl-box-count. (c) Is the result what you expect for this line? Why would a count with much larger boxes not work?
:::

::: figure fig:pwl-exr-boxes {fig=f1-09-exr-boxes width=0.8}
One smooth wavy line in a square, with the boxes that it touches in grids of 8 by 8 and 16 by 16, for @exr:pwl-boxes.
:::

## The crumpled paper balls

::: exercise exr:pwl-big-ball {level=2 kind=computation}
A ball from one sheet of A4 paper of 4.99 g has a diameter of 60 mm. Take $D_\text{f} = 2.5$. (a) Find the diameter of a ball from four sheets crumpled together. (b) Find the mean density of the ball of one sheet. Paper has a density of about $\qty{0.8}{g/cm^3}$. What fraction of the ball is paper? (c) By what factor does the mean density change from one sheet to four?
:::

::: exercise exr:pwl-outlier {level=2 kind=data}
@fig:pwl-exr-outlier shows the simulated readings of @sec:pwl-crumpled-lab with one ball read wrongly. (a) Which point is suspect, and what mistake could give it? (b) The fit with all 15 points gives $D_\text{f} = 2.50 \pm 0.15$. After that ball is measured again, the fit gives $2.43 \pm 0.09$. The simulation used 2.5. Which result should you report, and why? (c) The residual of the suspect point is $-0.10$, and the others lie within $\pm 0.05$. About how far off is that ball in millimetres?
:::

::: figure fig:pwl-exr-outlier {fig=f1-09-exr-outlier width=0.8}
The simulated readings of @sec:pwl-crumpled-lab, with one ball read wrongly, for @exr:pwl-outlier.
:::
