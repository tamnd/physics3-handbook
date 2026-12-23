---
title: Launches at an angle
---

A goalkeeper kicks the ball far up the field. A flat kick hits the ground soon, and a steep kick comes down near the goal. Somewhere between the two lies the longest kick. In S14 a ball was launched horizontally (@sec:tdm-horizontal-launch). Here a ball leaves level ground at an angle, and we find how long it flies, how high it rises and how far it goes. As in S14, we leave out the air until the last part of the section.

## The two components of the launch velocity

The **launch angle** $\theta$ is the angle between the launch velocity and the level ground. A ball rolled along the ground has $\theta = 0$, and a ball thrown straight up has $\theta = 90^\circ$. The launch velocity is a vector, so it splits into components in the same way as a force (@sec:fan-components). With the axis $x$ across and the axis $y$ up, @fig:fan-launch-parts,

$$ v_{0x} = v_0 \cos\theta , \qquad v_{0y} = v_0 \sin\theta . $$ {#eq:fan-launch-parts}

::: figure fig:fan-launch-parts {fig=s15-01-launch-parts width=0.9}
A ball leaves level ground at the speed $v_0$ and the launch angle $\theta$. The dashed arrows are the two components of the launch velocity, $v_{0x}$ across and $v_{0y}$ up. The ball has one velocity: the two components replace it in a calculation, and they do not act in addition to it.
:::

The two motions are independent (@sec:tdm-independent). Across, nothing pushes on the ball, so its horizontal velocity stays $v_{0x}$ for the whole flight. Up and down, the ball moves like a ball thrown straight up at $v_{0y}$ (@sec:ffa-throw-up). We put the origin at the launch point. Then @eq:tdm-x across and @eq:acc-x up, with $a = -g$, give

$$ x = v_0 \cos\theta \, t , \qquad y = v_0 \sin\theta \, t - \frac{1}{2} g t^2 . $$ {#eq:fan-launch-xy}

## The time of flight and the greatest height

How long does the ball stay in the air? The **time of flight** is the time from the launch to the landing. On level ground the ball lands when $y$ is zero again. Then $t\,(v_0 \sin\theta - \frac{1}{2} g t) = 0$, so either $t = 0$, the moment of the launch, or

$$ t = \frac{2 v_0 \sin\theta}{g} = \frac{2 v_{0y}}{g} . $$ {#eq:fan-flight-time}

The vertical velocity is $v_y = v_{0y} - g t$, so it is zero at half the time of flight. At that moment the ball is at its greatest height $H$. With $v_y = 0$ and $a = -g$, @eq:acc-v2 gives $0 = v_{0y}^2 - 2 g H$, so

$$ H = \frac{v_{0y}^2}{2g} = \frac{v_0^2 \sin^2\theta}{2g} . $$ {#eq:fan-height}

At the top the vertical velocity is zero, but the horizontal velocity is still $v_{0x}$. So the ball has its lowest speed there, not zero speed. Both results use only the vertical component of the launch velocity. The horizontal motion does not change how long the ball flies or how high it rises.

## The range

The range is the horizontal distance from the launch point to the landing point, as in @sec:tdm-horizontal-launch. On level ground the ball lands at the height of its launch point, and the range follows from the time of flight.

::: derivation der:fan-range (The range of a launch on level ground)
A ball leaves a point on level ground at the speed $v_0 > 0$ and the launch angle $\theta$, with $0 < \theta < 90^\circ$. The air does not matter, and $g > 0$. By @eq:fan-launch-xy,
$$ x = v_0 \cos\theta \, t , \qquad y = v_0 \sin\theta \, t - \frac{1}{2} g t^2 . $$
The ball lands when $y = 0$ with $t > 0$, that is at $t = 2 v_0 \sin\theta / g$, by @eq:fan-flight-time. At this time $x = R$:
$$ R = v_0 \cos\theta \cdot \frac{2 v_0 \sin\theta}{g} = \frac{v_0^2 \cdot 2 \sin\theta \cos\theta}{g} . $$
For every angle, $2 \sin\theta \cos\theta = \sin 2\theta$ (math3:S19, Chapter 10). So
$$ R = \frac{v_0^2 \sin 2\theta}{g} . $$ {#eq:fan-range}
:::

The rule holds only under four conditions. The ground is level, the ball lands at the height of its launch, the air is left out, and $\theta$ lies between 0 and \qty{90}{°}. The range grows as $v_0^2$, so twice the launch speed gives four times the range. At a fixed speed, the range depends on the angle only through $\sin 2\theta$.

::: example ex:fan-kick (A kick at 30 degrees)
A ball is kicked from level ground at \qty{20}{m/s} and \qty{30}{°} above the ground, @fig:fan-ex-kick. (a) Find its time of flight, its greatest height and its range, without air. (b) Find the other launch angle that gives the same range at the same speed.

Inputs: $v_0 = \qty{20}{m/s}$; $\theta = \qty{30}{°}$; $g = \const{g}$.

Estimate: with $g$ about \qty{10}{m/s^2}, the vertical component is half of \qty{20}{m/s}. So the ball rises for about \qty{1}{s} and flies for about \qty{2}{s}. In that time it moves across a little less than $2 \times \qty{20}{m}$, about \qty{35}{m}.

*The components:* by @eq:fan-launch-parts,
$$ v_{0x} = v_0 \cos\theta = \qty{17.32}{m/s} , $$
$$ v_{0y} = v_0 \sin\theta = \qty{10.00}{m/s} . $$
*The time of flight:* by @eq:fan-flight-time,
$$ t = \frac{2 v_{0y}}{g} = \qty{2.039}{s} \approx \qty{2.04}{s} . $$
*The greatest height:* by @eq:fan-height, at half this time,
$$ H = \frac{v_{0y}^2}{2g} = \qty{5.097}{m} \approx \qty{5.10}{m} . $$
*The range:* by @eq:fan-range,
$$ R = \frac{v_0^2 \sin 2\theta}{g} = \qty{35.31}{m} \approx \qty{35.3}{m} . $$
The ball moves across at $v_{0x}$ for the whole flight, so $R = v_{0x} t = \qty{35.3}{m}$ as well.

(b) The range depends only on $\sin 2\theta = \sin 60^\circ$. The angle $180^\circ - 60^\circ = 120^\circ$ has the same sine, so $2\theta = 120^\circ$ gives the same range, at the launch angle \qty{60}{°}. At \qty{60}{°} the ball flies for \qty{3.53}{s} and rises \qty{15.3}{m}, three times as high, but it lands at the same point.

Units: $(\mathrm{m/s})^2 / (\mathrm{m/s^2}) = \mathrm{m}$ for $H$ and $R$, and $(\mathrm{m/s}) / (\mathrm{m/s^2}) = \mathrm{s}$ for $t$.

Check: as $\theta$ goes to 0, all three results go to 0, since a ball rolled along the ground does not fly. A ball kicked straight up would rise $v_0^2/(2g) = \qty{20.4}{m}$. At \qty{30}{°} the height is $\sin^2 30^\circ = 0.25$ of this, \qty{5.10}{m}.
:::

::: figure fig:fan-ex-kick {fig=s15-01-ex-kick width=1}
The kick of @ex:fan-kick at \qty{20}{m/s} and \qty{30}{°}, without air, to scale. The dashed lines mark the greatest height $H$ at half the time of flight, and the range $R$. Look at the arrow at the top: there the velocity is horizontal, not zero.
:::

## Which angle goes furthest?

Keep the speed fixed and change only the angle. @fig:fan-paths shows five paths at \qty{20}{m/s}. A low path moves across fast but comes down soon. A high path stays up long but moves across slowly. The range is largest between the two, at \qty{45}{°}, where $\sin 2\theta = \sin 90^\circ = 1$. There $R = v_0^2/g$, which is \qty{40.8}{m} at \qty{20}{m/s}.

::: figure fig:fan-paths {fig=s15-01-paths width=1 interactive=fan-launch}
Paths of a ball launched from level ground at \qty{20}{m/s} at five launch angles, without air. Look at the pairs \qty{15}{°} and \qty{75}{°}, and \qty{30}{°} and \qty{60}{°}: the two paths of each pair land at one point. The path at \qty{45}{°} goes furthest.
:::

Two angles that add to \qty{90}{°} give the same range. For the angles $\theta$ and $90^\circ - \theta$, the doubled angles are $2\theta$ and $180^\circ - 2\theta$, and these have the same sine (math3:S19, Chapter 10). So \qty{15}{°} and \qty{75}{°} both land \qty{20.4}{m} away, and \qty{30}{°} and \qty{60}{°} both land \qty{35.3}{m} away. The steeper path of each pair stays longer in the air and rises higher. In the moving version of @fig:fan-paths, a slider sets the launch angle, and the time of flight, the height and the range change with it.

## Galileo's table

Where does the rule for \qty{45}{°} come from? Galileo showed it in 1638, from the geometry of the parabola. In the Fourth Day of his *Two New Sciences*, he shows that one launch speed gives its largest range at \qty{45}{°} [@galilei1914, p. 275]. On the next page Sagredo says that gunners already knew this from practice. Salviati adds that angles equally above and below \qty{45}{°} give equal ranges [@galilei1914, p. 276].

Galileo then computed the range for each whole degree, with a table of tangents, and printed the results as a table [@galilei1914, pp. 282-285]. He set the largest range, at \qty{45}{°}, to 10000. Each row gives two angles that add to \qty{90}{°}, as \qty{50}{°} and \qty{40}{°}, with one number for both. Each number is for half of the path, from the launch to the top, so the whole range is twice it. The numbers are proportional to the range, so in our terms each should be $10000 \sin 2\theta$.

::: figure fig:fan-galileo {fig=s15-01-galileo width=1}
(a) The numbers of Galileo's table of 1638 against the launch angle (dots), with the curve $10000 \sin 2\theta$. (b) Each number of the table minus $10000 \sin 2\theta$, rounded to a whole number. Look at the scale of (b): no difference is larger than 3 parts in 10000.
:::

@fig:fan-galileo compares the two. Of the 45 numbers, 28 agree exactly with $10000 \sin 2\theta$ rounded to a whole number, and none differs by more than 3. The largest difference as a fraction is 0.12 %, at \qty{3}{°} and \qty{87}{°}. The data set `galileo-1638-range-table` holds the table, with the pages of the book. Galileo did not measure these numbers. He computed them from his theory, so the table shows that his geometry and our trigonometry give the same rule. It is not a test against real shots, where the air matters.

## Real throws

Why do athletes throw at less than \qty{45}{°}? The rule leaves out two things, and both favour a lower angle. The first is the air (@sec:drg-air-pushes). Drag takes away horizontal speed for the whole flight, so a long, high flight loses the most. A lower path spends less time in the air and keeps more of its horizontal speed.

::: figure fig:fan-drag {fig=s15-01-drag width=0.9}
A sketch, not a measurement: the shape of a path with drag (solid) beside the path of the same launch without air (dashed). Look at the path with drag: it is lower and shorter, and it comes down more steeply than it went up.
:::

@fig:fan-drag sketches what drag does to a path. M1 Mechanics, Chapter 2, solves the motion with drag step by step, and finds that the best angle falls as the drag grows. For a golf ball thrown at \qty{20}{m/s} the best angle is about \qty{43}{°}, and for a table tennis ball it is about \qty{35}{°}.

The second thing is the height of the launch. A shot leaves the hand about \qty{2}{m} above the ground, so it falls further than it rose. It stays longer in the air, and a flatter path gains, because its larger horizontal speed works for this extra time. The table gives the ranges of a shot launched \qty{2.0}{m} above level ground at \qty{14}{m/s}, without air. Each range comes from solving $y = -\qty{2.0}{m}$ in @eq:fan-launch-xy for $t$.

| launch angle | \qty{35}{°} | \qty{40}{°} | \qty{42}{°} | \qty{45}{°} | \qty{50}{°} |
| --- | --- | --- | --- | --- | --- |
| range (m) | 21.3 | 21.8 | 21.9 | 21.8 | 21.2 |

The best angle is near \qty{42}{°}, below \qty{45}{°}, but the range changes little near the best angle. A shot put a few degrees too high or too low loses only a few centimetres. The flat top of the curve in @fig:fan-galileo shows the same thing for a launch from the ground.

::: check chk:fan-launch-angle
1. A ball is launched at \qty{10}{m/s} and \qty{30}{°} above level ground. Find $v_{0x}$ and $v_{0y}$.
2. Find the time of flight and the range of the ball of question 1, without air.
3. A ball is launched at \qty{20}{°}. Which other launch angle gives the same range at the same speed?
4. What is the velocity of a ball at the top of its path, if it was launched at $v_0$ and $\theta$?
5. Give two reasons why a real throw often goes furthest at less than \qty{45}{°}.
:::
