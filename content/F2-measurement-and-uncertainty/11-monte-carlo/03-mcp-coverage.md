---
title: Coverage intervals
---

A standard uncertainty is one number, but a reader often wants a range: between which values does the measurand lie, with a stated probability? For a normal output the answer is $\tilde{y} \pm 1.96\,u$ at 95 percent. For any other shape it must come from the distribution, and the sorted outputs of the simulation give it.

## Two intervals from the sorted outputs

A **coverage interval** is an interval that contains the value of the measurand with a stated probability, given the information used. That probability is the **coverage probability** $p$, often 0.95 [@jcgm2012vim]. Sort the $M$ outputs from smallest to largest, $y_{(1)} \le y_{(2)} \le \dots \le y_{(M)}$. An interval from $y_{(r)}$ to $y_{(r+q)}$ holds the fraction $q/M$ of them. It is a 95 percent interval when $q = pM$, rounded to a whole number. Any starting place $r$ will do, and two choices are usual [@jcgm2008mc].

- *The probabilistically symmetric interval* leaves the same fraction, $(1-p)/2$, of the outputs on each side:
$$ y_\mathrm{low} = y_{(r)} , \qquad y_\mathrm{high} = y_{(r+q)} , \qquad q = pM , \qquad r = \tfrac{1}{2}(M - q) . $$ {#eq:mcp-symmetric}
For $M = 10^6$ and $p = 0.95$, $q = 950\,000$ and $r = 25\,000$, so the ends are $y_{(25\,000)}$ and $y_{(975\,000)}$.
- *The shortest interval* takes the $r$ that makes $y_{(r+q)} - y_{(r)}$ smallest. It lies where the outputs are densest.

For a symmetric output with one peak, the two intervals coincide. For a skewed output, the shortest interval moves towards the peak, and the two differ.

::: example ex:mcp-intensity (The intensity from a level)
A phone compares the level of a sound with a reference and gives the difference $\Delta L = 0.0$ dB, with $u(\Delta L) = 3.0$ dB, normal. The ratio of the intensities is $Y = I/I_\mathrm{ref} = 10^{\Delta L/10}$. Find its 95 percent intervals by the law of propagation and by $10^5$ simulated trials.

*Estimate.* 3 dB is a factor of 2 in intensity, so the ratio spreads from about 1/4 to about 4 at 95 percent. That range is skewed: the ratio cannot fall below zero, but it can rise far above 1.

*The law.* $Y = 1$, with the sensitivity coefficient $c = \ln 10/10 = 0.2303$ per decibel at $\Delta L = 0$. So $u(Y) = 0.2303 \times 3.0 = 0.691$, and $Y \pm 1.96\,u$ runs from $-0.354$ to 2.354. The lower end is a negative intensity, which cannot exist.

*Simulate.* The simulated ratios have the mean 1.263, the median 0.997 and the standard deviation 0.995. The symmetric interval runs from 0.256 to 3.847, and the shortest from 0.116 to 3.113 (@fig:mcp-intervals). The shortest is 2.997 long and the symmetric 3.591.

*Check.* $\ln Y = (\ln 10/10)\,\Delta L$ is normal with $\sigma = 0.691$. So the symmetric interval of $Y$ has the ends $e^{\pm 1.96 \times 0.691} = 0.258$ and 3.87. The simulation agrees within its numerical scatter of about 0.02 at the upper end.

*Meaning.* The law fails here although the model is smooth, because $u(\Delta L)$ spans a factor of 2 in $Y$. Report the median 1.00 or the mean 1.26, with either interval and its name.
:::

::: figure fig:mcp-intervals {fig=f2-11-intervals width=1 interactive=mcp-two-intervals}
The intensity ratio $Y = 10^{\Delta L/10}$ of @ex:mcp-intensity from $10^5$ simulated levels, normal about 0 dB with $u = 3.0$ dB. The histogram, drawn as a density from 0 to 6, peaks near 0.6 and has a long tail to the right. Three bars under it mark 95 percent intervals. The law's runs from $-0.354$ to 2.354, the probabilistically symmetric from 0.256 to 3.847, and the shortest from 0.116 to 3.113. In the moving version, a slider sets $u(\Delta L)$ from 0.5 dB to 5.0 dB.
:::

@fig:mcp-sorted shows where the two intervals come from. The sorted outputs, plotted against their place $r/M$, form the distribution function of $Y$ turned on its side. The symmetric interval cuts it at 0.025 and 0.975. The shortest interval slides a window of width 0.95 along the axis of $r/M$ until the rise of the curve across it is least. That happens where the curve is flattest, at small $Y$, where the outputs are densest.

::: figure fig:mcp-sorted {fig=f2-11-sorted width=1}
The $10^5$ sorted outputs $y_{(r)}$ of @ex:mcp-intensity against their place $r/M$, as a rising curve, near both ends of the list. (a) $r/M$ from 0 to 0.04, where the curve starts at 0.039. (b) $r/M$ from 0.94 to 1, where it turns up steeply and leaves the plot above 8. Dashed lines at $r/M = 0.025$ and 0.975 meet the curve at 0.256 and 3.847, the ends of the symmetric interval. Solid lines at $r/M = 0.00099$ and 0.95099 meet it at 0.116 and 3.113, the ends of the shortest interval.
:::

## Which interval to report

Both are 95 percent intervals for the same output. The shortest one is the smallest range that holds 95 percent of the outputs. It suits a skewed output, and the density is the same at its two ends. The symmetric one is easier to compute and to compare with the law of propagation, whose interval is symmetric too. When the two differ, say which one you give. When the output is symmetric, they agree within the numerical tolerance, and the choice does not matter.

::: check chk:mcp-coverage
1. A run of $M = 2 \times 10^5$ trials is sorted. Which places $r$ and $r + q$ give the symmetric 95 percent interval?
2. Why can the shortest interval of a skewed output not be found from $\tilde{y}$ and $u(\tilde{y})$ only?
3. In @ex:mcp-intensity, what fraction of the simulated ratios lies below the lower end of the shortest interval?
:::
