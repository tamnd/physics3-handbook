---
title: Summary
---

- A power law $y = C x^{\alpha}$ is a straight line of slope $\alpha$ on log-log axes. Two points far apart give the exponent, as the ratio of the changes in the logarithms, in any base. The Earth and Neptune give $1.496$ for the law of the periods, near 3/2. A power law has no size of its own: a factor $k$ in $x$ changes $y$ by $k^{\alpha}$ at every $x$. A straight line over one decade is weak evidence of a power law. A log-normal curve and a power law with a cut-off look straight over one decade and part over four. The local slope $\mathrm{d} \ln y / \mathrm{d} \ln x$ is constant only for a power law. Every law of nature holds over a range, and its exponent belongs to that range.
- A fit by least squares on log scales makes the sum of the squared residuals in $\log y$ as small as it can be. It gives the slope $b = S_{XY}/S_{XX}$, and the line passes through the means. The uncertainty of the slope is $u(b) = s/\sqrt{S_{XX}}$, so data with less scatter over more decades fix it better. Five mammals give the exponent $0.709 \pm 0.010$. The numbers are true under four conditions. All the scatter is in $y$, the points scatter independently, the scatter of $\log y$ has one size, and the law is straight over the range. A plot of the residuals tests the last two. The 95 % band of the line grows away from the mean of the data. For the five mammals it reaches a factor of 1.45 at the blue whale. It cannot test the law where there are no data.
- The magnitude $M$ of an earthquake is a logarithm: one unit means about 32 times the energy. The Gutenberg-Richter law says that the yearly number of earthquakes of magnitude $M$ or more is $\log_{10} N = a - b M$, with $b$ near 1. It holds above the magnitude where the catalogue is complete. It is a power law in the energy, with the exponent $-b/1.5$. Five years of ComCat, fitted from 5.5 to 7.5, give $b = 1.030 \pm 0.007$ and predict 1.2 earthquakes of magnitude 8 or more a year, against 0.8 observed. The points of a cumulative count share their data, so the uncertainty from least squares is too small. Single years give $b$ from 0.94 to 1.13. The return time $T = 1/N$ is a mean, about 4 weeks for magnitude 7 or more, and it does not predict the next earthquake.
- A list of sizes has a power-law tail when its density falls as $x^{-\alpha}$ above $x_\text{min}$. The fraction of values of $x$ or more then falls as $x^{-(\alpha - 1)}$. For $\alpha \leq 2$ the tail has no mean. Least squares on a histogram gives a biased exponent: 1.66 and 2.38 for a sample drawn with 2.5. The maximum likelihood gives $\hat{\alpha} = 1 + n/\sum \ln(x_i/x_\text{min})$ with $u = (\hat{\alpha} - 1)/\sqrt{n}$, and it needs about 50 values or more. For magnitudes it gives Aki's $b = \log_{10} e/(\bar{M} - M_\text{c})$, with $M_\text{c}$ at the lower edge of the lowest tenth. ComCat gives $b = 1.06 \pm 0.02$ from 5.5, and this uncertainty agrees with the spread of the years.
- The length of a coast walked with dividers of opening $G$ grows as $G^{1 - D_\text{f}}$ as $G$ gets smaller. The number of boxes of side $\varepsilon$ that a set touches grows as $\varepsilon^{-D_\text{f}}$. The fractal dimension $D_\text{f}$ of the coast of Great Britain is $1.27 \pm 0.01$ by the dividers and $1.25 \pm 0.03$ by boxes, from 10 to 160 km. The Koch curve has $\ln 4/\ln 3 = 1.26$ at every scale. The mass of crumpled paper balls grows as $d^{D_\text{f}}$, with $D_\text{f}$ between 2 and 3.
- The lab crumples three balls of each of five sizes, from 1/16 of a sheet to a whole sheet, and measures their diameters. Fit $\log_{10} d$ against $\log_{10} m$, because the scatter is in the diameter, and take $D_\text{f} = 1/s$ from the slope $s$. The simulated readings of the section give $D_\text{f} = 2.43 \pm 0.09$, within one uncertainty of the 2.5 they come from. Real balls can differ, because hands press small and large pieces in different ways, and a ball opens slowly after it is crumpled.
- The chapter corrects six common ideas. A straight line on log-log axes over one decade does not show a power law. Least squares on a histogram does not give the exponent of a tail, and more data make its uncertainty smaller but not its bias. A tail with an exponent of 2 or less has no mean, so it has no typical size. A fractal dimension need not be a whole number. The Gutenberg-Richter law gives the mean number of earthquakes in a year, not the time of the next one.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x, y$ | the two quantities of a power law | @sec:pwl-log-log |
| $C$ | the constant of a power law | @sec:pwl-log-log |
| $\alpha$ | the exponent of a power law | @sec:pwl-log-log |
| $k$ | a factor by which $x$ grows | @sec:pwl-log-log |
| $a$ | the size of an orbit, or the intercept of a fitted line | @sec:pwl-log-log |
| $T$ | the period of an orbit, or the return time of earthquakes | @sec:pwl-log-log |
| $\alpha_\text{loc}$ | the local slope of a curve on a log-log plot | @sec:pwl-log-log |
| $\lambda$ | the wavelength of a wave on water | @sec:pwl-log-log |
| $X, Y$ | the logarithms of $x$ and $y$ | @sec:pwl-least-squares |
| $n$ | the number of points of the data | @sec:pwl-least-squares |
| $b$ | the slope of a fitted line, or the $b$-value of earthquakes | @sec:pwl-least-squares |
| $S$ | the sum of the squares of the residuals | @sec:pwl-least-squares |
| $S_{XX}$ | the sum of the squares of $X - \bar X$ | @sec:pwl-least-squares |
| $S_{XY}$ | the sum of the products $(X - \bar X)(Y - \bar Y)$ | @sec:pwl-least-squares |
| $r_i$ | the residual of a point | @sec:pwl-least-squares |
| $s$ | the standard deviation of the residuals | @sec:pwl-least-squares |
| $u$ | the standard uncertainty of a fitted value | @sec:pwl-least-squares |
| $t$ | Student's factor for a band of 95 % | @sec:pwl-least-squares |
| $m$ | the mass of an animal | @sec:pwl-least-squares |
| $P$ | the power of an animal at rest | @sec:pwl-least-squares |
| $M$ | the magnitude of an earthquake | @sec:pwl-gutenberg-richter |
| $E$ | the energy of an earthquake | @sec:pwl-gutenberg-richter |
| $N$ | the yearly number of earthquakes of magnitude $M$ or more, or the count of boxes | @sec:pwl-gutenberg-richter |
| $p(x)$ | the density of a power-law tail | @sec:pwl-likelihood |
| $x_\text{min}$ | the lower limit of a power-law tail | @sec:pwl-likelihood |
| $\hat{\alpha}$ | the maximum-likelihood exponent | @sec:pwl-likelihood |
| $\mathcal{L}$ | the likelihood | @sec:pwl-likelihood |
| $M_\text{c}$ | the lowest magnitude of a fit | @sec:pwl-likelihood |
| $\bar{M}$ | the mean magnitude | @sec:pwl-likelihood |
| $G$ | the opening of the dividers | @sec:pwl-fractals |
| $L$ | the length of a walk along a curve | @sec:pwl-fractals |
| $D_\text{f}$ | the fractal dimension | @sec:pwl-fractals |
| $\varepsilon$ | the side of a box | @sec:pwl-fractals |
| $d$ | the diameter of a ball | @sec:pwl-fractals |
