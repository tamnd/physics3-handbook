---
title: Up and down
---

A ball thrown straight up slows down, stops for an instant at the top, and falls back. Once it leaves the hand it is in free fall, @sec:ffa-galileo. So the same acceleration acts on the way up, at the top and on the way down.

## A throw in equations

Throw a ball straight up from your hand with the speed $v_0$. Put the origin at the hand, let the axis $y$ point up, and start the clock when the ball leaves the hand. Then the initial velocity is $+v_0$, and $a_y = -g$ during the whole flight, while the air does not matter. @eq:acc-v and @eq:acc-x give
$$ v_y = v_0 - g t , $$ {#eq:ffa-throw-v}
$$ y = v_0 t - \frac{1}{2} g t^2 . $$ {#eq:ffa-throw-y}
The equations hold until the ball lands or someone catches it. They do not hold while the hand still pushes the ball, because then a force other than gravity acts on it.

@fig:ffa-throw shows a ball thrown up at \qty{12}{m/s}, at equal times of \qty{0.306}{s}. In each step the velocity drops by $g \times \qty{0.306}{s} = \qty{3}{m/s}$. It goes from 12 to 9, 6, 3 and \qty{0}{m/s} on the way up, then to $-3$, $-6$, $-9$ and \qty{-12}{m/s} on the way down. The velocity arrows get shorter as the ball rises, and longer as it falls, but the acceleration arrow is the same at every point.

::: figure fig:ffa-throw {fig=s14-04-throw width=0.9 interactive=ffa-throw}
A ball thrown straight up at \qty{12}{m/s}, at equal times of \qty{0.306}{s}, with the axis $y$ up and the origin at the hand. The up and down paths are drawn side by side to keep them apart; the ball moves on one vertical line. The numbers are the velocities $v_y$ in metres per second. The thin arrows show the acceleration, the same at each point and at the top.
:::

## The top

At the top the ball stops for an instant, so $v_y = 0$ there. Put $v_y = 0$ into @eq:ffa-throw-v: the ball reaches the top at $t = v_0/g$. Is the acceleration zero there too? No: it is $g$ downward, as at every other point. If the acceleration were zero at the top, the velocity would stay zero, and the ball would hang in the air. The velocity is zero there only for an instant, and the change of the velocity goes on at the same rate.

@fig:ffa-throw-graphs shows this on the graphs. The velocity-time graph is one straight line with the slope $-g$. It crosses the time axis at the top and goes on with the same slope below it. The position-time graph is a parabola whose highest point is the top, where its tangent is flat.

::: figure fig:ffa-throw-graphs {fig=s14-04-throw-graphs width=1}
The ball of @fig:ffa-throw. (a) The position $y$ against the time, a parabola with its top at \qty{1.22}{s}. (b) The velocity $v_y$ against the time, one straight line with the slope $-g$ that crosses zero at the top. The dots are the times of @fig:ffa-throw.
:::

To find the height of the top, use @eq:acc-v2, the equation that leaves out the time. Put in $v = 0$, $a = -g$ and the displacement $\Delta y = h$ from the hand up to the top: $0 = v_0^2 - 2gh$. So the maximum height above the point of release is
$$ h = \frac{v_0^2}{2g} . $$ {#eq:ffa-max-height}
The height grows as the square of the launch speed, @fig:ffa-max-height. Twice the speed gives four times the height: a throw at \qty{12}{m/s} rises four times as high as a throw at \qty{6}{m/s}. The graph is a parabola through the origin (math3:S15, Chapter 9). The equation holds for a throw straight up with no air that matters. A throw at an angle with the same speed reaches a smaller height, as Chapter 5 shows.

::: figure fig:ffa-max-height {fig=s14-04-max-height width=0.9}
The maximum height $h$ of a ball thrown straight up, against its launch speed $v_0$, with no air. The two marked points show that twice the launch speed, \qty{12}{m/s} instead of \qty{6}{m/s}, gives four times the height.
:::

## Up and down are the same

How long does the ball stay in the air? Put $y = 0$ into @eq:ffa-throw-y: $t\,(v_0 - \frac{1}{2} g t) = 0$. One root is $t = 0$, the throw. The other root is the time when the ball is back at the hand, so the time in the air is
$$ t = \frac{2 v_0}{g} . $$ {#eq:ffa-time-in-air}
This is twice the time to the top, so the way up and the way down take the same time. Put this time into @eq:ffa-throw-v: the ball comes back with $v_y = v_0 - 2v_0 = -v_0$, the same speed as at the throw, but downward.

The same holds at every height. The parabola of panel (a) of @fig:ffa-throw-graphs is symmetric about the time of the top. So the ball passes each height twice, at equal times before and after the top, and with the same speed both times. Only the sign of $v_y$ changes. @fig:ffa-throw shows this: at the same height the arrows on the two sides have the same length. The way down is a drop from rest at the top, as in @sec:ffa-g, and the way up is that drop run backward.

::: example ex:ffa-throw-12 (A ball thrown up at 12 m/s)
You throw a ball straight up at $v_0 = \qty{12}{m/s}$ and catch it at the same height. How high does it go above your hand, and how long is it in the air? The air does not matter.

Put the origin at the hand, with the axis $y$ up, so $a_y = -g$. @eq:ffa-max-height gives the height of the top above the hand:
$$ h = \frac{v_0^2}{2g} = \frac{(\qty{12}{m/s})^2}{2 \times \const{g}} = \qty{7.3}{m} . $$
@eq:ffa-time-in-air gives the time in the air:
$$ t = \frac{2 v_0}{g} = \frac{2 \times \qty{12}{m/s}}{\const{g}} = \qty{2.4}{s} . $$

Check: the time to the top is $v_0/g = \qty{1.22}{s}$, half the time in the air. @eq:ffa-throw-y at that time gives $y = \qty{12}{m/s} \times \qty{1.223}{s} - \frac{1}{2} \times \const{g} \times (\qty{1.223}{s})^2 = \qty{7.3}{m}$, the same height. The top of the parabola in @fig:ffa-throw-graphs is at \qty{7.3}{m} and \qty{1.2}{s}.
:::

A throw of \qty{12}{m/s} is a hard throw, and the ball rises higher than a house of two floors. The time in the air grows in step with the launch speed, but the height grows with its square. So a juggler who wants twice the time between a throw and its catch must throw twice as fast. The balls then rise four times as high.

::: check chk:ffa-throw-up
1. A ball is thrown straight up. With the axis $y$ up, give the signs of $v_y$ and $a_y$ on the way up, at the top, and on the way down.
2. A ball thrown up reaches \qty{5.0}{m}. With what speed would it have to be thrown to reach \qty{20}{m}?
3. A ball is thrown up at \qty{8.0}{m/s} and caught at the same height. What is its velocity when it is caught?
:::
