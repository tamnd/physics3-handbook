---
title: Acceleration
---

A car waits at a red light, and a moment later it moves. Bolt's velocity grew fast in the first \qty{2}{s} and then stayed near \qty{12}{m/s}. The falling ball of @sec:velocity has the velocity $v = g t$, so it falls at \qty{0.98}{m/s} after \qty{0.1}{s} and at \qty{1.96}{m/s} after \qty{0.2}{s}. In each case the velocity changes, but not equally fast. For the ball it grows by \qty{9.81}{m/s} in each second. This rate of change is the third quantity of motion, after the position and the velocity.

## Average acceleration and acceleration {#sec:rate-of-change-of-velocity}

To find how fast a position changes, we divided its change by the time. We now do the same with the velocity.

::: definition def:average-acceleration (Average acceleration)
A particle has the velocity $v_1$ at the time $t_1$ and the velocity $v_2$ at a later time $t_2$. Its average acceleration over the interval is
$$ \bar a = \frac{\Delta v}{\Delta t} = \frac{v_2 - v_1}{t_2 - t_1}. $$ {#eq:average-acceleration}
The SI unit is the metre per second per second, $(\mathrm{m/s})/\mathrm{s} = \mathrm{m/s^2}$.
:::

Try it on a car that goes from rest to \qty{100}{km/h} in \qty{8.0}{s}. Here $\Delta v = \qty{100}{km/h} = \qty{27.8}{m/s}$, and the [average acceleration]{.idx} is $\qty{27.8}{m/s} / \qty{8.0}{s} = \qty{3.5}{m/s^2}$. So in each second of the run the velocity grows by \qty{3.5}{m/s} on average, and the unit says the same: metres per second, per second.

The driver may press the pedal harder at one moment than at another, and the average does not show it. For the value at one instant we take the limit, as we did for the velocity.

::: definition def:acceleration (Acceleration)
The **acceleration** of a particle at the time $t$ is the derivative of its velocity with respect to the time:
$$ a(t) = \lim_{\Delta t \to 0} \frac{v(t + \Delta t) - v(t)}{\Delta t} = \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{\mathrm{d}^2 x}{\mathrm{d}t^2}. $$ {#eq:acceleration}
Its SI unit is $\mathrm{m/s^2}$.
:::

So the acceleration is the slope of the tangent to the $v$-$t$ graph, and it is the second derivative of the position. For the falling ball $v = g t$, which gives $a = g = \qty{9.81}{m/s^2}$ at each instant. Its acceleration is constant.

A list of positions already contains the acceleration. Look again at the gaps in @fig:opening-strobe. Let $d_{n-1}$, $d_n$ and $d_{n+1}$ be three neighbouring positions, a time step $\Delta t$ apart. The two gaps are $d_n - d_{n-1}$ and $d_{n+1} - d_n$. Divide each gap by $\Delta t$, and you have two average velocities. Divide the change of these velocities by $\Delta t$ again, and you have an average acceleration:
$$ a \approx \frac{(d_{n+1} - d_n) - (d_n - d_{n-1})}{\Delta t^2} = \frac{d_{n+1} - 2 d_n + d_{n-1}}{\Delta t^2}. $$ {#eq:second-difference}
For the rule $d = \tfrac12 g t^2$ this [second difference]{.idx} is exactly $g$, for each $n$ and each $\Delta t$ (@chk:acceleration asks you to show it). So each gap is longer than the gap before it by $g\,\Delta t^2 = \const{g} \times (\qty{0.05}{s})^2 = \qty{2.45}{cm}$, the regular step that we saw at the start of the chapter. When the gaps grow by equal steps, the acceleration is constant.

## The dot notation {#sec:dot-notation}

Mechanics takes the derivative with respect to time on almost each page, so it has a short sign for it: [a dot over the symbol]{.idx key="dot notation"}. Two dots mean the second derivative.
$$ \dot x = \frac{\mathrm{d}x}{\mathrm{d}t}, \qquad \ddot x = \frac{\mathrm{d}^2 x}{\mathrm{d}t^2}, \qquad v = \dot x, \qquad a = \dot v = \ddot x. $$
Isaac Newton used a dot in the same sense. A dot always means a derivative with respect to time, never with respect to a position. From now on this book uses both forms.

## The sign of the acceleration {#sec:sign-of-acceleration}

Does a negative acceleration mean that a body slows down? It sounds right, but take a car that moves toward negative $x$ and speeds up. Its velocity becomes more negative, so its acceleration is negative, and yet the car goes faster. The sign of $a$ says in which direction the velocity changes, and by itself it does not say whether the particle speeds up. For that you need the sign of $v$ too. The speed grows when $v$ and $a$ have the same sign, and falls when they have opposite signs. To see why, take the derivative of $v^2$, the square of the speed:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,v^2 = 2 v \frac{\mathrm{d}v}{\mathrm{d}t} = 2 v a. $$
The square of the speed grows when $v a > 0$ and falls when $v a < 0$. So a negative acceleration means slowing down only while the velocity is positive (@mis:negative-means-slowing).

You can see the rule without a graph, in a [motion map]{.idx}. Draw the particle as a dot at equal time steps, with an arrow for the velocity at each dot and one arrow for the acceleration. When the dots spread out the particle speeds up, and when they crowd together it slows down. @fig:motion-maps shows four cases, and @fig:sign-of-a draws the same four motions as $v$-$t$ graphs.

::: figure fig:motion-maps {fig=m1-01-motion-maps width=0.95}
Motion maps of four motions with constant acceleration along $x$. The dots are the positions at equal time steps, the arrows on the dots are the velocities and the arrow on the side is the acceleration. In (a) and (c) the velocity and the acceleration point the same way and the particle speeds up. In (b) and (d) they point in opposite directions and it slows down.
:::

::: figure fig:sign-of-a {fig=m1-01-sign-of-a width=0.95}
The same four motions as $v$-$t$ graphs. The speed is the distance of the line from the $t$ axis. It grows when $v$ and $a$ have the same sign, and it falls when they have opposite signs.
:::

Now we can answer the question of the ball that you throw straight up. With the $y$ axis up, it has $v > 0$ on the way up and $v < 0$ on the way down. At the top $v = 0$ for an instant, and you may think that the acceleration is zero there too. But a moment before the top the velocity was positive, and a moment after it is negative. So the velocity changes at the top, and the acceleration is not zero. Its direction follows from the rule of the signs. On the way up the ball slows down, so $a$ and $v$ have opposite signs, and $a < 0$. On the way down it speeds up with $v < 0$, so again $a < 0$. In @sec:free-fall you will see that $a = -g$ at each point of the flight, the top too. A velocity of zero does not mean an acceleration of zero.

## Three graphs of one motion {#sec:three-graphs}

You can draw one motion in three ways: $x$ against $t$, $v$ against $t$ and $a$ against $t$. The slope of the first is the value of the second, and the slope of the second is the value of the third. So you can even see the acceleration in the shape of the $x$-$t$ graph. Where $a > 0$ the slope of $x$ grows, so the graph bends upward. Where $a < 0$ it bends downward, and where $a = 0$ it is straight. @fig:xt-vt-at-stack shows the three graphs of a car on one time axis.

::: figure fig:xt-vt-at-stack {fig=m1-01-xt-vt-at-stack width=0.85 interactive=xt-vt-at-stack}
The three graphs of one car on one time axis. The car speeds up from rest at $\qty{2.5}{m/s^2}$ for \qty{4}{s}, runs at \qty{10}{m/s} for \qty{6}{s}, and brakes at $-\qty{2}{m/s^2}$ for \qty{5}{s} to a stop. The dashed line is a time cursor at \qty{12}{s}, where $x = \qty{96}{m}$, $v = \qty{6}{m/s}$ and $a = -\qty{2}{m/s^2}$. On the web page you drag the cursor and a car moves on a track above the graphs.
:::

Read the figure from the bottom up. In the first \qty{4}{s} the acceleration is a constant $\qty{2.5}{m/s^2}$. So the velocity rises along a straight line to \qty{10}{m/s}, and the position curves upward to \qty{20}{m}. From \qty{4}{s} to \qty{10}{s} the acceleration is zero. The velocity is then constant, and the position rises along a straight line to \qty{80}{m}. From \qty{10}{s} to \qty{15}{s} the acceleration is $-\qty{2}{m/s^2}$. The velocity falls along a straight line to zero, while the position bends downward, reaches \qty{105}{m} and stays there. The $a$-$t$ graph jumps at \qty{4}{s} and at \qty{10}{s}, because this is a model. A real car changes its acceleration in a fraction of a second, so its graph has steep slopes and no jumps.

::: example ex:cart-acceleration (The acceleration of the cart)
Find the acceleration of the cart of @ex:cart, the instant when it is zero, and say when the cart speeds up and when it slows down.

<!-- phb:allow U003 the numbers of the model carry the units that the text gives: x in metres and t in seconds -->
From $v(t) = 0.75\,t^2 - 6\,t + 9$ the acceleration is $a(t) = 1.5\,t - 6$, in $\mathrm{m/s^2}$ with $t$ in seconds. It is zero at $t = \qty{4}{s}$, negative before and positive after.

Compare the signs. From 0 to \qty{2}{s}, $v > 0$ and $a < 0$: the cart moves forward and slows down. From \qty{2}{s} to \qty{4}{s}, $v < 0$ and $a < 0$: it moves backward and speeds up. From \qty{4}{s} to \qty{6}{s}, $v < 0$ and $a > 0$: it moves backward and slows down. From \qty{6}{s} to \qty{8}{s} both are positive and it speeds up. At \qty{4}{s} the cart moves backward fastest, at \qty{3}{m/s}, and the $x$-$t$ graph changes from bending down to bending up. @fig:cart-three-graphs shows the three graphs.
:::

::: figure fig:cart-three-graphs {fig=m1-01-cart-three-graphs width=0.85}
Position, velocity and acceleration of the cart of @ex:cart. The dashed line at \qty{4}{s} marks $a = 0$. There the velocity has its minimum, $-\qty{3}{m/s}$, and the $x$-$t$ graph changes from bending down to bending up.
:::

## Acceleration from data {#sec:acceleration-from-data}

How large is the acceleration of a sprinter? From Bolt's velocities in @fig:bolt-velocity we can compute it. An average velocity belongs to a whole interval, so we give it to the middle time of that interval. We count these times from the start of his motion, \qty{0.146}{s} after the gun. Then we divide the change of velocity between two neighbouring intervals by the change of their middle times. The first two intervals give $\bar a = (\qty{10.00}{m/s} - \qty{5.77}{m/s}) / (\qty{2.23}{s} - \qty{0.87}{s}) = \qty{3.1}{m/s^2}$.

At the start the acceleration is larger, because there Bolt goes from rest to a run. Take his average velocity over the first \qty{10}{m}, \qty{5.77}{m/s}, as his velocity at the middle time, \qty{0.87}{s} after he leaves the blocks. Then his average acceleration over the first \qty{0.87}{s} is about $(\qty{5.77}{m/s}) / (\qty{0.87}{s}) = \qty{6.6}{m/s^2}$. @fig:bolt-acceleration shows all nine values.

::: figure fig:bolt-acceleration {fig=m1-01-bolt-acceleration width=0.85}
Bolt's average acceleration between the middle times of neighbouring \qty{10}{m} intervals, from @fig:bolt-velocity. The error bars come from the uncertainty of the times. After about \qty{5}{s} the values scatter about zero, and their error bars, about $\qty{0.9}{m/s^2}$, are larger than the values.
:::

The first value is $3.1 \pm 0.3\ \mathrm{m/s^2}$ and the second $1.2 \pm 0.6\ \mathrm{m/s^2}$. After about \qty{5}{s} the values lie between $-0.4$ and $\qty{0.2}{m/s^2}$, with error bars of about $\qty{0.9}{m/s^2}$. So the data cannot tell whether Bolt sped up or slowed down a little near the end. The bars are this large partly because the two velocities of a difference share one time, so their errors are not independent. If that time is late, the first velocity is too small and the second too large. So the error of the difference is larger than for independent errors.

There is also a general reason. Each difference divides by a short time, so the errors grow at each step. An error of \qty{0.02}{s} on a time gives about 3 percent on a velocity, and a much larger error on an acceleration. Each derivative of a noisy record is noisier than the record. @sec:sensor-data measures the effect. It also shows the step back, from acceleration to position, where the random noise partly cancels but a constant error grows.

::: check chk:acceleration
1. A train slows from \qty{30}{m/s} to \qty{18}{m/s} in \qty{40}{s} on a straight track. Find its average acceleration.
2. A particle has $x(t) = 4t - t^2$, with $x$ in metres and $t$ in seconds. Find its acceleration. At $t = \qty{3}{s}$, does it speed up or slow down?
3. Show that the second difference @eq:second-difference of $d = \tfrac12 g t^2$ is exactly $g$ for every $n$ and every $\Delta t$.
4. A flash lamp fires every \qty{0.10}{s} at a falling ball. By how much is each gap between images longer than the gap before it?
:::
