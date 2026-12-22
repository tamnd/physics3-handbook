---
title: The acceleration of free fall
---

Galileo's result says that all bodies in free fall have the same constant acceleration. This section gives its value, puts it into the equations of Chapter 3, and answers the question of the chapter.

## The value of g

The size of the acceleration of a body in free fall near the surface of the Earth is the **acceleration of free fall**, $g$. Its typical value is
$$ g = \const{g}. $$
The velocity of a falling body grows downward by about \qty{9.8}{m/s} in each second. The value changes a little from place to place: it is \qty{9.780}{m/s^2} at the equator and \qty{9.832}{m/s^2} at the poles [@moritz2000]. Chapter 9 gives part of the reason. In this book $g = \const{g}$ unless a problem gives another value.

The symbol $g$ stands for a size, so it is always positive. The acceleration itself points down, toward the centre of the Earth. The sign of the acceleration in an equation comes from the axis that you choose, not from $g$.

## An axis that points up

A free fall goes along a vertical line, so it is a motion on a line, as in Chapters 2 and 3. Call the axis $y$, and let it point up. Then $y$ is the vertical position, $v_y$ is the velocity along the axis, and $a_y$ is the acceleration along the axis. A positive $v_y$ means that the body moves up, and a negative $v_y$ means that it moves down. The acceleration points down, so
$$ a_y = -g . $$
This holds while the body moves up, while it moves down, and at the top. It holds for a body dropped from rest and for a body thrown. It needs only two conditions: the air does not matter, and the body stays near the surface of the Earth, so that $g$ is constant.

The acceleration is constant, so the four equations of @sec:acc-equations apply. Write $y$ for $x$, $v_y$ for $v$ and $-g$ for $a$. For a body dropped from rest, put the origin at the point where it is let go, and start the clock there. Then $v_0 = 0$, and @eq:acc-v and @eq:acc-x give
$$ v_y = -g t , $$ {#eq:ffa-drop-v}
$$ y = -\frac{1}{2} g t^2 . $$ {#eq:ffa-drop-y}
Both are negative for $t > 0$: the body is below the point of release, and it moves down. @fig:ffa-drop-graphs shows the two equations for a phone dropped from \qty{1.0}{m}. The position-time graph is a parabola that starts flat and bends down. The velocity-time graph is a straight line through the origin with the slope $-g$.

::: figure fig:ffa-drop-graphs {fig=s14-04-drop-graphs width=1}
A phone dropped from rest \qty{1.0}{m} above the floor, with the axis $y$ up and the origin at the hand. (a) The position $y$ against the time $t$, a parabola that starts flat and reaches the floor at $y = \qty{-1.0}{m}$. (b) The velocity $v_y$ against the time, a straight line through the origin with the slope $-g$.
:::

## The fall time

A body dropped from rest falls a height $h$. With the origin at the point of release and the axis $y$ up, it lands at $y = -h$. Put this into @eq:ffa-drop-y: $-h = -\frac{1}{2} g t^2$, so $t^2 = 2h/g$. The time is positive, so take the positive root:
$$ t = \sqrt{\frac{2h}{g}} . $$ {#eq:ffa-fall-time}
The fall time grows as the square root of the height. Four times the height gives twice the time, not four times. The equation holds from rest, with no air that matters. It does not hold for a body thrown up or down; @sec:ffa-throw-up treats a throw.

::: example ex:ffa-phone-time (How long a phone takes to fall 1.0 m)
A phone slips from a hand and falls $h = \qty{1.0}{m}$ to the floor, as in @fig:ffa-opening. How long does it take? The air does not matter for a phone over this height.

The phone starts from rest. Put the origin at the hand, with the axis $y$ up. The phone lands at $y = -h$, so @eq:ffa-fall-time applies:
$$ t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times \qty{1.0}{m}}{\const{g}}} = \qty{0.45}{s} . $$

Check: in @fig:ffa-drop-graphs the curve reaches $y = \qty{-1.0}{m}$ at about \qty{0.45}{s}. A person needs about \qty{0.2}{s} to start to move a hand after they see a change, and a catch needs more time than that. So a phone that falls from a table is on the floor before most hands reach it.
:::

The equations give the speed at the end of the fall too. @eq:acc-v2, with $v_0 = 0$, $a = -g$ and the displacement $\Delta y = -h$, gives $v_y^2 = 2gh$. The body moves down, so $v_y$ is negative, and its speed is
$$ |v_y| = \sqrt{2gh} . $$ {#eq:ffa-fall-speed}

::: example ex:ffa-phone-speed (The speed of the phone at the floor)
How fast does the phone of @ex:ffa-phone-time move when it reaches the floor?

The phone falls $h = \qty{1.0}{m}$. With the origin at the hand and the axis $y$ up, its displacement is $\Delta y = \qty{-1.0}{m}$. @eq:ffa-fall-speed gives
$$ |v_y| = \sqrt{2 \times \const{g} \times \qty{1.0}{m}} = \qty{4.4}{m/s} , $$
so $v_y = \qty{-4.4}{m/s}$, downward. This is about \qty{16}{km/h}.

Check: @eq:ffa-drop-v with the fall time of @ex:ffa-phone-time gives $v_y = -g t = -\const{g} \times \qty{0.4515}{s} = \qty{-4.4}{m/s}$. The line in panel (b) of @fig:ffa-drop-graphs ends at the same value.
:::

## A strobe photo of a fall

Galileo took his rule for the fall from the ramp, @sec:ffa-galileo. A strobe light can test it on a real fall. The light flashes at equal times, here every \qty{0.1}{s}, and a camera with an open shutter records the ball once at each flash. @fig:ffa-strobe-ruler shows the places that the equations give for a ball dropped from rest beside a ruler.

::: figure fig:ffa-strobe-ruler {fig=s14-04-strobe-ruler width=0.9 interactive=ffa-strobe}
The places of a ball dropped from rest, at flashes \qty{0.1}{s} apart, beside a ruler that reads the distance fallen. Computed with $g = \const{g}$, not a photo. The braces on the right give the gaps between the places; they grow by \qty{9.8}{cm} from each flash to the next.
:::

The distances fallen from the start are \qty{4.9}{cm}, \qty{19.6}{cm}, \qty{44.1}{cm}, \qty{78.5}{cm} and \qty{122.6}{cm}. They go as 1, 4, 9, 16 and 25, the squares of the times, as @eq:ffa-drop-y says. The gaps between the places are \qty{4.9}{cm}, \qty{14.7}{cm}, \qty{24.5}{cm}, \qty{34.3}{cm} and \qty{44.1}{cm}. They go as the odd numbers 1, 3, 5, 7 and 9, @fig:ffa-odd-gaps, the rule that Galileo stated for a motion from rest with a constant acceleration [@galilei1914, pp. 174-175], and that @fig:acc-galileo-strips explains with areas.

::: figure fig:ffa-odd-gaps {fig=s14-04-odd-gaps width=0.9}
The gaps of @fig:ffa-strobe-ruler. (a) The distance fallen in each interval of \qty{0.1}{s}. (b) Each gap divided by the first gap gives 1, 3, 5, 7 and 9. The dots are Galileo's odd numbers for the distances in equal times of a motion from rest with a constant acceleration [@galilei1914, pp. 174-175].
:::

The rule follows from @eq:ffa-drop-y. Let $\Delta t$ be the time between two flashes. After $n$ flashes the body has fallen $\frac{1}{2} g (n\,\Delta t)^2$, so the gap between the flash $n-1$ and the flash $n$ is
$$ \frac{1}{2} g (\Delta t)^2 \left( n^2 - (n-1)^2 \right) = \frac{1}{2} g (\Delta t)^2 \, (2n - 1) . $$ {#eq:ffa-odd-gaps}
For $n = 1, 2, 3, 4$ the factor $2n - 1$ is 1, 3, 5, 7. Two neighbouring gaps differ by $g (\Delta t)^2$, the same amount each time. With $\Delta t = \qty{0.1}{s}$ this is $\const{g} \times (\qty{0.1}{s})^2 = \qty{9.8}{cm}$, as in @fig:ffa-strobe-ruler. So a strobe photo gives $g$: measure the difference of two neighbouring gaps and divide by $(\Delta t)^2$. This holds for any time step, from rest, with a constant acceleration.

With $\Delta t = \qty{1}{s}$, a stone dropped from rest falls \qty{4.9}{m} in the first second, \qty{14.7}{m} in the second second and \qty{24.5}{m} in the third. After three seconds it has fallen \qty{44.1}{m}, and it moves at \qty{29}{m/s}, if the air still does not matter.

## The depth of a well

The fall time also works the other way: a time gives a height. Drop a stone into a well and time the splash, @fig:ffa-well. The sound of the splash needs time to come up, and the example shows how much this changes the answer.

::: figure fig:ffa-well {fig=s14-04-well width=0.9}
A stone dropped into a well, not to scale. The time that you measure, from the release to the sound of the splash, is the time of the fall plus the time of the sound on its way up the depth $h$.
:::

::: example ex:ffa-well (The depth of a well from the sound of a stone)
You drop a stone from rest at the top of a well, and you hear the splash $T = \qty{2.00}{s}$ later. What is the depth of the well? Use $c = \qty{343}{m/s}$ for the speed of sound in dry air at \qty{20}{°C} [@cramer1993], and let the air not matter for the stone.

First neglect the time of the sound, so that the fall lasts $T$. Put the origin at the top, with the axis $y$ up. @eq:ffa-drop-y gives the depth
$$ h = \frac{1}{2} g T^2 = \frac{1}{2} \times \const{g} \times (\qty{2.00}{s})^2 = \qty{19.6}{m} . $$
The sound needs about $h/c = \qty{0.057}{s}$ to come up this depth. That is small next to \qty{2.00}{s}, but not zero, so the fall is a little shorter than $T$ and the well is a little shallower.

Now include the sound. Let $t_f$ be the time of the fall. Then $h = \frac{1}{2} g t_f^2$, and the sound needs $h/c$, so
$$ T = t_f + \frac{g t_f^2}{2c} , \quad \text{or} \quad \frac{g}{2c}\, t_f^2 + t_f - T = 0 . $$
This is a quadratic equation in $t_f$, as in @ex:acc-quadratic. The quadratic formula gives two roots, and one of them is negative, a time before the release. Reject it. The positive root is
$$ t_f = \frac{c}{g} \left( \sqrt{1 + \frac{2gT}{c}} - 1 \right) = \frac{\qty{343}{m/s}}{\const{g}} \left( \sqrt{1 + \frac{2 \times \const{g} \times \qty{2.00}{s}}{\qty{343}{m/s}}} - 1 \right) = \qty{1.946}{s} . $$
The depth is
$$ h = \frac{1}{2} g t_f^2 = \frac{1}{2} \times \const{g} \times (\qty{1.946}{s})^2 = \qty{18.6}{m} . $$

Check: the sound needs $h/c = \qty{18.57}{m} / \qty{343}{m/s} = \qty{0.054}{s}$, and $\qty{1.946}{s} + \qty{0.054}{s} = \qty{2.00}{s}$. With the sound neglected, the depth comes out \qty{1.0}{m} too large, about 6 percent of the true depth.
:::

::: check chk:ffa-g
1. A ball is dropped from rest, with the axis $y$ up and the origin at the point of release. What are the signs of $y$, $v_y$ and $a_y$ during the fall?
2. A stone falls from rest for \qty{3.0}{s}. How far does it fall in the third second? Use the odd numbers.
3. One stone falls from rest from a height $h$, and a second stone from $4h$. How do their fall times compare?
:::
