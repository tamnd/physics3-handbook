---
title: "Lab: the milestone by Monte Carlo"
---

Chapter 5 built the budget of the phone pendulum, and Chapter 7 added the covariance of the two lengths read with one tape. Both used the law of propagation. Is the law good enough for this budget, and is $g \pm 1.96\,u$ the right 95 percent interval? A million simulated sets of inputs answer both questions.

::: lab lab:mcp-milestone (The pendulum budget by Monte Carlo) {kind=reproduction}
*Goal.* Assign a distribution to each input of the pendulum budget, and run $10^6$ trials of the model. Compare the estimate, the standard uncertainty and the 95 percent interval with the law of propagation. Validate the law by the test of @sec:mcp-validation.

*Kit.* A computer with a spreadsheet or with Python and its numpy library. The budget of @sec:bdg-pendulum-lab and the covariance of @sec:cov-matrix.

*Steps.*

1. Write the model @eq:bdg-pendulum-model as one formula of the six inputs, with $L = \ell + d$.
2. Give each input a distribution from the way it was evaluated, as in @tbl:mcp-lab-inputs. Split $\ell$ and $d$ into their parts, so that the class of the tape is one part that both share.
3. Draw $10^6$ trials. Each trial draws every part once, and the error of the tape class enters both $\ell$ and $d$. In a spreadsheet, a column of RAND() gives uniform numbers, and @eq:mcp-rect-tri turns them into rectangles. In Python, numpy gives an array of $10^6$ draws in one call.
4. Compute $g$ for every trial. Find the mean, the standard deviation, and the symmetric 95 percent interval from the sorted values, at the places $25\,000$ and $975\,000$.
5. Compute the law's interval $g \pm 1.96\,u_\mathrm{c}(g)$, and the differences $d_\mathrm{low}$ and $d_\mathrm{high}$ of @eq:mcp-validation. Validate the law to one and to two significant digits.
6. Change one judgement: draw $r_\mathrm{g}^2$ from a normal distribution with the same $u$, and run again.
7. Run $10^4$ trials as well, and compare their interval with that of $10^6$.
:::

| Input | Estimate | Parts and their distributions | $u$ by the law |
| --- | --- | --- | --- |
| $\ell$ | 704.0 mm | two ends of the reading, each rectangular $\pm 0.5$ mm; the tape class, rectangular $\pm 0.5$ mm, shared with $d$ | 0.500 mm |
| $d$ | 96.0 mm | the balance point, rectangular $\pm 2$ mm; two ends, each rectangular $\pm 0.5$ mm; the tape class, shared | 1.258 mm |
| $T$ | 1.800226 s | the mean of five runs, a scaled $t$ with 4 degrees of freedom and the scale 0.1109 ms; the clock, rectangular $\pm 0.090$ ms | 0.1225 ms |
| $\theta_0$ | 0.120 rad | rectangular $\pm 0.010$ rad | 0.0058 rad |
| $r_\mathrm{g}^2$ | 0.002602 m² | rectangular $\pm 0.000901$ m², a judgement of 20 percent | 0.00052 m² |
| $C_\mathrm{b}$ | 1.000606 | rectangular $\pm 0.000525$ | 0.000303 |

: The inputs of the pendulum budget of Chapter 5 with the distributions of the lab. Each rectangle has the half-width $\sqrt{3}\,u$ of its part. {#tbl:mcp-lab-inputs}

The period needs a word. In JCGM 101, a mean of $n$ readings with the experimental standard deviation $s$ gets a $t$ distribution [@jcgm2008mc]. It has $n - 1$ degrees of freedom and the scale $s/\sqrt{n}$. Its standard deviation is $s/\sqrt{n}$ times $\sqrt{\nu/(\nu - 2)}$, which is $\sqrt{2}$ for $\nu = 4$. So the simulation gives the scatter of the period a standard uncertainty of 0.157 ms where the law used 0.111 ms. This is how the Monte Carlo method uses the degrees of freedom of a Type A evaluation.

## The analysis

*Simulated trials.* The trials of this section are simulated from the budget of Chapter 5, whose readings were simulated too. The law gives $g = \qty{9.808492}{m/s^2}$ and, with the covariance of the tape, $u_\mathrm{c}(g) = \qty{0.019301}{m/s^2}$. Its 95 percent interval runs from 9.770663 m/s² to 9.846321 m/s².

The $10^6$ trials give $\tilde{y} = \qty{9.808528}{m/s^2}$ and $u(\tilde{y}) = \qty{0.019332}{m/s^2}$. Their symmetric 95 percent interval runs from 9.771571 m/s² to 9.845477 m/s², and the shortest interval agrees with it to $10^{-5}$ m/s². So the output is symmetric, and its histogram is close to the bell of the law (@fig:mcp-lab-pendulum).

*Validation.* The differences are $d_\mathrm{low} = \qty{0.00091}{m/s^2}$ and $d_\mathrm{high} = \qty{0.00084}{m/s^2}$. To two digits, $u = \qty{0.019}{m/s^2}$ gives $\delta = \qty{0.0005}{m/s^2}$, and the law fails. To one digit, $u = \qty{0.02}{m/s^2}$ gives $\delta = \qty{0.005}{m/s^2}$, and it passes with a wide margin. The run is precise enough for that test: each end of the interval scatters by about $2.7\,u/\sqrt{M} = \qty{0.00005}{m/s^2}$, below $\delta/5 = \qty{0.0001}{m/s^2}$.

::: figure fig:mcp-lab-pendulum {fig=f2-11-lab-pendulum width=1}
The phone pendulum by simulation, from the budget of Chapter 5 with the shared tape of Chapter 7. (a) The histogram of $g$ from $10^6$ simulated trials, drawn as a density from 9.72 m/s² to 9.90 m/s². A curve shows the normal density of the law, with mean 9.8085 m/s² and standard deviation 0.0193 m/s². Bars under it mark the 95 percent intervals: the law's from 9.7707 m/s² to 9.8463 m/s², and the simulation's from 9.7716 m/s² to 9.8455 m/s². (b) The two ends of the simulated interval for $M = 10^4$, $10^5$ and $10^6$, as points. The scale gives their difference from the law's ends, from $-0.006$ m/s² to $+0.006$ m/s². Shaded bands mark $\pm\delta$ for one digit, 0.005 m/s², and for two digits, 0.0005 m/s².
:::

## Comparison and limits

The simulated interval is 0.0018 m/s² shorter than the law's, while its $u$ is 0.16 percent larger. Where do these differences come from? Each has a cause in the budget:

- *The shape.* In the budget of Chapter 5, the distance $d$ gives 67 percent of the variance. Most of $u(d)$, 1.155 mm out of 1.258 mm, is the rectangle of the balance point. That flat part passes to $g$ and makes the output a little flatter than a bell. Its 95 percent interval is $\pm 1.91\,u$ rather than $\pm 1.96\,u$.
- *The period.* The $t$ distribution of the mean period adds $c_T^2 s^2(\bar{T})$ to the variance. That is $(10.897 \times 0.1109 \times 10^{-3})^2 = \qty{1.46e-6}{m^2/s^4}$, which raises $u$ to 0.019339 m/s², close to the simulated 0.019332 m/s².
- *The curvature.* The mean lies only 0.000036 m/s² above the law's $g$. Over the spread of its inputs the model is close to linear.

The judgements on the small inputs hardly matter. With $r_\mathrm{g}^2$ normal instead of rectangular, $u(\tilde{y}) = \qty{0.019347}{m/s^2}$. The interval then runs from 9.771578 m/s² to 9.845507 m/s², within 0.00003 m/s² of the first run. The first $10^4$ trials give $u(\tilde{y}) = \qty{0.019432}{m/s^2}$ and the interval from 9.770831 m/s² to 9.845749 m/s². Its ends lie up to 0.0007 m/s² from those of $10^6$ trials, enough for a test to one digit but not to two.

So the milestone of the book stands: $g = \qty{9.8085}{m/s^2}$ with $u_\mathrm{c}(g) = \qty{0.0193}{m/s^2}$, and the law of propagation is validated to one significant digit. Reported to two digits, the 95 percent interval should be the simulated one, from 9.7716 m/s² to 9.8455 m/s². The simulation cannot test what the budget leaves out, such as the air carried along with the phone. Chapter 12 returns to that, and Chapter 13 reports the result with its coverage factor.
