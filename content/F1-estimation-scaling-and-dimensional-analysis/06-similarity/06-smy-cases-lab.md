---
title: "Lab: falling paper cases"
---

A paper case for baking falls through the air at a nearly constant speed. A stack of $n$ cases, one inside the other, has the same shape and size, but $n$ times the weight. So a stack is a body of one shape with a weight that you can change by whole steps. This lab tests a law of similarity with a set of such stacks.

## The law

At its terminal speed $v_\text{t}$ the stack falls steadily, and the drag equals the weight $W = nm_1 g$, where $m_1$ is the mass of one case. The list $v_\text{t}$, $W$, $\rho$, $D$, $\eta$, with the diameter $D$ of the case, has the rank 3 and two groups:
$$ \frac{W}{\rho v_\text{t}^{2} D^{2}} = f(\mathrm{Re}) . $$ {#eq:smy-cases-law}
A case of diameter 0.07 m at 1 m/s in air has $\mathrm{Re} = 4.7 \times 10^{3}$. If the drag coefficient of the case is flat in this range, as for the sphere of @sec:bpi-drag, then $f$ is a constant. Then $W \propto v_\text{t}^{2}$ and
$$ v_\text{t} \propto \sqrt{n} . $$ {#eq:smy-cases}
The law holds for stacks of one shape that fall at their terminal speed, at values of $\mathrm{Re}$ where $C_\mathrm{D}$ is flat. Boyle and Pantaleone measured falling coffee filters, a similar shape. They found a drag that grows as $v$ to the power $1.93 \pm 0.04$, close to 2 [@boyle2021].

## The time to reach the terminal speed

A body with a drag proportional to $v^{2}$ never reaches $v_\text{t}$ exactly. After a fall of $y$ from rest, its speed is
$$ v = v_\text{t}\sqrt{1 - e^{-2gy/v_\text{t}^{2}}} . $$ {#eq:smy-cases-speed}
The length $v_\text{t}^{2}/(2g)$ sets the scale. A single case with $v_\text{t} = \qty{1}{m/s}$ has $v_\text{t}^{2}/(2g) = \qty{0.05}{m}$, and after a fall of 0.2 m it has 0.99 of $v_\text{t}$. A stack 9 times heavier is 3 times faster, and its length is 9 times longer. A light stack is at its terminal speed after a short fall, but a heavy stack needs a long one.

::: lab lab:smy-paper-cases (Falling paper cases) {kind=home kit=phone}
*Goal.* Measure the speed of stacks of 1, 2, 4, 6 and 9 paper cases over the last metre of a fall of 2.0 m, find the exponent of $n$ from a log-log fit, and compare it with $\frac{1}{2}$.

*Kit.* A pack of at least 9 paper cases for baking, all of one size. A tape measure and masking tape. A wall with a clear floor in front of it. A phone that films slow motion at 240 frames per second, and a stand or a pile of books for it. A sturdy step stool, and a second person.

*Steps.*

1. Put a strip of tape on the wall at 1.00 m and at 2.00 m above the floor.
2. Set the phone 2 m from the wall, at a height of about 0.5 m, so that it sees the wall from the floor to the strip at 1.00 m (@fig:smy-lab-setup).
3. Start the video. Hold one case by its rim, open side up, with its bottom level with the strip at 2.00 m, and let it go.
4. In the video, count the frames from the frame where the bottom of the case passes the strip at 1.00 m to the frame where it touches the floor. The time is the number of frames over 240.
5. Make five drops with each stack of 1, 2, 4, 6 and 9 cases. Find the mean time $\bar t$ and the speed $v = 1.00\ \mathrm{m}/\bar t$ of each stack.
6. Plot $\log v$ against $\log n$, fit a line, and find its slope.

::: safety
Use a sturdy step stool on a flat floor, never a chair on wheels, and have the second person hold it. Keep the floor clear where the cases land. Paper cases are food items: use new ones, and do not bake with cases that touched the floor.
:::
:::

::: figure fig:smy-lab-setup {fig=f1-06-lab-setup width=0.8}
The set-up of @lab:smy-paper-cases. The phone films the last metre of the fall, from the strip at 1.00 m to the floor. Not to scale.
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured. Use your own readings. They come from @eq:smy-cases-speed with $v_\text{t} = \qty{1.05}{m/s}$ for one case and $v_\text{t} \propto \sqrt{n}$, with a random scatter of the times.

| $n$ | Times of five drops (s) | Mean $\bar t$ (s) | $v$ (m/s) |
| --- | --- | --- | --- |
| 1 | 0.963, 0.908, 0.933, 0.954, 0.988 | 0.949 | 1.054 ± 0.015 |
| 2 | 0.675, 0.646, 0.679, 0.654, 0.696 | 0.670 | 1.493 ± 0.020 |
| 4 | 0.475, 0.500, 0.475, 0.467, 0.458 | 0.475 | 2.105 ± 0.031 |
| 6 | 0.388, 0.396, 0.404, 0.396, 0.383 | 0.393 | 2.542 ± 0.023 |
| 9 | 0.333, 0.317, 0.333, 0.321, 0.342 | 0.329 | 3.038 ± 0.042 |

Each uncertainty is the standard uncertainty of the mean of five drops, carried from $\bar t$ to $v$. The fit by least squares to the five points of $\log v$ against $\log n$ gives the slope $0.484 \pm 0.007$ (@fig:smy-lab-loglog). That is 2.3 standard uncertainties below $\frac{1}{2}$.

::: figure fig:smy-lab-loglog {fig=f1-06-lab-loglog width=0.8 interactive=smy-cupcakes}
The speeds of @lab:smy-paper-cases over the last metre against the number of cases, on log-log axes, with bars of one standard uncertainty and the line of the fit. The readings are simulated. The dashed line has the slope $\frac{1}{2}$ of @eq:smy-cases.
:::

*The condition.* The low slope comes from the heavy stacks. With $v_\text{t} = \qty{3.15}{m/s}$, the stack of 9 has $v_\text{t}^{2}/(2g) = \qty{0.51}{m}$. By @eq:smy-cases-speed it has only 0.928 of $v_\text{t}$ when it passes the strip at 1.00 m, and its mean speed over the last metre is 0.969 of $v_\text{t}$. The stacks of 1, 2 and 4 are within 0.2 % of their $v_\text{t}$. The fit of these three points alone gives the slope $0.499 \pm 0.002$.

*What the lab shows.* The stacks follow the law of similarity where its condition holds, and they leave it where the condition fails. A slope that differs from the prediction is a reason to check each condition, before a new law is sought.
