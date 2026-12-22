---
title: Measuring the bounce
---

Every ball game fixes how well its ball may bounce. The rules do not use the word restitution. They give a drop test: drop the ball from a fixed height onto a fixed surface, and the bounce must reach a height inside a band. In this section we turn these tests into values of the coefficient of restitution $e$ of M1, we find the uncertainty of $e$ from a measured height, and we see that the air changes the result for a light ball.

## The drop tests of four sports

M1 defined $e$ as the ratio of the speeds of separation and approach. For a ball that falls onto a fixed floor, with no air, the speed at the floor is $\sqrt{2gh_0}$ and the rise after the bounce is $h_1 = e^2 h_0$, so $e = \sqrt{h_1/h_0}$ by @eq:e-from-heights. The table gives the drop tests of four sports and the range of $e$ that each test allows by this rule.

| Ball | Drop height | Surface | Allowed rebound | Range of $e$ | Source |
| --- | --- | --- | --- | --- | --- |
| tennis | 254 cm | concrete | 134.62 to 147.32 cm | 0.728 to 0.762 | [@itf2024] |
| table tennis | 305 mm | steel block | 240 to 260 mm | 0.887 to 0.923 | [@ittf2014t3] |
| basketball | 1800 mm | playing floor | 1035 to 1085 mm | 0.758 to 0.776 | [@fiba2024] |
| squash, 23 °C | 254 cm | not given | at least 12 % | at least 0.346 | [@wsf2021squashball] |
| squash, 45 °C | 254 cm | not given | 25 to 30 % | 0.500 to 0.548 | [@wsf2021squashball] |

The squash rule is for the ball with two yellow dots, the ball of the top players, and it gives the rebound as a percentage of the drop height. Each height in the table is measured from the floor to the bottom of the ball. @fig:bnc-ball-rules draws the ranges on one axis.

::: figure fig:bnc-ball-rules {fig=b1-03-ball-rules width=0.9}
The range of the coefficient of restitution $e$ that the drop test of each sport allows, from @eq:e-from-heights with no air. The squash ball at \qty{23}{°C} has only a lower limit, drawn as an arrow. The same squash ball at \qty{45}{°C} must lie in a band well above it.
:::

Three things in the table need a comment.

First, $e$ is not a property of the ball by itself. It belongs to the pair of the ball and the surface. A tennis ball on concrete keeps more of its energy than the same ball on a soft court, because the court also deforms and does not give all of its energy back. For this reason each rule names its surface. A ping-pong ball is tested on a block of steel, which hardly deforms, so the test measures the ball.

Second, the fraction of the kinetic energy that a ball keeps is $e^2 = h_1/h_0$, the ratio of the heights. A ping-pong ball that passes the test keeps $79$ to $85$ percent of its energy at a bounce. A tennis ball keeps $53$ to $58$ percent. A cold squash ball may keep as little as $12$ percent, and the rule asks for nothing more. Where the rest goes is the subject of @sec:bnc-where-energy-goes.

Third, the squash rule has two temperatures, and the warm ball must bounce about twice as high as the cold one. No other ball in the table has a rule of this kind. A squash ball is made to be slow when it is cold, and players warm it up by hitting it before a game. @sec:bnc-where-energy-goes explains why its temperature matters so much.

## The uncertainty of e from two heights

In a drop test you read two heights, $h_0$ and $h_1$, and each has an uncertainty. The drop height is set with a ruler and is known well. The top of the bounce lasts only a moment, and a video frame or the eye finds it with a larger error. If the two readings have independent errors $\sigma_0$ and $\sigma_1$, the rule for a product of powers in M1 gives for $e = (h_1/h_0)^{1/2}$
<!-- phb:allow U003 sigma_e is the uncertainty of the pure number e; sigma_0 and sigma_1 are lengths divided by lengths -->
$$ \frac{\sigma_e}{e} = \frac12\,\sqrt{\left(\frac{\sigma_1}{h_1}\right)^2 + \left(\frac{\sigma_0}{h_0}\right)^2} . $$ {#eq:bnc-e-heights-unc}

The factor $\frac12$ comes from the square root: a relative error of $2$ percent in the ratio of the heights gives $1$ percent in $e$. A tape measure that reads $1$ percent long makes both heights $1$ percent too large, and the error cancels in the ratio. Such a scale error is common to both readings, so it does not enter @eq:bnc-e-heights-unc. Only the errors of reading each height do, and these are independent.

## The air in the drop test

@eq:e-from-heights neglects the air. For a small, heavy ball this costs little, but a ping-pong ball is light and large. Its terminal speed is only $v_t = \qty{8.38}{m/s}$ (@sec:kck-flight-without-air), so on the way down it reaches the floor slower than $\sqrt{2gh_0}$, and on the way up it stops lower than $v^2/(2g)$. Both effects make the bounce look worse than it is.

::: derivation der:bnc-drag-drop (The fall and the rise with drag)
Take the drag of @eq:kck-drag-length, with $v_t^2 = g L_\mathrm{D}$ by @eq:kck-drag-length-vt. On the way down the drag acts up and the weight acts down, so $\mathrm{d}v/\mathrm{d}t = g(1 - v^2/v_t^2)$, with $v$ the speed downward. Write $\mathrm{d}v/\mathrm{d}t = v\,\mathrm{d}v/\mathrm{d}y$, with $y$ the distance fallen, and integrate from rest at $y = 0$ to the speed $v$ at $y = h_0$. The ball reaches the floor at the speed
$$ v^2 = v_t^2\left(1 - \mathrm{e}^{-2gh_0/v_t^2}\right) . $$ {#eq:bnc-fall-drag}
On the way up both forces act down, so $\mathrm{d}v/\mathrm{d}t = -g(1 + v^2/v_t^2)$. Integrate in the same way from the speed $v'$ at the floor to the speed $0$ at the top. The ball rises to
$$ h_1 = \frac{v_t^2}{2g}\,\ln\!\left(1 + \frac{v'^2}{v_t^2}\right) . $$ {#eq:bnc-rise-drag}
For speeds far below $v_t$, the exponential and the logarithm are close to their first terms, and the two results become $v^2 = 2gh_0$ and $h_1 = v'^2/(2g)$, the motion with no air.
:::

The bounce turns the speed $v$ into $v' = ev$. To find $e$ from a test with drag, find $v$ from $h_0$ by @eq:bnc-fall-drag, solve @eq:bnc-rise-drag for the speed $v'$ that gives the measured $h_1$, and take the ratio $v'/v$.

::: example ex:bnc-pingpong-test (The drop test of a ping-pong ball)
A ping-pong ball is dropped from $h_0 = (305 \pm 1)\ \mathrm{mm}$ onto a steel block, and a video gives the top of its bounce at $h_1 = (250 \pm 3)\ \mathrm{mm}$. (a) Find $e$ with no air and its uncertainty. (b) Find $e$ with the drag of a ball of terminal speed $v_t = \qty{8.38}{m/s}$. Is the change larger than the uncertainty?

*Estimate.* The ratio of the heights is about $0.82$, so $e$ is about $0.9$. The ball reaches only about $\qty{2.4}{m/s}$, near a third of $v_t$. The drag force then is about $(2.4/8.38)^2 = 0.08$ of the weight, which is not small; we expect a change of some percent in $e$.

*Solution.* (a) By @eq:e-from-heights, $e = \sqrt{250/305} = 0.9054$. The relative errors of the heights are $3/250 = 0.0120$ and $1/305 = 0.0033$, so by @eq:bnc-e-heights-unc
$$ \frac{\sigma_e}{e} = \frac12\sqrt{0.0120^2 + 0.0033^2} = 0.0062 , \qquad e = 0.905 \pm 0.006 . $$
(b) Here $v_t^2 = \qty{70.22}{m^2/s^2}$ and $2gh_0/v_t^2 = 0.0852$. By @eq:bnc-fall-drag the ball reaches the block at
$$ v = \qty{8.38}{m/s} \times \sqrt{1 - \mathrm{e}^{-0.0852}} = \qty{2.395}{m/s} , $$
a little less than $\sqrt{2gh_0} = \qty{2.446}{m/s}$. Solve @eq:bnc-rise-drag for $v'$: $v' = v_t\sqrt{\mathrm{e}^{2gh_1/v_t^2} - 1}$. With $2gh_1/v_t^2 = 0.0698$ this gives $v' = \qty{2.254}{m/s}$, more than the $\qty{2.215}{m/s}$ that would reach $\qty{250}{mm}$ with no air. Then
$$ e = \frac{v'}{v} = \frac{\qty{2.254}{m/s}}{\qty{2.395}{m/s}} = 0.941 . $$
The drag raises $e$ by $0.036$, six times the uncertainty of part (a).

*Check.* With $e = 0.941$ and no drag on the way up, the ball would rise to $v'^2/(2g) = \qty{259}{mm}$. The drag on the way up takes $\qty{9}{mm}$ of this, and the drag on the way down takes the rest of the difference from $\qty{305}{mm} \times 0.941^2 = \qty{270}{mm}$.
:::

So the ITTF band of $240$ to $\qty{260}{mm}$ means $e$ from $0.921$ to $0.960$ on steel, not $0.887$ to $0.923$. @fig:bnc-drag-test shows the height of the bounce against $e$ with and without the air. A basketball dropped from $\qty{1.8}{m}$ has a value of $2gh_0/v_t^2$ close to that of the ping-pong ball, so its drop test needs the same care. A tennis ball reaches a higher speed, but its terminal speed is higher too; the exercises ask you to check how much the air changes its $e$.

::: figure fig:bnc-drag-test {fig=b1-03-drag-test width=0.8}
The height of the bounce of a ping-pong ball dropped from $\qty{305}{mm}$, against $e$, with no air and with the drag of a ball of terminal speed $\qty{8.38}{m/s}$. The shaded band is the range of $240$ to $\qty{260}{mm}$ that the rules allow. The dashed lines show that a bounce to $\qty{250}{mm}$ means $e = 0.905$ with no air and $e = 0.941$ with the drag.
:::

## Heights or times

M1 measured $e$ in another way, from the times between the clicks of the bounces (@lab:bounce-restitution). The two methods do not measure the same thing. The drop test gives one value of $e$, at the speed of the first impact. The clicks give a value at each bounce, at a lower speed each time, and so they show how $e$ changes with the speed of impact. For a light ball the click times have an error from the air too, because @eq:e-from-intervals assumes flights with no drag; the error is smaller at the later, slower bounces.

The two methods have different errors. A height read from a video has an error of some millimetres, and this is a large part of a small bounce. A click time from a phone has an error of about $\qty{1}{ms}$, and the intervals of the first bounces are some tenths of a second. For a ball that bounces many times, the clicks give the more precise $e$. For a ball that hardly bounces, such as a cold squash ball, the intervals become short at once, and the clicks and the heights both need care. The lab of @sec:bnc-sound-lab uses the clicks.

::: check chk:bnc-measuring-e
1. A basketball dropped from $\qty{1800}{mm}$ bounces to $\qty{1060}{mm}$. Neglect the air. What is $e$, and what fraction of its kinetic energy does it keep?
2. The heights of a drop test are read with relative errors of $2$ percent for $h_1$ and $0.5$ percent for $h_0$. What is the relative error of $e$?
3. Does the drag of the air make $\sqrt{h_1/h_0}$ larger or smaller than the true $e$? Why?
:::
