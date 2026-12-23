---
title: Terminal speed
---

Drop a badminton shuttlecock from above your head. It turns cork first, speeds up for a moment, and then falls at a steady speed of about \qty{7}{m/s}, much more slowly than a stone. The drag of @sec:drg-air-pushes explains this, and this section follows the fall from the release to the steady speed. It uses one body all the way through: a shuttlecock of mass $m = \qty{5.0}{g}$ with the drag factor $b = \qty{1.0e-3}{kg/m}$. These values are close to those of a real one.

## Three moments of a fall

Take down as the positive direction. Two forces act on the falling shuttlecock: its weight $F_g = mg$ (@eq:wgt-weight), down, and the drag of the air $F_D = b v^2$, up, against its velocity. The weight stays the same during the fall, but the drag grows with the speed. So the net force down, $F_\text{net} = mg - b v^2$, shrinks as the shuttlecock speeds up. @fig:drg-fall-fbd shows the free-body diagram at three moments.

What happens to these two forces during the fall? At the release the speed is zero, so there is no drag. The net force is the weight, and the acceleration is $g$, as in free fall. Midway, at about \qty{5}{m/s}, the drag has grown to half the weight. The net force is half the weight, and the acceleration is $g/2$: the shuttlecock still speeds up, but more slowly. Later the drag equals the weight, so the net force is zero, the acceleration is zero, and the speed stops growing.

::: figure fig:drg-fall-fbd {fig=s14-11-fall-fbd width=1 interactive=drg-fall}
The free-body diagram of a falling shuttlecock at three moments, with the forces to one scale. (a) At the release: the weight only. (b) Midway: the drag of the air is half the weight. (c) At the terminal speed: the drag equals the weight. Look at how the drag arrow grows while the weight arrow stays the same.
:::

In the last panel the shuttlecock still moves down, fast, with no net force on it. This is the first law (@law:inr-first-law): with zero net force, the velocity stays the same. Nothing has to push the shuttlecock down to keep it moving. The moving version of the figure lets you change the mass and the drag factor and watch the arrows and the speed change.

## The terminal speed

The steady speed at which the drag of the air on a falling body equals its weight is the **terminal speed** of the body, $v_t$. A body that falls from rest through still air speeds up toward this speed and then stays close to it. The balance of the two forces gives it.

::: derivation der:drg-terminal-speed (The terminal speed)
A body of mass $m$ falls straight down through still air, and the drag on it follows @eq:drg-quadratic, with $b > 0$. At the terminal speed the net force is zero, so the drag equals the weight:
$$ b v_t^2 = m g . $$
Divide both sides by $b$ to get $v_t^2 = mg/b$. The speed $v_t$ is not negative, so it is the positive square root:
$$ v_t = \sqrt{\frac{m g}{b}} . $$ {#eq:drg-terminal}
:::

The formula says two things that you can test with paper cases or balls. A heavier body of the same size and shape, with the same $b$, has a larger terminal speed. But four times the mass gives only twice the speed, because of the square root. And a body with a larger drag factor, such as a skydiver who spreads her arms, falls more slowly. For the shuttlecock, @eq:drg-terminal gives \qty{7.00}{m/s}, close to the speed of a real one.

::: example ex:drg-skydiver (The terminal speed of a skydiver)
A skydiver of mass $m = \qty{80}{kg}$, with her gear, falls belly down with her arms and legs spread. Her drag factor is $b = \qty{0.25}{kg/m}$. Find her terminal speed.

Inputs: $m = \qty{80}{kg}$, $b = \qty{0.25}{kg/m}$, $g = \const{g}$. The air is still.

Estimate: her weight is about \qty{800}{N}, and 800 divided by 0.25 is 3200. The square root of 3200 is a little less than 60, so her terminal speed is near \qty{60}{m/s}.

By @eq:drg-terminal,
$$ v_t = \sqrt{\frac{m g}{b}} = \qty{56.03}{m/s} \approx \qty{56.0}{m/s} , $$
which is about \qty{202}{km/h}.

Units: $\mathrm{kg} \times \mathrm{m/s^2} / (\mathrm{kg/m}) = \mathrm{m^2/s^2}$, and its square root is $\mathrm{m/s}$.

Check: the result lies close to the estimate. Skydivers in this position fall at about \qty{200}{km/h} [@ling2016, Section 6.4].
:::

## A fall step by step

The terminal speed is where the fall ends up. How does the speed grow on the way? The equations of motion of Chapter 3 hold only for a constant acceleration, and here the acceleration shrinks as the speed grows. @sec:snd-changing-force met this problem: over a short time step $\Delta t$ the acceleration is nearly constant, so the velocity changes by $a\,\Delta t$. Do this again and again, and you follow the whole fall.

Each step has four parts, and it begins with the speed $v$ at the start of the step. Find the drag $b v^2$, then the net force $mg - b v^2$, then the acceleration $a = F_\text{net}/m$ (@law:snd-second-law). Last, take this acceleration as constant over the step: the speed at the end is $v + a\,\Delta t$, and it starts the next step. The table gives the first six steps for the shuttlecock, whose weight is $mg = \qty{49.05}{mN}$, with $\Delta t = \qty{0.1}{s}$.

| $t$ (s) | $v$ at the start (m/s) | $F_D$ (mN) | $F_\text{net}$ (mN) | $a$ (m/s²) | $v$ at the end (m/s) |
| --- | --- | --- | --- | --- | --- |
| 0.0 | 0.00 | 0.00 | 49.05 | 9.81 | 0.98 |
| 0.1 | 0.98 | 0.96 | 48.09 | 9.62 | 1.94 |
| 0.2 | 1.94 | 3.77 | 45.28 | 9.06 | 2.85 |
| 0.3 | 2.85 | 8.11 | 40.94 | 8.19 | 3.67 |
| 0.4 | 3.67 | 13.45 | 35.60 | 7.12 | 4.38 |
| 0.5 | 4.38 | 19.18 | 29.87 | 5.97 | 4.98 |

The table carries all the digits and rounds only what it prints. So a step done by hand from the printed values can differ in the last digit. Read down the columns: the drag grows faster and faster, the net force shrinks, and the speed grows by less in each step. @fig:drg-steps draws each step as a bar, split into the drag and the net force. In the moving version of the figure, a slider adds the steps one at a time.

::: figure fig:drg-steps {fig=s14-11-steps width=1 interactive=drg-steps}
The step-by-step computation of the fall of the shuttlecock, with steps of \qty{0.1}{s}, for the first two seconds. Each bar has the height of the weight. The drag of the air at the start of the step is on top, and the net force is below it. Look at how the net force shrinks from step to step as the drag grows.
:::

::: example ex:drg-three-steps (Three steps by hand)
Compute the first three steps of the table for the shuttlecock, which falls from rest.

Inputs: $m = \qty{5.0}{g}$, $b = \qty{1.0e-3}{kg/m}$, $\Delta t = \qty{0.1}{s}$, $g = \const{g}$, and the speed at the release $v_0 = \qty{0}{m/s}$.

Estimate: in each step the speed grows by a little less than $g\,\Delta t$, about \qty{1}{m/s}. So after three steps it is a little less than \qty{3}{m/s}.

Step 1. At the release there is no drag, so the acceleration is $a_0 = g = \qty{9.81}{m/s^2}$, and
$$ v_1 = v_0 + a_0 \Delta t = \qty{0.981}{m/s} . $$

Step 2. The drag is $F_D = b v_1^2 = \qty{0.962}{mN}$, and the net force is $F_\text{net} = m g - F_D = \qty{48.09}{mN}$. Then $a_1 = F_\text{net}/m = \qty{9.62}{m/s^2}$, and
$$ v_2 = v_1 + a_1 \Delta t = \qty{1.94}{m/s} . $$

Step 3. Now $F_D = b v_2^2 = \qty{3.77}{mN}$ and $F_\text{net} = m g - F_D = \qty{45.28}{mN}$. Then $a_2 = F_\text{net}/m = \qty{9.06}{m/s^2}$, and
$$ v_3 = v_2 + a_2 \Delta t = \qty{2.85}{m/s} . $$

Units: $\mathrm{kg/m} \times \mathrm{m^2/s^2}$ is the newton; a newton for each kilogram is $\mathrm{m/s^2}$; and $\mathrm{m/s^2} \times \mathrm{s} = \mathrm{m/s}$.

Check: the result lies close to the estimate and to the table. Without air the speed after \qty{0.3}{s} would be \qty{2.94}{m/s}; the drag has taken off a little.
:::

## The velocity-time graph

Keep going, and the steps trace out the whole fall, @fig:drg-vt-curve. The graph starts with the slope $g$, as in free fall, and it bends over as the drag grows. It comes closer and closer to the line $v = v_t$ and never crosses it. After about \qty{2}{s} the shuttlecock is within one percent of its terminal speed.

::: figure fig:drg-vt-curve {fig=s14-11-vt-curve width=0.9}
The velocity-time graph of the falling shuttlecock. The dots come from steps of \qty{0.1}{s}, as in the table; the curve comes from steps of \qty{0.001}{s}. The dashed line is the terminal speed, and the straight grey line is a fall with no air. Look at how the dots lie a little above the curve.
:::

Why do the dots lie above the curve? In each step the table uses the acceleration at the start, the largest value in the step, because the drag grows during the step. So the steps of \qty{0.1}{s} give a speed a little too high, and a smaller step makes this error smaller. At $t = \qty{0.6}{s}$, steps of \qty{0.1}{s} give \qty{4.98}{m/s}, steps of \qty{0.05}{s} give \qty{4.89}{m/s}, and steps of \qty{0.001}{s} give \qty{4.81}{m/s}. A computer takes thousands of small steps in a moment; this is how the curve of the figure was drawn.

::: check chk:drg-terminal
1. A body falls at its terminal speed. What is the net force on it, and what is its acceleration?
2. A ball of mass \qty{0.20}{kg} falls at its terminal speed. Find the drag of the air on it.
3. A body has $m = \qty{0.10}{kg}$ and $b = \qty{0.010}{kg/m}$. Find its terminal speed.
4. Two balls have the same size and shape, and one has four times the mass of the other. Compare their terminal speeds.
5. Why does a step-by-step computation with a smaller time step give a better result?
:::
