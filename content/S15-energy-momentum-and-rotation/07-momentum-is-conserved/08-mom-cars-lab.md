---
title: "Lab: toy-car collisions"
---

Two toy cars on a table make a rougher test of momentum than the carts of this chapter. Their wheels rub, they touch for a few milliseconds, and a phone camera is the only clock. In this lab you film a bouncy and a sticky collision of two cars, and you read their positions in Tracker, as in S14 (@sec:vel-tracker-lab). The system is the two cars, with the positive direction to the right. Gravity and the push of the table cancel, so only rolling friction acts along the table. The total momentum should then be conserved in each collision, as long as friction stays small (@eq:mom-conservation).

## The lab

::: lab lab:mom-cars (Toy-car collisions) {kind=home kit=phone}
*Goal.* Compare the total momentum and the kinetic energy of two toy cars before and after a bouncy and a sticky collision, with their uncertainties.

*Kit.* Two toy cars of 100 to \qty{200}{g}, a strip of Velcro or a lump of modelling clay, and two books as stops. A kitchen scale that reads to \qty{1}{g}, and a metre stick. A phone that films at 240 frames per second, and a computer with Tracker, of the Open Source Physics project. For step 9, a tennis ball, a rubber bouncy ball and the app phyphox.

*Set-up.* @fig:mom-cars-setup shows the set-up. Stand a book at each end of about \qty{1}{m} of smooth table. Lay the metre stick close beside the path of the cars, on the side of the phone. Stick the hook side of the Velcro on the front of car 1, and the loop side on the back of car 2. Draw a dot on the side of each car. Put the phone on books about \qty{1}{m} away, level with the cars and square onto their path.

::: figure fig:mom-cars-setup {fig=s15-07-lab-setup width=1}
The set-up of the lab (not to scale). (a) What the phone sees. Two toy cars stand between two stops, with a metre stick along their path and a dot on the side of each. Car 1 moves towards car 2, which is at rest. (b) The set-up seen from above. The phone looks square onto the path from about \qty{1}{m} away.
:::

*Steps.*

1. Write down your prediction. Which quantities will stay the same in each collision?
2. Weigh each car with its Velcro on, and write down $m_1$ and $m_2$ in kilograms.
3. Turn car 2 round, so that the hooks of car 1 meet bare plastic. Set car 2 at rest near the middle.
4. Start the video, and push car 1 gently towards car 2. Let go well before the hit.
5. Turn car 2 back, so that the Velcro strips meet. Film a second collision in the same way.
6. In Tracker, set the true frame rate, 240 frames per second, and calibrate with the metre stick.
7. Find the last frame before the cars touch. Mark both dots 12 and 2 frames before it, and 4 and 14 frames after it.
8. Find each velocity with its sign. Then find the total momentum and the kinetic energy before and after.
9. Drop each ball five times from \qty{1.00}{m} onto a hard floor. Find $e$ with the phyphox experiment "(In)elastic collision" [@staacks2018].

::: safety
Run the cars on the floor, or on a table with a stop at each end. Push the cars gently, and never throw them. Keep the phone back from the edge of the table, and drop the balls where nothing can break.
:::
:::

The cars touch for about two frames, and the marks of step 7 stay clear of the touch, so each velocity belongs to a car that rolls freely. Many phones store a slow-motion video for playback at 30 frames per second, which is why step 6 sets the true rate. If you use clay instead of Velcro, weigh car 1 again with the clay on.

## Results

The readings in this section are simulated: a computer made them to show what a lab of this kind gives. It took cars of \qty{0.182}{kg} and \qty{0.104}{kg}, with car 2 at rest. Car 1 hit at \qty{0.95}{m/s} in the bouncy run and at \qty{0.75}{m/s} in the sticky run. Rolling friction slowed the cars by 0.20 and \qty{0.25}{m/s^2}. The computer added a scatter of about \qty{0.4}{mm} to each mark and rounded the marks to \qty{1}{mm}. Your own readings will differ.

| Run | Car | Frame 108 | Frame 118 | Frame 124 | Frame 134 |
| --- | --- | --- | --- | --- | --- |
| bouncy | 1 | 250 | 290 | 306 | 322 |
| bouncy | 2 | 430 | 430 | 444 | 485 |
| sticky | 1 | 261 | 292 | 307 | 327 |
| sticky | 2 | 430 | 430 | 436 | 456 |

: The simulated positions of the dots in millimetres. Frame 120 is the last frame before the cars touch. {#tbl:mom-cars-marks}

Each velocity comes from two marks ten frames apart, which take $10/240$ of a second, or \qty{0.04167}{s}. A mark is uncertain by about \qty{1}{mm}, so the difference of two marks is uncertain by about $\sqrt2 \times \qty{1}{mm} = \qty{1.4}{mm}$, as in @sec:cen-track-lab. Each speed is then uncertain by $\qty{1.4}{mm} / \qty{0.04167}{s} = \qty{0.034}{m/s}$. The scale adds less than 1 percent to the masses, so the speeds give by far the largest part.

::: example ex:mom-cars-sticky (The sticky run)
Find the total momentum and the kinetic energy before and after the sticky collision, with their uncertainties.

Inputs: $m_1 = \qty{0.182}{kg}$, $m_2 = \qty{0.104}{kg}$; the marks of the sticky run in @tbl:mom-cars-marks; each speed $\pm\qty{0.034}{m/s}$.

Estimate: $p \approx \qty{0.18}{kg} \times \qty{0.75}{m/s} \approx \qty{0.14}{kg m/s}$ before the touch.

*The velocities.* Before the touch, car 1 moves $\qty{292}{mm} - \qty{261}{mm} = \qty{31}{mm}$ in \qty{0.04167}{s}, so $v_1 = \qty{0.744}{m/s}$, while car 2 is at rest. After it, both dots move \qty{20}{mm}, so the joined cars move at $v' = \qty{0.480}{m/s}$.

*The momentum.* Before, $p = \qty{0.182}{kg} \times \qty{0.744}{m/s} = \qty{0.135}{kg m/s}$, uncertain by $\qty{0.182}{kg} \times \qty{0.034}{m/s} = \qty{0.006}{kg m/s}$. After, $p' = \qty{0.286}{kg} \times \qty{0.480}{m/s} = \qty{0.137}{kg m/s}$, uncertain by $\qty{0.286}{kg} \times \qty{0.034}{m/s} = \qty{0.010}{kg m/s}$.

*The energy.* Before, $K = \frac12 \times \qty{0.182}{kg} \times (\qty{0.744}{m/s})^2 = \qty{50.4}{mJ}$, and after, $K' = \frac12 \times \qty{0.286}{kg} \times (\qty{0.480}{m/s})^2 = \qty{32.9}{mJ}$. A small change $\delta v$ changes $K$ by about $m v\,\delta v$, which gives $\qty{0.182}{kg} \times \qty{0.744}{m/s} \times \qty{0.034}{m/s} = \qty{4.6}{mJ}$ before and $\qty{0.286}{kg} \times \qty{0.480}{m/s} \times \qty{0.034}{m/s} = \qty{4.7}{mJ}$ after.

Units: kilograms times metres per second give \unit{kg m/s}, and kilograms times metres squared per second squared give joules.

Check: the momentum ranges, 0.129 to \qty{0.141}{kg m/s} and 0.127 to \qty{0.147}{kg m/s}, overlap, but the energy ranges, 45.8 to \qty{55.0}{mJ} and 28.2 to \qty{37.6}{mJ}, do not. The cars keep $32.9 / 50.4 = 0.65$ of $K$, and @sec:mom-sticky gives $m_1 / (m_1 + m_2) = 0.64$.
:::

@tbl:mom-cars-results gives both runs. When both cars move, the uncertainties of their two momenta add, as for the two readings of S14 (@sec:msr-how-sure).

| Run | | $v_1$ (m/s) | $v_2$ (m/s) | $p$ (kg m/s) | $K$ (mJ) |
| --- | --- | --- | --- | --- | --- |
| bouncy | before | 0.960 | 0 | $0.175 \pm 0.006$ | $84 \pm 6$ |
| bouncy | after | 0.384 | 0.984 | $0.172 \pm 0.010$ | $64 \pm 6$ |
| sticky | before | 0.744 | 0 | $0.135 \pm 0.006$ | $50 \pm 5$ |
| sticky | after | 0.480 | 0.480 | $0.137 \pm 0.010$ | $33 \pm 5$ |

: The velocities of the cars, their total momentum and their kinetic energy, from @tbl:mom-cars-marks. {#tbl:mom-cars-results}

::: figure fig:mom-cars-plot {fig=s15-07-lab-plot width=1}
The two cars before and after each collision, from @tbl:mom-cars-results (simulated readings). (a) The total momentum, with error bars. In each run the bars before and after overlap. (b) The kinetic energy, with error bars. In each run the energy after lies below the energy before.
:::

In the bouncy run the cars lose $\qty{84}{mJ} - \qty{64}{mJ} = \qty{20}{mJ}$, about a quarter of $K$. The ranges miss each other by only \qty{8}{mJ}, so repeat the run a few times before you trust the loss. From @eq:mom-restitution, $e = (\qty{0.984}{m/s} - \qty{0.384}{m/s}) / \qty{0.960}{m/s} = 0.625$. Three uncertain speeds make it uncertain by about 0.1, so $e = 0.6 \pm 0.1$, and the computer took 0.60.

The computer also slowed the cars by friction. In ten frames friction changes a speed by at most $\qty{0.25}{m/s^2} \times \qty{0.04167}{s} = \qty{0.010}{m/s}$. That is less than a third of the uncertainty of a speed, so the lab can leave friction out.

For the tennis ball, phyphox gave $e = 0.75$, 0.74, 0.75, 0.76 and 0.74 (simulated, with no air drag). The sum is 3.74, so the mean is 0.748, and half the range is 0.01. So $e = 0.75 \pm 0.01$, and in each bounce the ball keeps $0.75^2 = 0.56$ of its kinetic energy.

## What the lab shows

In both runs the total momentum before and after agreed within the uncertainty. Over the few hundredths of a second of the marks, friction changes the momentum by less than the readings can show. So the two cars are close to a closed system, and their momentum is conserved while the outside forces stay small.

Kinetic energy did not stay the same. The sticky cars lost about a third of it, as @sec:mom-sticky predicts for a target at rest, and the bouncy cars lost about a quarter. Neither collision is elastic in the sense of @sec:mom-elastic. The lost energy bends the plastic and the Velcro, and it ends as sound and thermal energy. On the same floor the rubber ball of the check block gives a higher $e$ than the tennis ball, so $e$ belongs to the pair of bodies that meet (@sec:mom-restitution).

::: check chk:mom-cars-lab
1. A phone films at 30 frames per second. How far does car 1 of the bouncy run move between two frames, and why does that spoil the marks of step 7?
2. In the bouncy run the total momentum went from \qty{0.175}{kg m/s} to \qty{0.172}{kg m/s}. Is momentum conserved? Give the reason.
3. You mark the dots 20 frames apart instead of 10. What happens to the uncertainty of a speed, and to the change from friction?
4. Five drops of the rubber ball gave $e = 0.86$, 0.85, 0.83, 0.86 and 0.85. Write $e$ with its uncertainty.
5. Tracker was left at 30 frames per second for the bouncy video. What speed does it give for car 1 before the touch, and does the momentum test still pass?
:::
