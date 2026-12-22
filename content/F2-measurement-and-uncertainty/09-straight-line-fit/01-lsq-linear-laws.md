---
title: Laws as lines
---

A curve through points is hard to judge by eye, and a straight line is easy. Is there a way to turn the laws of physics into lines? For many laws there is, by the choice of what you plot.

## The choice of axes

The period of a simple pendulum of length $\ell$ is $T = 2\pi\sqrt{\ell/g}$, for small swings. You cannot measure $\ell$ to the centre of mass of the phone directly. You measure $L$, from the pivot to the top of the bag, and the centre of mass lies a distance $c$ further down. So $\ell = L + c$, and squaring the law gives
$$ T^2 = \frac{4\pi^2}{g}\, L + \frac{4\pi^2}{g}\, c . $$ {#eq:lsq-pendulum-line}
This is a line $y = A + Bx$ with $x = L$ and $y = T^2$. The slope is $B = 4\pi^2/g$ and the intercept is $A = Bc$. A plot of $T$ against $L$ is a curve; a plot of $T^2$ against $L$ is a line (@fig:lsq-period-line).

::: figure fig:lsq-period-line {fig=f2-09-period-line width=1}
The six simulated periods of the phone pendulum, plotted in two ways. (a) The period $T$ against the length $L$: the points lie on a curve that rises less and less steeply. (b) The square of the period against the length: the same points lie on a straight line. In both panels the bars of one standard uncertainty are smaller than the dots.
:::

A law written as a line in suitable variables is a **linearized law**. Three more examples show the idea:

- A cup of hot water cools so that its excess temperature over the room, $\theta$, falls as $\theta = \theta_0 \mathrm{e}^{-t/\tau}$. Then $\ln(\theta/\text{K}) = \ln(\theta_0/\text{K}) - t/\tau$ is a line in $t$, with the slope $-1/\tau$.
- In the photoelectric effect the stopping potential is $V = (h/e)\nu - \phi/e$, a line in the frequency $\nu$ with the slope $h/e$. @sec:lsq-millikan fits it.
- A spring stretches in proportion to the load. Its length is $L = L_0 + (g/k) m$ for a hanging mass $m$, a line with the slope $g/k$.

The logarithm needs a number without a unit, so we divide $\theta$ by its unit first. The pendulum and the spring are lines in the measured quantities. The cooling becomes a line only after a function, the logarithm, acts on the readings (@fig:lsq-cooling).

::: figure fig:lsq-cooling {fig=f2-09-cooling width=1}
A cup of water cooling in a room, from simulated readings every 2 minutes for 20 minutes. (a) The excess temperature $\theta$ against the time, on a linear scale: the points fall on a curve that flattens. (b) The same points with $\ln(\theta/\mathrm{K})$ on the vertical axis: they lie on a straight line. The bars of panel (b), drawn ten times longer, grow from left to right, from 0.004 to 0.015.
:::

## The uncertainty of the new variable

The readings carry uncertainties, and the new variable inherits them. For one input, the rule of @sec:prp-one-input gives $u(y) = \lvert f'(x) \rvert\, u(x)$. For the square of the period, $f(T) = T^2$, so
$$ u(T^2) = 2T\, u(T) . $$ {#eq:lsq-u-t2}
The relative uncertainty doubles: $u(T^2)/T^2 = 2\, u(T)/T$. For the logarithm, $f(\theta) = \ln \theta$, and
$$ u(\ln \theta) = \frac{u(\theta)}{\theta} . $$ {#eq:lsq-u-ln}
Both rules are first order. They hold when $u(T)/T$ and $u(\theta)/\theta$ are small, say below a few percent. Then the curve of $f$ is nearly straight over the range of the error (@sec:prp-nonlinear).

The new uncertainties are not equal even when the old ones are. The thermometer reads every temperature with $u = 0.2$ °C. When the cup has cooled to $\theta = 13$ K, $u(\ln\theta)$ is almost four times as large as at the start. A fit must take this into account, and @sec:lsq-weighted shows how.

::: example ex:lsq-u-t2 (The uncertainty of $T^2$)
At $L = \qty{1.500}{m}$ the phone times 20 periods. Their mean is $\bar{T} = \qty{2.52130}{s}$, and their experimental standard deviation of the mean is $u(\bar{T}) = \qty{0.00178}{s}$. Find $T^2$ and $u(T^2)$.

*Estimate.* $T \approx 2.5$ s, so $T^2 \approx 6.4$ s². The relative uncertainty of $T$ is about $0.07$ percent, so that of $T^2$ is about $0.14$ percent, near 0.009 s².

*Solve.* $T^2 = 2.52130^2 = \qty{6.35695}{s^2}$. By @eq:lsq-u-t2, $u(T^2) = 2 \times 2.52130 \times 0.0017802 = \qty{0.0089766}{s^2}$, or 0.0090 s² rounded.

*Check.* The relative uncertainties are $0.0017802/2.52130 = 0.0706$ percent and $0.0089766/6.35695 = 0.1412$ percent, twice as large.

*Meaning.* At the shortest length, 0.300 m, the same rule gives $u(T^2) = \qty{0.0051}{s^2}$. The six values of $u(T^2)$ differ by a factor of 2, so the six points do not deserve equal say in the fit.
:::

The six lengths and periods in the table below come from the lab of @sec:lsq-pendulum-lengths-lab. They are simulated readings, not a measurement: they were made for $g = \qty{9.8100}{m/s^2}$ and $c = \qty{0.0800}{m}$, with a scatter of 0.010 s in each period. The last column comes from @eq:lsq-u-t2.

| $L$ (m) | $\bar{T}$ (s) | $u(\bar{T})$ (s) | $T^2$ (s²) | $u(T^2)$ (s²) |
| --- | --- | --- | --- | --- |
| 0.300 | 1.23700 | 0.00207 | 1.5302 | 0.0051 |
| 0.540 | 1.58315 | 0.00233 | 2.5064 | 0.0074 |
| 0.780 | 1.86170 | 0.00172 | 3.4659 | 0.0064 |
| 1.020 | 2.10435 | 0.00182 | 4.4283 | 0.0077 |
| 1.260 | 2.32310 | 0.00222 | 5.3968 | 0.0103 |
| 1.500 | 2.52130 | 0.00178 | 6.3570 | 0.0090 |

## The line by eye

The oldest way to fit a line is a ruler. You lay it so that the points scatter evenly on both sides, and read the slope. A common shortcut is the line through the first and the last point. @fig:lsq-by-eye shows it for the five lengths of a spring of @sec:lsq-least-squares.

::: figure fig:lsq-by-eye {fig=f2-09-by-eye width=0.8}
The length of a spring against the hanging mass, five simulated readings with bars of 1.5 mm. The vertical axis shows the length minus the reference line $L_\mathrm{r} = \qty{0.250}{m} + (\qty{0.490}{m/kg})\,m$, in millimetres, so that the millimetres show. The dashed line joins the first and the last point and has the slope 0.490 m/kg. The solid line is the least-squares line of @sec:lsq-least-squares, with the slope 0.487 m/kg. The fourth point lies below both lines.
:::

The line by eye has three problems. Two people draw two lines, so the result depends on the person. The line gives no uncertainty for its slope. You could draw the steepest and the flattest lines that still look right, but that is a guess. And the line through the end points ignores the points between them. It also takes the errors of the two end points in full. The rule of the next section has none of these problems.

::: check chk:lsq-linear-laws
1. Which axes make a line of the free fall $h = \tfrac{1}{2} g t^2$, where you measure $h$ and $t$? What is the slope?
2. A period has $T = \qty{1.00}{s}$ and $u(T) = \qty{0.004}{s}$. Find $u(T^2)$ and the relative uncertainty of $T^2$.
3. A count rate falls from 400 to 25 counts per second, each with $u = \qty{2}{s^{-1}}$. By what factor does $u$ of its logarithm grow?
:::
