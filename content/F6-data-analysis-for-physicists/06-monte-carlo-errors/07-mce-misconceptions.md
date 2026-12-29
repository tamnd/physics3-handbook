---
title: Misconceptions
---

Three wrong ideas about the errors of Monte Carlo results, each with the evidence of this chapter against it.

::: misconception mis:mce-million (A million samples give an error of one part in a thousand)
The rule $\sigma/\sqrt{N}$ holds for independent draws. The points of a chain are not independent, and the error of their mean is $\sigma\sqrt{2\tau_\mathrm{int}/N}$. The timid chain of the opening has a million points and the standard deviation 3.6, so the rule promises 0.0036. Its integrated time is 241, and its error is 0.079, 22 times larger (@sec:mce-autocorrelation). The million points count as 2075 independent draws. Before you quote an error from $N$, measure $\tau_\mathrm{int}$, or the plateau of the error from blocks (@sec:mce-binning).
:::

::: misconception mis:mce-new-data (The bootstrap makes new data)
A bootstrap sample holds only the readings, about 64 percent of them, some repeated (@sec:mce-bootstrap). It shows how a statistic would scatter if the density were the sample itself. It adds no information. The error of the mean of 15 periods is itself uncertain by 19 percent, and 10 000 samples leave that unchanged. Where the sample is a poor picture of the density, the bootstrap inherits the fault. For three normal readings its 95 percent interval holds the true mean 74 times in 100. Its maxima never lie above the largest reading, wherever the true end lies (@sec:mce-failures).
:::

::: misconception mis:mce-thinning (Keeping every tenth point of a chain makes the mean more accurate)
Thinning a chain makes its points less correlated, but it throws away points. For the AR(1) chain of $2^{20}$ steps with $\phi = 0.9$, every tenth point has the correlation $0.9^{10} = 0.35$ with the next. Among these points $\tau_\mathrm{int}$ is 1.02 instead of 9.3. But only 104 858 points remain, and the error of the mean grows from 0.00420 to 0.00440. Every hundredth point is nearly independent of the next, with $\tau_\mathrm{int} = 0.51$, and the error grows to 0.0099. The exact errors are 0.00426, 0.00444 and 0.00977 (@sec:mce-autocorrelation and @exr:mce-thin). Thinning never lowers the error of a mean. It saves memory and disk, which can matter for a chain of many parameters.
:::
