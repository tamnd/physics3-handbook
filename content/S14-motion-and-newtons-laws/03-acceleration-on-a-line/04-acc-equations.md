---
title: The equations of constant acceleration
---

The slope and the area of a straight velocity-time graph give four short equations. With them you can find the velocity, the time or the displacement of an object with a constant acceleration, without a graph.

## Four equations from one graph

Take a motion on a line with a constant acceleration $a$. Start the clock at the start of the interval, as in @sec:acc-area: $v_0$ is the velocity at $t = 0$, $v$ is the velocity at the time $t$, and $\Delta x$ is the displacement from $t = 0$ to $t$. The velocity-time graph is then a straight line that starts at the height $v_0$ and has the slope $a$, as in @fig:acc-derive-v2.

::: figure fig:acc-derive-v2 {fig=s14-03-derive-v2 width=1}
The straight velocity-time graph of a constant acceleration, with no numbers. (a) The area under the line is a trapezoid, with the mean height $\frac{1}{2}(v_0 + v)$. (b) The same area cut into a rectangle of height $v_0$ and a triangle with the base $t$ and the height $v - v_0 = at$.
:::

::: derivation der:acc-constant-equations (The four equations of constant acceleration)
The slope of the line is the acceleration. Between $t = 0$ and the time $t$, the rise of the line is $v - v_0$ and its run is $t$, so $a = (v - v_0)/t$, or
$$ v = v_0 + at. $$ {#eq:acc-v}
The displacement is the area under the line. In panel (a) of @fig:acc-derive-v2 the area is a trapezoid, with the mean height $\frac{1}{2}(v_0 + v)$ and the width $t$:
$$ \Delta x = \frac{1}{2}(v_0 + v)\,t. $$ {#eq:acc-x-mean}
In panel (b) the same area is a rectangle with the height $v_0$ and the width $t$. Above it is a triangle with the base $t$ and the height $v - v_0 = at$. The sum of the two areas is $v_0 t + \frac{1}{2}\,t \cdot at$:
$$ \Delta x = v_0 t + \frac{1}{2} a t^2. $$ {#eq:acc-x}
The last equation leaves out the time. When $a \neq 0$, @eq:acc-v gives $t = (v - v_0)/a$. Put this into @eq:acc-x-mean:
$$ \Delta x = \frac{(v + v_0)(v - v_0)}{2a} = \frac{v^2 - v_0^2}{2a}. $$
Multiply both sides by $2a$ and move $v_0^2$ to the other side:
$$ v^2 = v_0^2 + 2a\,\Delta x. $$ {#eq:acc-v2}
When $a = 0$, @eq:acc-v gives $v = v_0$, and @eq:acc-v2 holds too.
:::

The four equations rest on one condition: the acceleration is constant over the whole interval. They also need the motion to stay on one line, with one positive direction for $\Delta x$, $v_0$, $v$ and $a$. And $t = 0$ must be the start of the interval. If the acceleration changes partway, as in the trip of @fig:acc-trip-slopes, use the equations for each part with its own $a$. Or use the slopes and areas of the graph. If the acceleration changes all the time, as in panel (b) of @fig:acc-constant-changing, the four equations do not apply.

## Which equation to use

Each equation holds four of the five quantities $v_0$, $v$, $a$, $t$ and $\Delta x$, and leaves out one, as @fig:acc-equation-chart shows. When you know three of the five, one equation gives a fourth, and then any equation gives the fifth. So which equation should you choose? The one that leaves out the quantity that you do not know and are not asked for.

::: figure fig:acc-equation-chart {fig=s14-03-equation-chart width=0.9}
The four equations of constant acceleration. A filled circle shows that the equation holds that quantity, and an empty circle shows the one quantity that it leaves out.
:::

Put each value in with its sign. If the object slows down while it moves in the positive direction, $a$ is negative. If it moves in the negative direction, $v_0$ or $v$ is negative too. A wrong sign does not stop the arithmetic, so check it against the motion at the end.

::: example ex:acc-quadratic (How long to cover 50 m)
A car starts from rest at a traffic light and speeds up at a constant $a = \qty{2.0}{m/s^2}$. How long does it take to cover the first $\Delta x = \qty{50}{m}$?

The car starts from rest, so $v_0 = \qty{0}{m/s}$. The time is asked for and the final velocity is not known, so use @eq:acc-x, which leaves out $v$:
$$ \Delta x = v_0 t + \frac{1}{2} a t^2 = \frac{1}{2} a t^2. $$
This is a quadratic equation in $t$. With the numbers, $\qty{50}{m} = \frac{1}{2} \times \qty{2.0}{m/s^2} \times t^2$, so $t^2 = \qty{50}{s^2}$. Its two roots are $t = \pm\sqrt{\qty{50}{s^2}}$. The negative root is a time before the start, when the car was not moving yet, so reject it:
$$ t = \sqrt{\frac{2\,\Delta x}{a}} = \qty{7.07}{s}. $$

Check: @fig:acc-parabola shows the position-time graph of this car, $x = \frac{1}{2} a t^2$ with $a = \qty{2.0}{m/s^2}$, and it reaches \qty{50}{m} a little after \qty{7}{s}. At \qty{7.07}{s} the car moves at $v = at = \qty{14.1}{m/s}$, and @eq:acc-x-mean gives $\frac{1}{2} \times \qty{14.1}{m/s} \times \qty{7.07}{s} = \qty{50}{m}$ again.
:::

## The position-time graph is a parabola

Put $x = 0$ at the start. Then $\Delta x = x$, and @eq:acc-x says $x = v_0 t + \frac{1}{2} a t^2$. The position is a quadratic function of the time, so the position-time graph of a constant acceleration is a parabola. The car of @ex:acc-quadratic has $v_0 = 0$ and $a = \qty{2.0}{m/s^2}$, so in metres and seconds $x = t^2$ and $v = 2t$.

::: figure fig:acc-parabola {fig=s14-03-parabola width=1}
The car of @ex:acc-quadratic. (a) Its velocity-time graph, a straight line. (b) Its position-time graph, a parabola, with the tangents at \qty{2}{s}, \qty{4}{s} and \qty{6}{s} dashed. The slope of each tangent is the height of the line in (a) at the same time.
:::

The two graphs of @fig:acc-parabola show the same motion. The slope of the tangent to the parabola is the velocity, as in @sec:vel-instantaneous. At \qty{2}{s}, \qty{4}{s} and \qty{6}{s} the tangent has the slope \qty{4}{m/s}, \qty{8}{m/s} and \qty{12}{m/s}, the heights of the straight line at those times. The velocity grows at a steady rate, so the tangent gets steeper at a steady rate. A straight velocity-time graph and a parabola for the position are two views of one constant acceleration.

::: example ex:acc-speed-30m (The speed after 30 m)
A cart starts from rest and rolls $\Delta x = \qty{30}{m}$ down a long, straight slope with a constant $a = \qty{3.0}{m/s^2}$. How fast does it move at the end?

The cart starts from rest, so $v_0 = \qty{0}{m/s}$. The speed is asked for and the time is not known, so use @eq:acc-v2, which leaves out $t$:
$$ v^2 = v_0^2 + 2a\,\Delta x = \qty{180}{m^2/s^2}. $$
The cart moves down the slope, in the positive direction, so take the positive root:
$$ v = \sqrt{2a\,\Delta x} = \qty{13.4}{m/s}. $$

Check: with @eq:acc-v the cart needs $t = v/a = \qty{4.47}{s}$ for this speed. Then @eq:acc-x-mean gives $\Delta x = \frac{1}{2} \times \qty{13.4}{m/s} \times \qty{4.47}{s} = \qty{30}{m}$, the length of the slope.
:::

::: check chk:acc-equations
1. You know $v_0$, $a$ and $\Delta x$ for a constant acceleration, and you want $v$. Which equation gives $v$ in one step?
2. A cart moves at \qty{2.0}{m/s} and then speeds up at a constant \qty{0.50}{m/s^2} for \qty{4.0}{s}. What is its velocity at the end?
3. The acceleration of a car gets smaller as the car speeds up. Can you find its displacement with @eq:acc-x? If not, how can you find it?
:::
