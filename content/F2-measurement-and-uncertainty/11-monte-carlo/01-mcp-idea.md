---
title: Propagating distributions
---

The law of propagation passes on two numbers for each input, an estimate and a standard uncertainty. A distribution says more, since it gives the probability of every value an input can take. Monte Carlo propagation passes on the whole distribution, and it needs no derivative to do it.

## Draw, compute, repeat

Take a measurement model $Y = f(X_1, \dots, X_N)$, as in Chapter 5. Each input has a probability distribution, assigned from what is known about it. A resolution or a tolerance gets a rectangle (@sec:ins-rectangular), and a mean of readings a Gaussian (@sec:dis-gaussian). The method has three steps.

1. Draw one value $x_i$ from the distribution of each input $X_i$.
2. Compute the output $y = f(x_1, \dots, x_N)$ from these values.
3. Repeat steps 1 and 2 for $M$ trials, and keep the $M$ outputs $y_1, \dots, y_M$.

The $M$ outputs form a sample from the distribution of $Y$ that the input distributions imply. Their histogram shows its shape, and two numbers summarize it. The estimate of $Y$ is their mean $\tilde{y}$, and its standard uncertainty is their standard deviation:
$$ \tilde{y} = \frac{1}{M} \sum_{r=1}^{M} y_r , \qquad u^2(\tilde{y}) = \frac{1}{M - 1} \sum_{r=1}^{M} (y_r - \tilde{y})^2 . $$ {#eq:mcp-estimate}
This is **Monte Carlo propagation**, which JCGM 101 calls the propagation of distributions [@jcgm2008mc]. The tilde marks a value found by simulation. A computer does the work, but nothing in the steps needs one: dice and a pencil would do it, only slowly.

The method asks for a model and a distribution for each input, nothing more. It needs no derivatives, it keeps every term of the model, and it gives the shape of the output as well as its spread. Its price is the number of trials, which @sec:mcp-method chooses. Its results are simulated, and they carry the random scatter of any finite sample.

::: example ex:mcp-resistors (Two resistors in series)
Two resistors of 100 Ω are joined in series. Each has a tolerance of 1 percent, so each lies anywhere between 99 Ω and 101 Ω, with a rectangular distribution. Find the estimate, the standard uncertainty and the 95 percent interval of $R = R_1 + R_2$, by the law of propagation and by $10^6$ simulated pairs.

*Estimate.* Each rectangle of half-width 1 Ω has $u = 1/\sqrt{3}\ \Omega = \qty{0.577}{\ohm}$. Two independent inputs add in quadrature, so $u(R)$ should be near 0.8 Ω.

*The law.* $R = \qty{200}{\ohm}$, and $u(R) = \sqrt{2} \times \qty{0.57735}{\ohm} = \qty{0.8165}{\ohm}$. For a normal output, the 95 percent interval is $\pm 1.96\,u = \pm \qty{1.600}{\ohm}$.

*Simulate.* The $10^6$ simulated sums have the mean $\tilde{y} = \qty{200.0000}{\ohm}$ and the standard deviation $u(\tilde{y}) = \qty{0.8162}{\ohm}$. Of the sums, 95 percent lie between 198.448 Ω and 201.552 Ω, which is $\pm \qty{1.552}{\ohm}$ (@fig:mcp-sum).

*Check.* The sum of two equal rectangles has the triangular distribution of @sec:ins-other-shapes, here on 198 Ω to 202 Ω. A fraction $(1 - x/a)^2$ of a triangle of half-width $a$ lies beyond $\pm x$. Setting it to 0.05 gives $x = a(1 - \sqrt{0.05}) = \qty{1.553}{\ohm}$, which the simulation reproduces.

*Meaning.* The model is linear, so the law gets $u(R)$ right. Its interval is 3 percent too wide, because the output is a triangle, not a bell. A standard uncertainty needs only the variances of the inputs. A coverage interval needs the shape of the output, and the simulation gives the shape.
:::

::: figure fig:mcp-sum {fig=f2-11-sum width=1}
The two resistors of @ex:mcp-resistors from $10^6$ simulated pairs. (a) The histogram of $R_1$, drawn as a density: flat at 0.5 per ohm from 99 Ω to 101 Ω. (b) The histogram of the sum $R = R_1 + R_2$: a triangle from 198 Ω to 202 Ω with its peak of 0.5 per ohm at 200 Ω. The normal density of the law, with the standard deviation 0.8165 Ω, is drawn over it as a curve. Two bars under it mark the 95 percent intervals. The law's runs from 198.400 Ω to 201.600 Ω, and the simulation's from 198.448 Ω to 201.552 Ω.
:::

## Why it works

The mean of $M$ independent draws of the same quantity tends to the expectation of that quantity as $M$ grows. This is the law of large numbers. In its strong form the convergence happens with probability 1, provided the expectation exists (math3:P1, Chapter 10). Apply it three times. The mean of the $y_r$ tends to the expectation of $Y$. The mean of the $(y_r - \tilde{y})^2$ tends to its variance. The fraction of the $y_r$ below any value $\eta$ tends to the probability $G(\eta)$ that $Y$ lies below $\eta$. So the histogram tends to the density.

How fast does the mean settle? The law says nothing about speed, and Chapter 3 supplies it. The mean of $M$ independent values scatters by $\sigma/\sqrt{M}$ (@sec:rep-standard-error). So $10^4$ trials give $\tilde{y}$ to 1 percent of $u(\tilde{y})$, and each further digit costs a hundred times more trials. That scatter is numerical. It comes from the finite number of trials, not from the measurement, and more trials do not make $u(\tilde{y})$ itself any smaller.

::: check chk:mcp-idea
1. The sum $R_1 + R_2$ of @ex:mcp-resistors is replaced by the difference $R_1 - R_2$. What are its estimate, its standard uncertainty and the shape of its histogram?
2. $10^4$ trials give $u(\tilde{y}) = \qty{0.80}{\ohm}$. By how much does $\tilde{y}$ scatter from one run of $10^4$ trials to the next?
3. Which of the three steps would change if $R_1$ had a Gaussian distribution instead of a rectangle?
:::
