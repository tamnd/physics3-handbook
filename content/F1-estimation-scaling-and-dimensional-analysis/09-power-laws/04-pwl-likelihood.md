---
title: The maximum-likelihood exponent
---

Many data sets are not a law $y(x)$ but a list of sizes. Examples are the energies of earthquakes, the sizes of cities and the areas of forest fires. Often the large values of such a list follow a power law. This section finds the exponent of such a list, and it shows why the usual plot gives a wrong exponent.

## A power-law tail

Take values $x$ of $x_\text{min}$ or more. Suppose that the fraction of them in a small interval $\mathrm{d}x$ near $x$ is $p(x) \, \mathrm{d}x$, with the density
$$ p(x) = \frac{\alpha - 1}{x_\text{min}} \left( \frac{x}{x_\text{min}} \right)^{-\alpha} , \qquad x \geq x_\text{min} , \quad \alpha > 1 . $$ {#eq:pwl-tail}
The factor $(\alpha - 1)/x_\text{min}$ makes the fractions add up to 1. A list of values whose density falls as $x^{-\alpha}$ above some $x_\text{min}$ has a **power-law tail**. The fraction of the values that are $x$ or more is the integral of @eq:pwl-tail from $x$ up:
$$ P(X \geq x) = \left( \frac{x}{x_\text{min}} \right)^{-(\alpha - 1)} . $$ {#eq:pwl-ccdf}
So on log-log axes the density falls with the slope $-\alpha$, and the fraction of values of $x$ or more falls with the slope $-(\alpha - 1)$.

The Gutenberg-Richter law is a power-law tail. @sec:pwl-gutenberg-richter found that the number of earthquakes with an energy of $E$ or more falls as $E^{-b/1.5}$. With @eq:pwl-ccdf, $\alpha - 1 = b/1.5$, so $\alpha = 5/3$ for $b = 1$.

A tail has no typical size. Its mean is $x_\text{min} (\alpha - 1)/(\alpha - 2)$ for $\alpha > 2$. For $\alpha \leq 2$ the integral of the mean does not converge, and the mean of a sample grows without limit as the sample grows. The earthquakes have $\alpha = 5/3$, so the mean energy of a list of earthquakes depends mostly on its largest one.

## The trap of the histogram

How would you find $\alpha$ from a list? The usual method is a histogram. Count the values in bins, and divide each count by the size of the sample and by the width of its bin. Then fit a line to the logarithms by least squares, as in @sec:pwl-least-squares.

@fig:pwl-hist-bins tries this on a simulated sample of 1000 values. A computer drew them from @eq:pwl-tail with $\alpha = 2.5$ and $x_\text{min} = 1$, so the answer is known.

::: figure fig:pwl-hist-bins {fig=f1-09-hist-bins width=1 interactive=pwl-fit-traps}
The histogram of one simulated sample of 1000 values from a tail with the exponent 2.5, on log axes. Left: bins of width 1. Right: bins that grow by the factor $\sqrt{2}$. The dashed line is the density of the samples, and the line in the accent is the fit by least squares to the dots.
:::

With bins of width 1 the fit gives $\alpha = 1.66$, far from 2.5. The cause is at the right of the graph. There most bins hold no value or one value. The empty bins have no logarithm, so they are left out. A bin with one value gives the density $1/1000$, far above the true density there. So the right end of the line is lifted, and its slope is too flat.

Bins that grow with $x$ hold more values in the tail, and the fit gives 2.38. That is closer, but still too low, and the result changes with the choice of the bins. Clauset, Shalizi and Newman tested such fits on 10 000 simulated values with $\alpha = 2.5$. Least squares on two kinds of histogram gave 1.39 and 1.19 [@clauset2009]. In each case the uncertainty that the fit gave was small, and so it gave no warning of the error [@clauset2009].

## The method of maximum likelihood

A better question is this: for which $\alpha$ is the sample that you have the most probable? For independent values the probability of the sample is the product of the densities $p(x_i)$. This product is the *likelihood* $\mathcal{L}$. Its logarithm is
$$ \ln \mathcal{L} = n \ln(\alpha - 1) - n \ln x_\text{min} - \alpha \sum_{i=1}^{n} \ln \frac{x_i}{x_\text{min}} . $$
Set the derivative with respect to $\alpha$ to zero: $n/(\alpha - 1) - \sum \ln(x_i/x_\text{min}) = 0$. This gives the maximum-likelihood exponent
$$ \hat{\alpha} = 1 + n \left[ \sum_{i=1}^{n} \ln \frac{x_i}{x_\text{min}} \right]^{-1} , \qquad u(\hat{\alpha}) = \frac{\hat{\alpha} - 1}{\sqrt{n}} , $$ {#eq:pwl-mle}
where $u(\hat{\alpha})$ is its standard uncertainty for large $n$ [@clauset2009]. No bins and no plot are needed, only the sum of the logarithms.

The method has its own conditions. The values must be independent, and $x_\text{min}$ must be known. The law must hold for all values above $x_\text{min}$. Clauset and his colleagues found that about 50 values or more give a reliable exponent [@clauset2009].

::: example ex:pwl-mle-fifty (The exponent of 50 values)
A simulated sample of 50 values from a tail with $x_\text{min} = 1$ has $\sum \ln x_i = 40.46$. Find $\hat{\alpha}$ and its uncertainty.

*The exponent.* $\hat{\alpha} = 1 + 50/40.46 = 2.24$.

*The uncertainty.* $u(\hat{\alpha}) = (2.24 - 1)/\sqrt{50} = 0.17$.

*Meaning.* The sample was drawn with $\alpha = 2.5$, which is 1.5 uncertainties from the result. Such a distance is not rare for one sample. Fifty values fix the exponent to about $\pm 0.2$.
:::

For the sample of @fig:pwl-hist-bins, @eq:pwl-mle gives $\hat{\alpha} = 2.47 \pm 0.05$. @fig:pwl-mle-ccdf compares this result with the data. It plots the fraction of the values that are $x$ or more, which needs no bins, and the law of @eq:pwl-ccdf with $\hat{\alpha}$. The line was not fitted to the dots, but it follows them.

::: figure fig:pwl-mle-ccdf {fig=f1-09-mle-ccdf width=0.8}
The fraction of the values of the sample of @fig:pwl-hist-bins that are $x$ or more, on log axes. The line in the accent is @eq:pwl-ccdf with the maximum-likelihood exponent.
:::

One sample can be lucky. @fig:pwl-hundred repeats the test on 100 simulated samples of 1000 values each. Linear bins give $1.51 \pm 0.27$ on average, with the standard deviation of the 100 results. Log bins give $2.34 \pm 0.16$. The maximum likelihood gives $2.51 \pm 0.05$, and the spread of 0.05 agrees with $u(\hat{\alpha}) = 1.5/\sqrt{1000} = 0.047$. Only this method finds the exponent of the samples, and only its uncertainty is right.

::: figure fig:pwl-hundred {fig=f1-09-hundred width=0.8}
The exponents of 100 simulated samples of 1000 values with the exponent 2.5. They come from least squares on histograms with linear and with log bins, and from the maximum likelihood. One dot for each sample.
:::

## The b-value by maximum likelihood

The magnitudes of the earthquakes form a tail too. With $x = 10^{M}$ in @eq:pwl-ccdf, the Gutenberg-Richter law is a power-law tail in $x$ with $\alpha - 1 = b$. Put this into @eq:pwl-mle, with $\ln(x_i/x_\text{min}) = (M_i - M_\text{c}) \ln 10$, where $M_\text{c}$ is the lowest magnitude of the fit. The result is Aki's estimate of the $b$-value [@weichert1980]:
$$ b = \frac{\log_{10} e}{\bar{M} - M_\text{c}} , \qquad u(b) = \frac{b}{\sqrt{n}} , $$ {#eq:pwl-b-mle}
where $\bar{M}$ is the mean magnitude of the $n$ earthquakes of magnitude $M_\text{c}$ or more and $\log_{10} e = 0.4343$. The catalogue gives magnitudes in tenths, so a magnitude of 5.5 stands for the interval from 5.45 to 5.55. For such data $M_\text{c}$ in @eq:pwl-b-mle is the lower edge of the lowest tenth. Weichert gives the form of the maximum likelihood for magnitudes in classes [@weichert1980]. For the data below it gives a $b$-value larger by 0.5 %.

::: example ex:pwl-b-mle (The b-value of the world by maximum likelihood)
`usgs-comcat` has $n = 2377$ earthquakes of magnitude 5.5 or more in the five years, with the mean magnitude $\bar{M} = 5.859$. Find $b$ and its uncertainty.

*The lower edge.* The lowest tenth is 5.5, so $M_\text{c} = 5.45$.

*The b-value.* $b = 0.4343/(5.859 - 5.45) = 0.4343/0.409 = 1.06$.

*The uncertainty.* $u(b) = 1.06/\sqrt{2377} = 0.02$.

*Meaning.* The least-squares fit of @ex:pwl-b-value gave $1.030 \pm 0.007$. The two results differ by 0.03. That is more than four times the uncertainty of least squares, but only about 1.5 times the uncertainty of @eq:pwl-b-mle.
:::

Is the new uncertainty right? Fit each year by itself again. The five years give $b$ from 1.03 to 1.09 by @eq:pwl-b-mle, each with an uncertainty near 0.05. Their standard deviation is 0.03. The spread of the years is no larger than the uncertainty of one year, so the uncertainty of @eq:pwl-b-mle can be trusted. For least squares the spread was five times the uncertainty.

The same method also shows where the fit should start. @fig:pwl-b-cutoff gives $b$ from @eq:pwl-b-mle for each lowest magnitude from 4.0 to 7.0.

::: figure fig:pwl-b-cutoff {fig=f1-09-b-cutoff width=0.8 interactive=pwl-gr-cutoff}
The $b$-value by the maximum likelihood from the earthquakes of magnitude $M_\text{c}$ or more of `usgs-comcat`, against $M_\text{c}$. The bars show the standard uncertainty. The dot in the accent is the start of the fit of @sec:pwl-gutenberg-richter.
:::

Below 4.5 the $b$-value falls fast. There the catalogue misses many small earthquakes, so the mean magnitude is too high and $b$ too low. From 4.5 to 5.0 the $b$-value is near 1.2, and it changes by more than its uncertainty from one tenth to the next. These are the magnitudes where the counts lie above the law in @fig:pwl-opening. From about 5.2 up, the values agree with each other within their uncertainties. The fit should start where $b$ stops changing, and 5.5 is safely inside that range. Above 6.7 the bars are long, because few earthquakes remain.

::: check chk:pwl-likelihood
1. Five values above $x_\text{min} = 1$ have $\sum \ln x_i = 3.0$. Find $\hat{\alpha}$ and $u(\hat{\alpha})$. Why should you not trust this result much?
2. Why does least squares on a histogram with bins of one width give an exponent that is too small?
3. The mean magnitude of 400 earthquakes of magnitude 4.0 or more, given in tenths, is 4.40. Find $b$ and $u(b)$.
:::
