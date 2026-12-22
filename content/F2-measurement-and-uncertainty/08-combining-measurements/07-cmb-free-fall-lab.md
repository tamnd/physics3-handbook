---
title: "Lab: a falling ball and a pendulum"
---

A ball dropped from a table hits the floor in less than half a second. A phone can time that fall by its sound: a tap starts the clock and the landing stops it (@fig:cmb-lab-setup). From the height and the time you get $g$, by a method that shares almost nothing with the pendulum of Chapter 5. So the two results test each other. If they agree, you combine them; if not, something is wrong, and this lab shows how to find it.

::: figure fig:cmb-lab-setup {fig=f2-08-lab-setup width=1}
The set-up of the lab. (a) A ruler lies on a table with one end over the edge, and a ball rests on that end. A flick of a finger on the ruler knocks it away, and the ball falls the height $H$ to the floor. (b) The phone lies on the table near the ruler and listens with its microphone. The tap of the finger is next to it; the sound of the landing has to travel about 1 m up from the floor. (c) The tape reads $H$ from the floor to the bottom of the ball.
:::

The ball starts at rest and falls with constant acceleration, so $H = g t^2/2$, and
$$ g = \frac{2H}{t^2} . $$ {#eq:cmb-free-fall}
The time enters squared, so its relative uncertainty counts twice. At $H = 1$ m the fall takes about 0.45 s, and an error of 1 ms in $t$ moves $g$ by about 0.4 percent.

::: lab lab:cmb-free-fall (The free fall of a ball, timed by its sound) {kind=home kit=phone}
*Goal.* Measure $g$ from the time of fall of a ball through $H = \qty{1.000}{m}$, with its uncertainty. Test its compatibility with your pendulum of Chapter 5, and combine the two if the test passes.

*Kit.* A phone with the phyphox app and its acoustic stopwatch [@phyphox-acoustic-stopwatch; @staacks2018]. A steel ball or a marble. A rigid ruler of 30 cm. A steel tape. A table and a hard floor.

*Steps.*

1. Put the table on a hard floor. Lay the ruler on the table with a few centimetres over the edge, and rest the ball on that end.
2. Stack books under the ruler, or choose a higher table, until the bottom of the ball is $\qty{1.000}{m}$ above the floor. Read $H$ with the steel tape from the floor to the bottom of the ball.
3. Start the acoustic stopwatch, and set its threshold so that the tap starts it and room noise does not.
4. Flick the ruler sideways, hard and fast, so that it leaves the ball in the air. The stopwatch stops when the ball lands. Note the time to the nearest millisecond.
5. Repeat for ten drops. Discard a drop if the ball touched the ruler as it fell.
6. Find $\bar{t}$, $s$ and $s/\sqrt{10}$. Find $u(H)$ from the tape, the reading of each end, and how well you can judge the bottom of the ball.
7. Find $g$ by @eq:cmb-free-fall and its $u$ by the law of propagation. Then test it against your pendulum.

::: safety
Clear the floor where the ball lands, and pick up the ball after each drop; a ball on the floor can make someone slip. Keep your feet and the phone out of the path of the fall. Do not stand on the table or a chair. Keep small balls and marbles away from small children, who can swallow them.
:::
:::

## The analysis

*Simulated readings.* The readings of this section are simulated readings, not a measurement. They were made for $g = \qty{9.8100}{m/s^2}$ and $H = \qty{1.0000}{m}$, with a scatter of 2 ms in each time, and the late sound of the landing described below. The ten times, in s:

| Drop | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $t$ | 0.450 | 0.453 | 0.454 | 0.457 | 0.456 | 0.455 | 0.454 | 0.456 | 0.454 | 0.454 |

Their mean is $\bar{t} = \qty{0.4543}{s}$, with $s = \qty{1.9465}{ms}$ and $u(\bar{t}) = s/\sqrt{10} = \qty{0.61554}{ms}$. The height is $H = \qty{1.000}{m}$. Its budget has three terms. The class of the tape gives $u = \qty{0.28868}{mm}$. The two ends, each read to the nearest millimetre, give $\sqrt{2} \times 0.5/\sqrt{3}\ \mathrm{mm} = \qty{0.40825}{mm}$. The bottom of the ball, judged against the tape to within $\pm 2$ mm, gives $2/\sqrt{3}\ \mathrm{mm} = \qty{1.1547}{mm}$. Together, $u(H) = \qty{1.2583}{mm}$.

Then $g = 2 \times 1.000/0.4543^2 = \qty{9.690463}{m/s^2}$. The sensitivities are $\partial g/\partial H = 2/\bar{t}^2 = \qty{9.690463}{s^{-2}}$ and $\partial g/\partial t = -4H/\bar{t}^3 = \qty{-42.6611}{m/s^3}$. The budget:

| Input | $u(x_i)$ | Contribution to $u(g)$, m/s² |
| --- | --- | --- |
| $H$ | 1.2583 mm | 0.012194 |
| $\bar{t}$ | 0.61554 ms | 0.026260 |
| Combined | | 0.028953 |

So $g = \qty{9.690}{m/s^2}$ with $u = \qty{0.029}{m/s^2}$. The time dominates, as the square of $t$ promised. @fig:cmb-lab-results shows the readings and the result.

::: figure fig:cmb-lab-results {fig=f2-08-lab-results width=1}
The simulated readings and the result of the lab. (a) The ten times of fall as dots, in ms, about their mean of 454.3 ms. (b) The two contributions to $u(g)$ as bars: the height 0.0122 and the time 0.0263, in m/s². (c) The falling ball, $9.6905 \pm 0.0290$, beside the phone pendulum, $9.8085 \pm 0.0193$, in m/s². The two bars do not come near each other.
:::

## The test fails

The pendulum of Chapter 5, with the covariance of Chapter 7, gives $\qty{9.808494}{m/s^2}$ with $u = \qty{0.019301}{m/s^2}$. @ex:cmb-difference tested the pair, with the tape they share, and found $\zeta = -3.45$. The two results are not compatible.

First, what not to do. The weighted mean of the two would be $\qty{9.7722}{m/s^2}$ with $u = \qty{0.0161}{m/s^2}$, and its Birge ratio is 3.39, which for two results equals $\lvert \zeta \rvert$. That mean lies $\qty{0.0363}{m/s^2}$ below the pendulum and $\qty{0.0817}{m/s^2}$ above the ball, 2.3 and 5.1 times its own $u$, so it agrees with neither. A condition of the weighted mean fails, so the mean is not a result (@sec:cmb-consistency).

So look for a cause. The ball reads low, so its $t$ is long, or its $H$ is short. To explain the gap, $H$ would have to be short by 12.2 mm, nearly ten times $u(H)$. The time is the suspect, and the place of the phone gives it away. The tap is next to the phone, so its sound arrives at once. The sound of the landing has to climb about 1 m from the floor. At $\qty{343}{m/s}$, near 20 °C, that takes $\qty{2.9155}{ms}$. Every time is long by that much, and the mean of ten does not remove it, because it is the same in every drop. A delay of 2.9 ms in 454 ms makes $g$ low by about 1.3 percent, or $\qty{0.1256}{m/s^2}$, close to the gap of $\qty{0.118}{m/s^2}$.

This is a systematic error. It shifts every reading the same way, so no repeat reveals it. Its correction needs its own uncertainty, from the speed of sound and the path. Chapter 12 makes that correction and finishes the budget; @exr:cmb-lab-result makes a first correction. The lesson for now is in the order of the steps: test, then look for a cause, and only then combine.

::: check chk:cmb-lab
1. Which input dominates $u(g)$ of the falling ball, and why does it count twice?
2. Why does the mean of ten drops not remove the delay of the sound?
3. Where would you put the phone to make the two sounds travel the same distance?
:::
