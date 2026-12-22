---
title: Design by propagation
---

The law of propagation is a tool for planning as well as for reporting. Before you measure, you can write the model, guess the uncertainty of each input, and see which contribution dominates. Then you change the method so that the dominant contribution shrinks. This section does it three times.

## How many periods to time

Chapter 3 timed a pendulum by hand. One press of a stopwatch has an error with a standard deviation of about 0.05 s, and a run has two presses, so a run of any length is timed with $u_\mathrm{run} = \sqrt{2} \times \qty{0.05}{s} = \qty{0.0707}{s}$ (@ex:rep-ten-swings). If you time $n$ periods in one run, the period is $T = t/n$. By @eq:prp-one-input with the slope $1/n$,
$$ u(T) = \frac{u_\mathrm{run}}{n} . $$
This holds if you count the periods right and if the error of the presses does not grow with the length of the run.

::: example ex:prp-n-periods (How many periods to time)
A pendulum has $L = \qty{0.800}{m}$ with $u(L) = \qty{0.002}{m}$, and a period near 1.794 s. You time $n$ periods by hand, with $u_\mathrm{run} = \qty{0.0707}{s}$. Find the smallest $n$ for which the period contributes no more to $u_\mathrm{r}(g)$ than the length does.

*Estimate.* The length gives 0.25 percent of $g$. The period enters squared, so it must be known to 0.125 percent, about 2.2 ms. That is $0.07/0.0022$, about 30 periods.

*Solve.* By @eq:prp-power, the contribution of the period is $2u_\mathrm{r}(T) = 2u_\mathrm{run}/(nT)$. Set it no larger than $u_\mathrm{r}(L)$:
$$ n \ge \frac{2 u_\mathrm{run}}{T\, u_\mathrm{r}(L)} = \frac{2 \times 0.07071}{1.794 \times 0.0025} = 31.53 . $$
So time at least 32 periods, about one minute. Then $u(T) = \qty{2.210}{ms}$, and the period contributes 0.246 percent beside 0.250 percent from the length. Together, $u_\mathrm{r}(g) = 0.351$ percent.

*Check.* With 100 periods the period contributes 0.079 percent, and $u_\mathrm{r}(g) = 0.262$ percent. Three times the work lowers $u_\mathrm{r}(g)$ by only a quarter, because the length now dominates. @fig:prp-n-periods shows where the two contributions cross.
:::

::: figure fig:prp-n-periods {fig=f2-06-n-periods width=0.9}
The contributions to $u_\mathrm{r}(g)$ against the number of periods timed by hand (@ex:prp-n-periods), with $u(L) = \qty{2}{mm}$ on $L = \qty{0.800}{m}$ and $u_\mathrm{run} = \qty{0.0707}{s}$. Both axes are logarithmic, with $n$ from 1 to 300. The length gives a level line at 0.25 percent. The period gives a falling line, $2u_\mathrm{run}/(nT)$. The combined value, drawn thick, follows the period at small $n$ and the length at large $n$. The two lines cross at $n = 31.5$.
:::

## The best angle to sight a tree

The tree of @fig:prp-opening has the model $H = d \tan\theta$, the height of its top above the phone. The sensitivity coefficients are $c_d = \tan\theta$ and $c_\theta = d/\cos^2\theta$. Divide the contribution of the angle by $H$:
$$ \frac{c_\theta\, u(\theta)}{H} = \frac{d}{\cos^2\theta} \cdot \frac{u(\theta)}{d \tan\theta} = \frac{u(\theta)}{\sin\theta \cos\theta} = \frac{2\, u(\theta)}{\sin 2\theta} , $$ {#eq:prp-best-angle}
with $u(\theta)$ in radians. The distance contributes $u_\mathrm{r}(d)$, whatever the angle. So for a fixed $u(\theta)$, the angle contributes least where $\sin 2\theta$ is largest, at $2\theta = 90$ degrees. The best angle is $\theta = 45$ degrees, where the contribution is $2u(\theta)$, and the best place to stand is at a distance equal to the height.

The minimum is flat. From 30 to 60 degrees, $\sin 2\theta \geq 0.866$, so the angle contributes at most 15 percent more than at 45 degrees. Below 10 degrees and above 80 degrees it contributes three times as much or more. @fig:prp-best-angle draws the curve.

::: example ex:prp-tree (The height of a tree)
From $d = \qty{20.00}{m}$, measured with $u(d) = \qty{0.02}{m}$, the top of a tree is at $\theta = 40^\circ$ with $u(\theta) = 0.5^\circ$. Find $H$ and $u_\mathrm{c}(H)$, and the gain from standing at 45 degrees.

*Estimate.* $\tan 40^\circ$ is near 0.84, so $H$ is near 17 m. The distance is known to 0.1 percent. The angle contributes $2 \times 0.0087/\sin 80^\circ$, about 1.8 percent. So $u_\mathrm{c}(H)$ is near 0.3 m, nearly all from the angle.

*Solve.* $H = \qty{20.00}{m} \times \tan 40^\circ = \qty{16.7820}{m}$. The coefficients are $c_d = \tan 40^\circ = 0.83910$ and $c_\theta = \qty{20.00}{m}/\cos^2 40^\circ = \qty{34.0818}{m/rad}$. With $u(\theta) = 0.5 \times \pi/180 = \qty{0.0087266}{rad}$, the contributions are
$$ u_d(H) = 0.83910 \times \qty{0.02}{m} = \qty{0.016782}{m} , \qquad u_\theta(H) = \qty{34.0818}{m/rad} \times \qty{0.0087266}{rad} = \qty{0.29742}{m} . $$
By @eq:prp-law, $u_\mathrm{c}(H) = \qty{0.29789}{m}$, or 1.78 percent. The tree's top is $H = \qty{16.78}{m}$ above the phone, with $u_\mathrm{c}(H) = \qty{0.30}{m}$.

*Check.* At 45 degrees you stand at $d = \qty{16.782}{m}$, where $c_d = 1$ and $c_\theta = 2d$. Then $u_\mathrm{c}(H) = \qty{0.29358}{m}$, only 1.4 percent better. At 40 degrees you were already near the flat bottom of @fig:prp-best-angle.
:::

::: figure fig:prp-best-angle {fig=f2-06-best-angle width=0.9 interactive=tree-height}
The relative standard uncertainty of the height of a tree against the angle of sight, for $u(\theta) = 0.5$ degree and $u_\mathrm{r}(d) = 0.1$ percent (@ex:prp-tree). The contribution of the angle, $2u(\theta)/\sin 2\theta$, is a U with its minimum of 1.75 percent at 45 degrees. The distance gives a level line at 0.1 percent. The combined value lies a little above the U. Marks show the tree of @ex:prp-tree at 40 degrees, 1.78 percent, and the shaded band from 30 to 60 degrees where the angle contributes at most 2.02 percent.
:::

## The best length of a pendulum

A pendulum of length $L$ has the period $T = 2\pi \sqrt{L/g}$. With a tape of $u(L) = \qty{2}{mm}$ and one hand timing of 20 periods, both contributions fall as $L$ grows. The length gives $u(L)/L$, which falls as $1/L$. The period gives $2u_\mathrm{run}/(20\,T)$, which falls as $1/\sqrt{L}$ because $T$ grows as $\sqrt{L}$. @fig:prp-best-length plots them.

| $L$ (m) | Length (%) | Period (%) | $u_\mathrm{r}(g)$ (%) |
| --- | --- | --- | --- |
| 0.25 | 0.800 | 0.705 | 1.066 |
| 0.5 | 0.400 | 0.498 | 0.639 |
| 0.8 | 0.250 | 0.394 | 0.467 |
| 1.5 | 0.133 | 0.288 | 0.317 |
| 2.5 | 0.080 | 0.223 | 0.237 |

A longer pendulum is always better here, but the gain slows. Beyond about 0.3 m the period dominates, and it falls only as $1/\sqrt{L}$. Going from 1.5 m to 2.5 m needs a much higher pivot and gains a quarter. Timing 40 periods instead of 20 halves the period's contribution at any length. The design question is not "which input is worst" but "which change is cheapest for its gain".

::: figure fig:prp-best-length {fig=f2-06-best-length width=0.9}
The contributions to $u_\mathrm{r}(g)$ against the length of a pendulum, from 0.2 to 3 m, with $u(L) = \qty{2}{mm}$ and one hand timing of 20 periods. Both axes are logarithmic. The length gives a line of slope $-1$, the period a line of slope $-1/2$, and the combined value, drawn thick, lies above both. The two contributions are equal at $L = \qty{0.32}{m}$. The five lengths of the table are marked on the combined curve.
:::

::: check chk:prp-design
1. With $u_\mathrm{run} = \qty{0.0707}{s}$, how many periods of 2.0 s must you time to know $T$ to 1 ms?
2. A building is 30 m tall. Where should you stand to sight its top, and what does the angle contribute to $u_\mathrm{r}(H)$ for $u(\theta) = 1$ degree?
3. From the table, which lowers $u_\mathrm{r}(g)$ more at $L = \qty{0.5}{m}$: a tape with $u(L) = \qty{1}{mm}$ or timing 40 periods?
:::
