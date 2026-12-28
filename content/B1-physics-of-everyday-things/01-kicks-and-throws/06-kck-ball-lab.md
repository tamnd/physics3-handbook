---
title: "Lab: the lift on a spinning ball"
---

The paths of @sec:kck-spinning-paths and @sec:kck-sports need a lift coefficient. In this lab you measure one with a phone and a light ball. You throw the ball with backspin and film its flight from the side. At the top of the path the velocity is horizontal. The drag then points along the path, so it does not change the vertical motion, and the vertical acceleration comes from the weight and the Magnus force only. A ball with backspin falls more slowly than $\const{g}$ at its top, and the difference gives $C_\mathrm{L}$.

## The lab

::: lab lab:kck-spinning-ball (The lift on a spinning ball) {kind=home kit=phone}
*Goal.* Film five throws of a light ball with backspin and one throw with no spin. Find the vertical acceleration and the speed at the top of each path, and from them the lift coefficient and the spin parameter.

*Kit.* A phone that films slow-motion video at 240 frames per second. A tripod for the phone. A light plastic ball about $\qty{70}{mm}$ across, with no holes, such as a toy ball; draw a line round it with a marker. A small kitchen scale that reads to $\qty{0.1}{g}$, such as a scale for spices. A strip of paper, a metre stick and a tape measure. A free video-analysis program on a computer, such as Tracker. An open room or a yard with no wind, at least $\qty{7}{m}$ long and $\qty{6}{m}$ wide, and a second person.

*Set-up.* @fig:kck-lab-setup shows the set-up. Weigh the ball. Wrap the strip of paper round it, mark the length of one turn, measure it and divide by $\pi$ to find the diameter. Mark the line of the throw on the floor, about $\qty{5}{m}$ long. Put the phone on the tripod $\qty{5}{m}$ from that line, at its middle, with the lens about $\qty{1.5}{m}$ up and the view at right angles to the line. Lay the metre stick on the line of the throw, so that it is at the same distance from the phone as the ball. Check in the view that the whole throw fits in the picture, from the hand to the landing point.

::: figure fig:kck-lab-setup {fig=b1-01-lab-setup width=0.7}
The set-up seen from above, to scale. The ball flies along the line of the throw, and the phone films it at right angles from $\qty{5}{m}$ away. The metre stick in the plane of the throw gives the scale.
:::

*Method.*

1. Before you start, write down a prediction: will the ball with backspin fall faster or more slowly than $\const{g}$ at its top?
2. Start the slow-motion video. Throw the ball from above the shoulder, as in a basketball shot, at about $\qty{7}{m/s}$ and $\qty{40}{°}$ up. Flick the wrist so that the ball rolls off the tips of your fingers and spins backward: in the video, the top of the ball turns toward you. The top of the path should be about $\qty{2.5}{m}$ up, near the middle of the picture.
3. Make five good throws with backspin. Then make one throw with no spin: push the ball from the palm of the hand, and check in the video that the line on the ball does not turn.
4. In the analysis program, set the scale with the metre stick and the frame rate of the video. Track the centre of the ball in every fourth frame, which gives 60 points per second.
5. For each throw, count the frames that the line on the ball takes for 5 turns, and find the spin in turns per second.

*Analysis.* For each throw, find the highest tracked point. Take the points from $\qty{0.2}{s}$ before it to $\qty{0.2}{s}$ after it, 25 points, and fit a parabola $z = c_0 + c_1 t + c_2 t^2$ to the heights and another to the horizontal positions. The vertical acceleration is $a_z = 2c_2$, and the speed $v$ at the top is the slope of the horizontal fit there. At the top, the Magnus force of backspin points straight up, so $m a_z = -m g + \tfrac12 \rho C_\mathrm{L} A v^2$, and
$$ C_\mathrm{L} = \frac{2m\,(g + a_z)}{\rho A v^2} . $$ {#eq:kck-lab-lift}
Take $\rho = \qty{1.2}{kg/m^3}$ for the air. The spin parameter is $S = \omega r/v$ by @eq:kck-spin-parameter, with $\omega = 2\pi f$ for $f$ turns per second. The fit program gives the uncertainty of $c_2$ and of the slope from the scatter of the points. Find the uncertainty of $C_\mathrm{L}$ from them, then the mean of the five throws with spin and its standard uncertainty, the standard deviation divided by $\sqrt 5$.

*A sample record.* The readings below are simulated. A computer made them to show what the lab gives. It used a ball of $m = \qty{10}{g}$ and $d = \qty{70}{mm}$, $C_\mathrm{D} = 0.5$, and $C_\mathrm{L} = 0.25$ for the throws with spin, and it added a random error of $\qty{2}{mm}$ to each tracked position. Your own readings will differ. Then $A = \qty{3.848e-3}{m^2}$, and the fit gives each $a_z$ with an uncertainty of $\qty{0.062}{m/s^2}$.

| throw | $f$ (turns/s) | $a_z$ (m/s²) | $v$ (m/s) | $S$ | $C_\mathrm{L}$ |
|---|---|---|---|---|---|
| 1 | 6.4 | −8.978 | 3.754 | 0.375 | 0.256 ± 0.019 |
| 2 | 5.9 | −8.945 | 3.853 | 0.337 | 0.252 ± 0.018 |
| 3 | 6.8 | −8.851 | 4.124 | 0.363 | 0.244 ± 0.016 |
| 4 | 6.1 | −9.127 | 3.520 | 0.381 | 0.239 ± 0.022 |
| 5 | 6.6 | −8.888 | 3.847 | 0.377 | 0.270 ± 0.018 |
| 6 (no spin) | 0 | −9.767 | 4.165 | 0 | 0.011 ± 0.015 |

*Your record.* Write down the mass and the diameter of your ball and the frame rate. For each throw, write down the spin, $a_z$ with its uncertainty, $v$, $S$ and $C_\mathrm{L}$ with its uncertainty, in a table like the one above.

::: safety
Throw in an open space, away from windows, lamps and people, and never toward the phone or the second person. Use a light plastic ball, not a hard ball such as a cricket ball or a golf ball. Clear the floor of the landing area, so that nobody trips while picking up the ball. If you throw outdoors, check for traffic before you pick up a ball that rolls away.
:::
:::

## Results

The readings in this section are simulated, as the sample record says. @fig:kck-lab-record shows the fit windows and the results.

::: figure fig:kck-lab-record {fig=b1-01-lab-record width=1}
The sample record (simulated readings). (a) The tracked heights near the top of throw 1, with spin, and of throw 6, with no spin, against the time from the top, with their fitted parabolas. The parabola of the throw with spin is flatter. (b) The lift coefficients of the six throws with their uncertainties. The dashed line is the mean of throws 1 to 5.
:::

Take throw 1. At the top, the factor in @eq:kck-lab-lift is $\rho A v^2/(2m) = \qty{1.2}{kg/m^3} \times \qty{3.848e-3}{m^2} \times (\qty{3.754}{m/s})^2/(2 \times \qty{0.010}{kg}) = \qty{3.254}{m/s^2}$. So $C_\mathrm{L} = (\const{g} - \qty{8.978}{m/s^2})/\qty{3.254}{m/s^2} = 0.256$. The uncertainty of $a_z$ gives $\qty{0.062}{m/s^2}/\qty{3.254}{m/s^2} = 0.019$, and the uncertainty of $v$ adds little.

The five throws with spin give a mean of $C_\mathrm{L} = 0.252$, with a standard deviation of $0.012$ and a standard uncertainty of $0.012/\sqrt 5 = 0.005$. So
$$ C_\mathrm{L} = 0.252 \pm 0.005 \quad \text{at } S = 0.34 \text{ to } 0.38 . $$
The spread of the five values, $0.012$, is less than the uncertainty of each one, about $0.018$, so the tracking errors can explain all the scatter of the throws. The computer used $C_\mathrm{L} = 0.25$, and the method finds it within its uncertainty. A fit of throw 1 with no random error gives $0.2524$: the method itself is off by 1 percent, because the speed changes a little across the window of $\qty{0.4}{s}$. The scale gives the mass to within $\qty{0.05}{g}$, half a percent of $\qty{10}{g}$. This error is the same for all five throws, so the mean does not average it away, but it moves $C_\mathrm{L}$ by only $0.001$.

The throw with no spin is the check of the scale. It must fall at $\const{g}$, and it gives $a_z = \qty{-9.767}{m/s^2} \pm \qty{0.062}{m/s^2}$, within one uncertainty of $-\const{g}$. This check matters, because $C_\mathrm{L}$ comes from the small difference $g + a_z$. An error of 1 percent in the scale changes every $a_z$ by 1 percent, about $\qty{0.09}{m/s^2}$, and every $v^2$ by 2 percent. Together these change $C_\mathrm{L}$ by about 12 percent. A throw with no spin that gives $a_z = -g$ shows that the scale is right to about $\qty{0.062}{m/s^2}/\const{g}$, or 0.6 percent.

## What the lab shows

A ball with backspin falls more slowly at its top than a ball with no spin: the Magnus force holds it up. For this ball the lift is a quarter of $\tfrac12 \rho A v^2$, at a spin parameter near 0.37. This is the same size as the value that we used for a football in @sec:kck-magnus, although the ball and the flow differ. The method has limits. It gives $C_\mathrm{L}$ only at the top of the path, at one speed, and the Reynolds number is low, $\rho v d/\eta = 1.9 \times 10^4$ at $\qty{4}{m/s}$, below the drag crisis. A football in a free kick has a Reynolds number about 20 times larger, so the result is not the $C_\mathrm{L}$ of a football. For your own report, give your table and the mean $C_\mathrm{L}$ with its uncertainty and spin parameter. Also give the result of the throw with no spin, and one sentence on how much your ball is held up at its top.
