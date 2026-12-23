---
title: Exercises
---

## The chi-square and its degrees of freedom

::: exercise exr:gof-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) A line fits ten points with the right $u$. What are the mean and the standard deviation of its $\chi^2$, and in what range does it fall in about 95 cases of 100? (b) A fit with ten points has a reduced chi-square of 0.2. Find the probability of a value that small or smaller, and name the most likely cause. (c) For the spring, the quadratic lowers $\chi^2$ by 0.24. Is that evidence for a curve?
:::

::: exercise exr:gof-expected-derive {level=2 kind=derivation}
Let $Z$ be a standard normal variable, with $\langle Z^2 \rangle = 1$ and $\langle Z^4 \rangle = 3$. (a) Show that $Z^2$ has the mean 1 and the variance 2. (b) For $\nu$ independent such variables, show that $\sum_i Z_i^2$ has the mean $\nu$ and the standard deviation $\sqrt{2\nu}$. (c) The $n$ residuals of a weighted line obey $\sum_i w_i d_i = 0$ and $\sum_i w_i x_i d_i = 0$ (Chapter 9). Explain why their $\chi^2$ behaves like a sum of $n - 2$ squares, not $n$.
:::

::: exercise exr:gof-dof {level=1 kind=computation}
Give the number of degrees of freedom $\nu$ in each case. (a) A line fitted to 12 points. (b) A line forced through the origin, fitted to the same 12 points. (c) The weighted mean of 5 results, as in Chapter 8. (d) A quadratic fitted to 7 points. (e) Two sets of 6 points fitted with two lines that share one slope but have their own intercepts.
:::

::: exercise exr:gof-chart {level=1 kind=computation}
Four fits report a reduced chi-square and $\nu$: (a) 2.0 with $\nu = 4$; (b) 1.5 with $\nu = 20$; (c) 0.3 with $\nu = 10$; (d) 3.0 with $\nu = 3$. From @fig:gof-exr-chart, read the probability of a larger value in each case. Which fits would you question, and why?
:::

::: figure fig:gof-exr-chart {fig=f2-10-exr-chart width=0.8}
The probability of a chi-square larger than the observed one, against the reduced chi-square from 0 to 4, as one curve for each of $\nu = 1$, 2, 3, 4, 5, 10, 20, 50 and 100. Horizontal dashed lines mark the probabilities 0.05 and 0.95. The curves for small $\nu$ fall slowly, and those for large $\nu$ drop steeply near a reduced chi-square of 1.
:::

## Reading the chi-square

::: exercise exr:gof-ohm {level=1 kind=computation}
Return to the resistor of @exr:lsq-ohm (@fig:gof-exr-ohm). Its five simulated voltages, each with $u = \qty{0.010}{V}$, gave the line $V = A + RI$ with $\chi^2 = 6.53$. (a) Find $\nu$ and the probability of a larger $\chi^2$. Is the fit acceptable? (b) The normalized residuals are $-1.32$, $+1.88$, $-0.52$, $+0.68$ and $-0.72$. Count the runs, and compare with @eq:gof-runs. (c) The currents have $u = \qty{0.05}{mA}$. Use the effective variance of Chapter 9 and find the new $\chi^2$ and its probability.
:::

::: figure fig:gof-exr-ohm {fig=f2-10-exr-ohm width=0.8}
The resistor of @exr:gof-ohm. (a) The five simulated voltages against the current from 10 mA to 50 mA, with the fitted line. (b) Their normalized residuals against the current, at $-1.32$, $+1.88$, $-0.52$, $+0.68$ and $-0.72$, with a grey band from $-1$ to $+1$.
:::

::: exercise exr:gof-small-chi {level=2 kind=context}
A lab group fits a line to 14 readings of a digital scale and gets $\chi^2 = 3.1$. They took $u$ of each reading as half the last digit, the half-width of the rectangle of Chapter 2. (a) Find $\nu$ and the probability of a chi-square of 3.1 or less. (b) What should $u$ have been, and what does $\chi^2$ become with it? (c) Name two other causes of a chi-square this small.
:::

## Patterns and models

::: exercise exr:gof-patterns {level=1 kind=context}
@fig:gof-exr-patterns shows the normalized residuals of four simulated line fits, each with 20 points. For each, name the pattern, say what it suggests about the model or the uncertainties, and say what you would do next. Panel (d) is plotted against the order in which the readings were taken.
:::

::: figure fig:gof-exr-patterns {fig=f2-10-exr-patterns width=1}
Four residual plots of simulated line fits with twenty points and the stated $u = 1$, each with a grey band from $-1$ to $+1$. (a) Against $x$ from 0.5 to 10: the residuals are high at both ends, up to $+4.3$, and low in the middle, down to $-2.8$; $\chi^2 = 77.1$. (b) Against $x$: the residuals rise and fall three times over the range, between $-3.4$ and $+3.6$; $\chi^2 = 77.7$. (c) Against $x$: every residual lies between $-0.64$ and $+0.37$; $\chi^2 = 1.26$. (d) The same residuals as a set with $\chi^2 = 23.1$, plotted against the order of reading from 1 to 20: the first ten lie between $-1.7$ and 0, and the last ten between 0.1 and $+2.0$.
:::

::: exercise exr:gof-runs {level=1 kind=computation}
The 16 residuals of a fit, in order of $x$, have the signs $+ + + - - + + + + - - - - + + +$. (a) Count $n_+$, $n_-$ and the runs. (b) Find the expected number of runs. (c) The probability of 5 runs or fewer, for these numbers of signs in random order, is 0.047. What do you conclude, and what more would you look at?
:::

::: exercise exr:gof-model {level=2 kind=data}
Eight simulated points (@fig:gof-exr-model), each with $u = 0.30$:

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 2.92 | 4.88 | 6.57 | 7.53 | 9.36 | 11.00 | 12.19 | 12.91 |

(a) Fit a line. Find $\chi^2$, $\nu$ and the probability of a larger value. (b) Fit $y = A + B(x - 4.5) + C(x - 4.5)^2$. Find $\chi^2$ and $C$ with $u(C)$. (c) Find $\Delta\chi^2$ and its probability. Which model do you keep, and what would settle the question?
:::

::: figure fig:gof-exr-model {fig=f2-10-exr-model width=0.8}
The eight simulated points of @exr:gof-model, $y$ against $x$ from 1 to 8, with bars of $\pm 0.30$. (a) The points with a fitted line and a fitted parabola, which differ by less than 0.4 over the range. (b) The normalized residuals of the line, from $-1.92$ to $+1.36$, lowest at both ends.
:::

::: exercise exr:gof-many-params {level=2 kind=derivation}
(a) Show that adding a parameter to a model can never raise the smallest $\chi^2$, if the old model is the new one with that parameter set to zero. (b) Show that a polynomial of degree $n - 1$ passes through any $n$ points with different $x$, so that $\chi^2 = 0$ and $\nu = 0$. (c) A term whose true value is zero lowers $\chi^2$ by a $\Delta\chi^2$ that follows the chi-square distribution with one degree of freedom. What is its mean, and how often does it exceed 3.84?
:::

## The load cell and the glass

::: exercise exr:gof-pontius-pure {level=2 kind=data}
Take the Pontius data set, the file `data/F2/nist-strd-pontius/` of this book [@nist-strd-pontius]. (a) Pair the two readings at each load, and find $s_\mathrm{pe}$ by @eq:gof-pure-error. (b) Fit the line and the quadratic with equal weights. Find $\chi^2$ of each with $u = s_\mathrm{pe}$. (c) Compare $s$ of the quadratic with $s_\mathrm{pe}$. How far apart may they be, with 37 and 20 degrees of freedom?
:::

::: exercise exr:gof-pontius-cubic {level=2 kind=data}
Add the term $Dx^3$ to the quadratic of @ex:gof-pontius, with the same data and $u = s_\mathrm{pe}$. (a) Find $\chi^2$ and $\Delta\chi^2$ from the quadratic. (b) Find the ratio $D/u(D)$. (c) Do you keep the cubic? Scale $x$ by $10^{-6}$ first, or your program may lose digits.
:::

::: exercise exr:gof-glass-tau {level=2 kind=computation}
Use the simulated readings of the ringing glass in @sec:gof-sound-decay-lab, with $u = 0.40\ \mathrm{dB}$. (a) From $B = -10.320\ \mathrm{dB/s}$ and $u(B) = 0.080\ \mathrm{dB/s}$, find $\tau$ and $u(\tau)$ by @eq:gof-tau. (b) Fit only the 25 readings from 0 to 2.4 s, three periods of the beat. Find $B$, $\chi^2$, the Birge ratio, and $\tau$ with its scaled $u$. (c) Compare both results with the value 0.850 s used in the simulation. Why does the shorter fit do better, although it uses fewer readings?
:::

::: exercise exr:gof-knee {level=2 kind=context}
A second simulated glass has two modes that decay at different rates. @fig:gof-exr-knee shows its level against time and the residuals of a line fitted from 0 to 3.0 s: $B = -12.03\ \mathrm{dB/s}$, $\chi^2 = 1469$ for $\nu = 29$. (a) Describe the pattern of the residuals. What does it say about the model? (b) The modes start with amplitudes in the ratio 10 to 1 and have the decay times 0.40 s and 1.50 s. Find the time at which they are equally loud. (c) A line fitted from 0 to 0.8 s gives $B = -21.43\ \mathrm{dB/s}$, and one fitted from 2.0 to 3.0 s gives $B = -7.01\ \mathrm{dB/s}$. Find $\tau$ from each, and compare with the two decay times. Why is the second farther off?
:::

::: figure fig:gof-exr-knee {fig=f2-10-exr-knee width=1}
The simulated glass with two modes of @exr:gof-knee. (a) The 31 sound levels in decibels against time from 0 to 3.0 s, with the fitted line. The points fall steeply until about 1 s and then more slowly, so they bend away from the line. (b) The normalized residuals of the line against time: $+14$ at 0 s, falling to about $-9$ near 1.2 s and rising to $+10$ at 3.0 s.
:::

::: exercise exr:gof-lab-own {level=3 kind=data}
Do the lab of @sec:gof-sound-decay-lab with a glass of your own. (a) Give $u$ from the steady tone, the floor, the readings kept and the fit, with $\chi^2$, $\nu$, the probability of a larger $\chi^2$ and the runs. (b) If the residuals show a wave, find its period and the beat frequency. Fit over a whole number of beat periods. (c) Tap three times. Is the spread of your three values of $\tau$ compatible with the $u(\tau)$ of each fit?
:::
