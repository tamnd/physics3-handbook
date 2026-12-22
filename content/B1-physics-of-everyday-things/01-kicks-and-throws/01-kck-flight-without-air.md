---
title: Flight without air
---

M1 gave the first model of a thrown ball. In this section we recall it, and we find a test that tells when it is good enough. The test compares the push of the air with the weight of the ball.

## The parabola

In the model of @mod:projectile a ball moves under gravity only, with the constant acceleration $\vec g$ down. Its horizontal speed stays constant, and its path is a parabola in the vertical plane of the first velocity. A ball that leaves flat ground at the speed $v_0$ and the angle $\theta$ above the horizontal lands at the distance
$$ R_0 = \frac{v_0^2 \sin 2\theta}{g} $$ {#eq:kck-range-vacuum}
from the start (@der:projectile-range). The range is largest at $\theta = \qty{45}{°}$, where it is $v_0^2/g$. The model holds for a ball that leaves the ground and lands at the same height, in a uniform field of gravity, with no air.

No real ball flies in a vacuum. The question is how much the air changes the answer. For a shot at the speed of a throw the change is small. For a ping-pong ball it is large. We now find a number that tells the two cases apart.

## The drag against the weight

The air pushes on a ball against its velocity. At the speeds of sport, the push is the quadratic drag of @mod:drag,
$$ F_\mathrm{D} = \tfrac12 \rho C_\mathrm{D} A v^2 , $$
where $\rho$ is the density of the air, $A = \pi d^2/4$ is the area of the ball seen from the front, $d$ is its diameter and $C_\mathrm{D}$ is its drag coefficient. We take $\rho = \qty{1.2}{kg/m^3}$, the density of air near $\qty{20}{°C}$ at sea level.

The drag equals the weight $mg$ at the terminal speed $v_t$ of the ball, @eq:terminal-speed. Since $mg = \tfrac12 \rho C_\mathrm{D} A v_t^2$, the ratio of the drag to the weight at any speed $v$ is
$$ \frac{F_\mathrm{D}}{mg} = \left(\frac{v}{v_t}\right)^2 . $$ {#eq:kck-drag-weight}
This is the number that we want. M1 used it in @est:when-air-matters. When it is small, the air changes the motion only a little. When it is near 1 or more, the drag is as large as the weight, and the parabola fails.

::: example ex:kck-drag-weight (When the drag equals the weight)
A football has the mass $m = \qty{0.43}{kg}$ and the diameter $d = \qty{0.22}{m}$, near the middle of the limits of the rules [@ifab2026]. A ping-pong ball has $m = \qty{2.7}{g}$ and $d = \qty{40}{mm}$ [@ittf2022]. At what speed does the drag on each ball equal its weight?

The area of the football is $A = \pi (\qty{0.22}{m})^2/4 = \qty{0.0380}{m^2}$. For a kicked football with spin we take $C_\mathrm{D} = 0.25$, the value of @sec:kck-drag. Then
$$ v_t = \sqrt{\frac{2mg}{\rho C_\mathrm{D} A}} = \sqrt{\frac{2 \times \qty{0.43}{kg} \times \const{g}}{\qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2}}} = \qty{27.2}{m/s} . $$
For the ping-pong ball, $A = \qty{1.257e-3}{m^2}$ and $C_\mathrm{D} = 0.5$, the value for a smooth ball of M1. Then $v_t = \qty{8.38}{m/s}$.

A kick at $\qty{25}{m/s}$ is close to the terminal speed of the football: the drag is $(25/27.2)^2 = 0.84$ of the weight at the start. A ping-pong ball is hit at about $\qty{10}{m/s}$ in a slow rally, above its terminal speed, so the drag is already $1.42$ times its weight.
:::

The table gives the ratio for four balls at the speeds of their games, in air of density $\qty{1.2}{kg/m^3}$. The drag coefficients are model values: $0.5$ for a smooth ball, as in M1, and $0.25$ for a kicked football, from @sec:kck-drag. The shot and the beach ball have typical values; weigh and measure your own. The last column is the fraction of the range $R_0$ of @eq:kck-range-vacuum that the drag takes away, for a launch at $\qty{45}{°}$ from flat ground, computed by steps as in M1.

| Ball | $m$ (kg) | $d$ (m) | $C_\mathrm{D}$ | $v$ (m/s) | $v_t$ (m/s) | $(v/v_t)^2$ | Range lost at 45° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| shot (men) | 7.26 | 0.12 | 0.5 | 13 | 145 | 0.0081 | 0.6 % |
| football | 0.43 | 0.22 | 0.25 | 25 | 27.2 | 0.84 | 37 % |
| ping-pong ball | 0.0027 | 0.040 | 0.5 | 10 | 8.38 | 1.42 | 49 % |
| beach ball | 0.10 | 0.40 | 0.5 | 8 | 5.10 | 2.46 | 61 % |


The ratio spans more than two powers of ten. The shot is heavy and small, and the air hardly touches it. The beach ball is light and large, and the air stops it in a few metres. @fig:kck-four-balls draws the two forces on each ball.

::: figure fig:kck-four-balls {fig=b1-01-four-balls width=1}
The weight (down) and the drag (back, against the motion to the right) on the four balls of the table at the speeds of their games. In each drawing the weight arrow has the same length, and the drag arrow is $(v/v_t)^2$ times as long. The balls are not to scale.
:::

## When is the air small?

The ratio of @eq:kck-drag-weight is the size of the drag at the start. The ball slows down in flight, so the drag falls, but on the way down the ball gains speed again. To turn the ratio into a change of the range, we compute paths by steps, as in @sec:quadratic-drag of M1, for many values of the ratio. @fig:kck-loss shows the result.

::: figure fig:kck-loss {fig=b1-01-loss width=0.9}
The fraction of the range that the drag takes away, against the ratio $(v_0/v_t)^2$ at the launch, for launches at $\qty{30}{°}$, $\qty{45}{°}$ and $\qty{60}{°}$ from flat ground with quadratic drag. The horizontal axis is logarithmic. The dashed line marks a loss of 10 percent. The dots are the four balls of the table at $\qty{45}{°}$.
:::

::: estimate est:kck-air-small (The 10 percent test)
For a ball launched from flat ground at an angle from $\qty{30}{°}$ to $\qty{60}{°}$, with quadratic drag, a constant $C_\mathrm{D}$, no spin and no wind, the steps give these results.

- When the ratio is small, the fraction of the range lost is close to $k\,(v_0/v_t)^2$, with $k = 0.61$ at $\qty{30}{°}$, $0.78$ at $\qty{45}{°}$ and $0.83$ at $\qty{60}{°}$.
- The loss reaches 10 percent at $(v_0/v_t)^2 = 0.19$ at $\qty{30}{°}$, $0.145$ at $\qty{45}{°}$ and $0.136$ at $\qty{60}{°}$.

So the model without air gives the range to within 10 percent when $(v_0/v_t)^2$ is less than about $0.13$ at these angles. For the shot the ratio is $0.008$, and the model without air is good to better than 1 percent. For the other three balls of the table it is not.
:::

The test has conditions. A ball released above the ground, as a shot is, flies longer and farther, and its best angle is less than $\qty{45}{°}$ even with no air. Spin adds a force that the test leaves out. And the drag coefficient of a ball can change in flight, as @sec:kck-drag shows.

For a football the air matters. @fig:kck-range shows the range of a kick at $\qty{25}{m/s}$ against the angle, with and without drag. With $C_\mathrm{D} = 0.25$ the longest kick goes $\qty{40.1}{m}$ at $\qty{41.5}{°}$, against $\qty{63.7}{m}$ at $\qty{45}{°}$ in a vacuum. With $C_\mathrm{D} = 0.5$, the value for a smooth ball, it goes $\qty{30.5}{m}$ at $\qty{39.5}{°}$. The air takes more than a third of the range, and it moves the best angle down, as in @sec:best-angle of M1.

::: figure fig:kck-range {fig=b1-01-range width=0.9 interactive=kck-range}
The range of a football kicked from the ground at $\qty{25}{m/s}$, against the launch angle. The dashed curve has no air. The solid curves have quadratic drag with $C_\mathrm{D} = 0.25$ and $C_\mathrm{D} = 0.5$. A dot marks the best angle of each curve. In the moving figure, sliders set the speed and the angle, and the two paths are drawn with their ranges.
:::

::: check chk:kck-flight
1. A golf ball has $v_t = \qty{32.4}{m/s}$ (M1). Is the model without air good to 10 percent for a chip shot at $\qty{10}{m/s}$ and $\qty{45}{°}$? For a drive at $\qty{70}{m/s}$?
2. Two balls have the same size and the same $C_\mathrm{D}$. One has four times the mass of the other. How do their terminal speeds compare?
3. Why is the drag at the top of the path less than at the launch?
:::
