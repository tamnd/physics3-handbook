---
title: When the law of propagation fails
---

The law of propagation replaces the model by its tangent plane at the estimates. Chapter 6 found three places where that goes wrong (@sec:prp-nonlinear). The model may bend across the spread of an input, a denominator may come near zero, or a slope may vanish. Monte Carlo shows how large the error is in each case, and what the output looks like instead.

## The tower at three angles

Sight the tower of the opening from the same 10.00 m, at three angles in turn: 30, 60 and 80 degrees. The inputs keep their uncertainties, $u(d) = \qty{0.02}{m}$ and $u(\theta) = 1.0^\circ$, and each angle gets $10^6$ simulated trials. @tbl:mcp-tower gives both methods side by side.

| $\theta$ | $h$ (m) | $u(h)$ (m) | Law, 95 % (m) | $\tilde{y}$ (m) | $u(\tilde{y})$ (m) | Monte Carlo, 95 % (m) |
| --- | --- | --- | --- | --- | --- | --- |
| 30° | 5.7735 | 0.2330 | 5.3168 to 6.2302 | 5.7760 | 0.2330 | 5.3262 to 6.2381 |
| 60° | 17.3205 | 0.6990 | 15.9505 to 18.6905 | 17.3420 | 0.7013 | 16.0282 to 18.7721 |
| 80° | 56.7128 | 5.7892 | 45.3661 to 68.0595 | 57.3059 | 6.0277 | 47.2182 to 70.7414 |

: The height of the tower by the law of propagation and by $10^6$ simulated trials at each angle. The interval of the simulation is the probabilistically symmetric one. {#tbl:mcp-tower}

At 30 degrees the two methods agree to 0.01 m, a small fraction of $u$. At 60 degrees the simulated interval sits 0.08 m higher than the law's. At 80 degrees it sits about 2 m higher and is 0.83 m longer. The relative uncertainty of the law is the same at 30 and at 60 degrees, 4.0 percent, but the shift is not. It grows with the curvature of the tangent, which Chapter 6 found as the shift of the mean, $\tfrac{1}{2} f''(\theta)\,u^2(\theta)$ (@eq:prp-second-order). At 80 degrees $f'' = 2d\tan\theta/\cos^2\theta = \qty{3762}{m/rad^2}$, and the shift is $\tfrac{1}{2} \times 3762 \times 0.017453^2\ \mathrm{m} = \qty{0.573}{m}$. The simulated mean lies 0.593 m above $h$.

::: figure fig:mcp-tower-angles {fig=f2-11-tower-angles width=1 interactive=mcp-steep-angle}
The height of the tower from 10.00 m at three angles of sight, each from $10^6$ simulated trials, as histograms drawn as densities. The normal density of the law of propagation is drawn over each as a curve. (a) 30 degrees, heights from 4.8 m to 6.8 m: the histogram and the curve coincide. (b) 60 degrees, from 15 m to 20 m: the histogram leans slightly to the right of the curve. (c) 80 degrees, from 30 m to 100 m: the histogram peaks left of the curve and has a long right tail. In the moving version, a slider sets the angle from 30 to 85 degrees, with $10^5$ trials.
:::

Why is the output skewed? The skew follows the tangent. Between 79 and 81 degrees the tangent rises from 5.14 to 6.31. Angles above 80 degrees stretch the heights out, and angles below squeeze them together. @fig:mcp-tower-angles shows the result, and its moving version shows the histogram and the bell parting as the angle nears 90 degrees.

## A ratio with a small denominator

The ball of Chapter 6 crosses two gates $s = \qty{1.00}{m}$ apart, taken as exact, in $t = \qty{0.050}{s}$ with $u(t) = \qty{0.010}{s}$, normal. The speed is $v = s/t = \qty{20.0}{m/s}$, and the law gives $u(v) = s\,u(t)/t^2 = \qty{4.0}{m/s}$. Its 95 percent interval runs from 12.2 m/s to 27.8 m/s.

$10^6$ simulated times give speeds with the median 20.00 m/s and the symmetric interval from 14.37 m/s to 32.87 m/s. The shortest interval runs from 13.40 m/s to 30.43 m/s. Both lie well above the law's, and the upper end is 5 m/s higher (@fig:mcp-ratio). A time 2 standard deviations short, 0.030 s, gives 33 m/s. A time 2 standard deviations long, 0.070 s, gives only 14 m/s.

Which of these numbers can be trusted? Here the mean and the standard deviation misbehave. Run the simulation five more times with other seeds. Over the six runs the interval ends agree within 0.06 m/s, from 14.37 m/s to 14.38 m/s and from 32.87 m/s to 32.93 m/s. But the standard deviation wanders from 4.94 m/s to 5.17 m/s, and the mean from 20.924 m/s to 20.934 m/s. A normal $t$ can come close to zero, where $s/t$ is enormous, and those rare trials decide the mean and the spread. In theory $s/t$ with a normal $t$ has no mean and no variance at all. So report the median and a coverage interval, which are stable, and say so. Better still, time a longer path.

::: figure fig:mcp-ratio {fig=f2-11-ratio width=0.9}
The speed $v = s/t$ of the ball of Chapter 6 from $10^6$ simulated times, normal about 0.050 s with $u = \qty{0.010}{s}$. The histogram, drawn as a density from 0 to 60 m/s, peaks near 18.6 m/s and has a long tail to the right. The normal density of the law, with the mean 20.0 m/s and the standard deviation 4.0 m/s, is drawn over it as a curve. Two bars under it mark the 95 percent intervals. The law's runs from 12.2 m/s to 27.8 m/s, and the simulation's from 14.37 m/s to 32.87 m/s.
:::

## Where the output is not Gaussian

The law of propagation gives a standard uncertainty. A coverage interval from it needs one more assumption: that the output is nearly Gaussian. That assumption can fail even when the model is linear. The resistors of @ex:mcp-resistors gave a triangle, and its 95 percent interval was 3 percent shorter than $\pm 1.96\,u$. When one rectangular input dominates a budget, the output is close to a rectangle, and its 95 percent interval is only $\pm 1.65\,u$.

The three cases of this section fail in different ways. A bending model shifts and skews the output, and a small denominator gives it a long tail. A dominant input that is not Gaussian lends the output its own shape. A slope of zero, the third case of Chapter 6, makes the law give $u = 0$ for an output that does scatter. @exr:mcp-square simulates it. @exr:mcp-short-pendulum simulates $g$ from a short pendulum, where both the bending of $1/T^2$ and a large $u(T)$ matter. In each case the simulation needs nothing new: the same draws, the same model and the same sorted list.

::: check chk:mcp-nonlinear
1. From @tbl:mcp-tower, by how much does the simulated interval at 80 degrees exceed the law's at each end?
2. In the ratio $s/t$, the time is given $u(t) = \qty{0.002}{s}$ instead. Would you expect the law and the simulation to agree, and why?
3. Why is the median of the simulated speeds 20.00 m/s, equal to $s/t$ at the estimate, while their mean is 20.93 m/s?
:::
