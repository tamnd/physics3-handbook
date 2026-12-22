---
title: Motion from acceleration
---

The sensor of a phone measures an acceleration, but you want to know where the phone went. So far we went the other way: from the position to the velocity in @sec:velocity, and from the velocity to the acceleration in @sec:acceleration. Each of these steps was a derivative, so each step back is an integral. The way back also needs two numbers that the sensor cannot give, the velocity and the position at the start.

## Velocity from acceleration {#sec:velocity-from-acceleration}

Suppose that you know the acceleration at each instant, and you want the change of the velocity. In a short time $\Delta t$ the acceleration has almost no time to change, so the velocity changes by about $a\,\Delta t$. Cut the interval from $0$ to $t$ into $N$ such steps of length $\Delta t = t/N$, and add the changes of all the steps. The sum $\sum_k a(t_k)\,\Delta t$ is a Riemann sum, and as $N$ grows it tends to an integral (math3:N1, Chapter 10):
$$ v(t) = v(0) + \int_0^t a(t')\,\mathrm{d}t'. $$ {#eq:velocity-from-acceleration}
The prime on $t'$ marks the variable of integration, so that it is not the end point $t$. The fundamental theorem of calculus (math3:N1, Chapter 11) says that the derivative of the right side is $a(t)$, so the formula undoes @eq:acceleration. The units agree: $\mathrm{m/s^2}$ times $\mathrm{s}$ is $\mathrm{m/s}$.

The integral is the area under the $a$-$t$ graph from $0$ to $t$, with the area below the $t$ axis taken as negative. But this area is only the change of the velocity, not the velocity. A car at rest and a car at a constant \qty{100}{km/h} both have $a = 0$ at each instant, so their two records are the same. No record of the acceleration can give $v(0)$, and you must know the velocity at one instant from another source.

## Position from velocity {#sec:position-from-velocity}

In a short time the position changes by about $v\,\Delta t$, so the same sum takes you from the velocity to the position:
$$ x(t) = x(0) + \int_0^t v(t')\,\mathrm{d}t'. $$ {#eq:position-from-velocity}
So the displacement from $0$ to $t$ is the area under the $v$-$t$ graph. Where $v < 0$ the particle moves back, and the area below the axis counts as negative. For the distance travelled each area must count as positive, so we integrate the speed, $\int_0^t \lvert v \rvert\,\mathrm{d}t'$. @fig:area-under-vt shows the areas for the cart of @ex:cart.

::: figure fig:area-under-vt {fig=m1-01-area-under-vt width=0.85}
The velocity of the cart of @ex:cart. The three areas between the graph and the $t$ axis are $+\qty{8}{m}$, $-\qty{8}{m}$ and $+\qty{8}{m}$. Their sum, \qty{8}{m}, is the displacement in \qty{8}{s}. The sum of their sizes, \qty{24}{m}, is the distance travelled.
:::

Check the first area with the formula of the cart. From $v(t) = 0.75\,t^2 - 6\,t + 9$, the integral from 0 to \qty{2}{s} is $0.25 \times 8 - 3 \times 4 + 9 \times 2 = \qty{8}{m}$. This is $x(\qty{2}{s}) - x(0)$, as @eq:position-from-velocity says.

## Constant acceleration {#sec:constant-acceleration}

A ball that falls and a car that brakes hard have something in common: their acceleration is nearly the same at each instant. For this motion, with **constant acceleration**, the two integrals are easy. They give [the three equations]{.idx key="constant acceleration!equations of"} that you met at school.

::: derivation der:constant-acceleration (The equations of constant acceleration)
Let $a$ be constant, and let $v_0$ and $x_0$ be the velocity and the position at $t = 0$. From @eq:velocity-from-acceleration, $v(t) = v_0 + \int_0^t a\,\mathrm{d}t' = v_0 + a t$. Put this into @eq:position-from-velocity: $x(t) = x_0 + \int_0^t (v_0 + a t')\,\mathrm{d}t' = x_0 + v_0 t + \tfrac12 a t^2$. Take $t = (v - v_0)/a$ from the first result and put it into the second: $x - x_0 = v_0 (v - v_0)/a + (v - v_0)^2/(2a)$. Over the common denominator $2a$ the terms in $v_0 v$ cancel, and what remains is the third equation:
$$ v = v_0 + a t, $$ {#eq:const-a-velocity}
$$ x = x_0 + v_0 t + \tfrac12 a t^2, $$ {#eq:const-a-position}
$$ v^2 = v_0^2 + 2 a (x - x_0). $$ {#eq:const-a-speed}
Each term of each equation has the units of the left side: $\mathrm{m/s}$, $\mathrm{m}$ and $\mathrm{m^2/s^2}$.
:::

::: lean der:constant-acceleration
Lean checks the three equations for a particle on a line with the position $x(t)$, the velocity $v(t)$ with $\dot x = v$ at each time, and a constant acceleration $\dot v = a$. Its proof does not use integrals. A function whose derivative is zero at each time is constant, by the mean value theorem, and $v - at$ and $x - v_0 t - \tfrac12 a t^2$ have the derivative zero. Lean does not divide by $a$, so @eq:const-a-speed is true also for $a = 0$.
:::

You can also see the result on a graph, without integrals. For constant $a$ the $v$-$t$ graph is a straight line. The area under it from $0$ to $t$ is a rectangle of height $v_0$ and a triangle of height $a t$, as in @fig:constant-a-derivation. Their areas are $v_0 t$ and $\tfrac12 a t^2$, and their sum is the displacement of @eq:const-a-position. The same picture shows that the average velocity is $\tfrac12 (v_0 + v)$, the value at the middle of the interval. This is true only when $a$ is constant.

::: figure fig:constant-a-derivation {fig=m1-01-constant-a-derivation width=0.75}
The $v$-$t$ graph of a constant acceleration is a straight line from $v_0$ to $v_0 + a t$. The area under it is the rectangle $v_0 t$ and the triangle $\tfrac12 a t^2$, which is the displacement $x - x_0$.
:::

Can you use these equations for Bolt's race? No, because they hold only while $a$ is constant. His acceleration changes from about $\qty{6}{m/s^2}$ to zero in a few seconds (@fig:bolt-acceleration), so no single set of $v_0$ and $a$ describes the race. But a motion often has parts with a constant $a$, and then you use the equations for each part, as in the next example.

::: example ex:braking (The stopping distance of a car)
A car moves at \qty{50}{km/h} on a dry road. The driver sees a child on the road, reacts after \qty{1.0}{s} and then brakes at $-\qty{7.0}{m/s^2}$. How far does the car go before it stops?

<!-- phb:allow N001 the text gives the speed v_0 in words, as 50 km/h; it is not an input with a qty value -->
The speed is $\qty{50}{km/h} = \qty{13.9}{m/s}$. During the reaction time the velocity is constant, and the car goes $\qty{13.9}{m/s} \times \qty{1.0}{s} = \qty{13.9}{m}$. During the braking the acceleration is constant. Put $v = 0$ into @eq:const-a-speed: $x - x_0 = v_0^2 / (2 \times \qty{7.0}{m/s^2}) = \qty{13.8}{m}$. The braking lasts $v_0 / (\qty{7.0}{m/s^2}) = \qty{1.98}{s}$. The stopping distance is $\qty{13.9}{m} + \qty{13.8}{m} = \qty{27.7}{m}$, and the car stops \qty{3.0}{s} after the driver sees the child.

At \qty{60}{km/h}, which is \qty{16.7}{m/s}, the reaction distance is \qty{16.7}{m} and the braking distance is \qty{19.8}{m}, a total of \qty{36.5}{m}. The braking distance grows as the square of the speed. @fig:braking-vt shows the two distances as areas.
:::

::: figure fig:braking-vt {fig=m1-01-braking-vt width=0.8}
The velocity of the car of @ex:braking. The rectangle is the distance during the reaction time, \qty{13.9}{m}, and the triangle is the braking distance, \qty{13.8}{m}. The dashed line is the same car at \qty{60}{km/h}: both areas grow.
:::

## Acceleration that changes {#sec:changing-acceleration}

When the acceleration changes all the time, the three equations fail. But the integrals still work, for any $a(t)$. Take a phone that lies on a table that shakes back and forth. Its acceleration is $a(t) = a_0 \cos \omega t$, with $a_0 = \qty{2.0}{m/s^2}$ and $\omega = 2\pi\ \mathrm{rad/s}$, one shake each second. The phone starts at rest at $x = 0$. Then
$$ v(t) = \int_0^t a_0 \cos \omega t'\,\mathrm{d}t' = \frac{a_0}{\omega} \sin \omega t, \qquad x(t) = \int_0^t \frac{a_0}{\omega} \sin \omega t'\,\mathrm{d}t' = \frac{a_0}{\omega^2} \left( 1 - \cos \omega t \right). $$
So the velocity swings between $\pm a_0/\omega = \pm 0.32\ \mathrm{m/s}$. The position swings between $0$ and $2a_0/\omega^2 = \qty{10.1}{cm}$, and the phone never goes far. @fig:changing-acceleration shows the three graphs. The units check: $a_0/\omega$ is $(\mathrm{m/s^2})/(\mathrm{1/s}) = \mathrm{m/s}$.

::: figure fig:changing-acceleration {fig=m1-01-changing-acceleration width=0.85}
A phone on a shaking table, from rest. The acceleration is $a_0 \cos \omega t$, the velocity $(a_0/\omega) \sin \omega t$ and the position $(a_0/\omega^2)(1 - \cos \omega t)$. Each graph is the area under the graph below it, read from the bottom up. The dashed line in the top graph is the position computed with $v(0) = \qty{0.05}{m/s}$ instead of zero, and it drifts away.
:::

The starting values matter here too. Suppose you take $v(0) = \qty{0.05}{m/s}$ by mistake, which looks like a small error. Then @eq:position-from-velocity adds $\qty{0.05}{m/s} \times t$ to each position, so after \qty{10}{s} the phone seems to be \qty{50}{cm} from its true place. That is five times its real swing. A small error at the start of an integral does not stay small, and @sec:sensor-data meets the same effect in each record of a phone.

::: check chk:motion-from-acceleration
1. A particle starts from rest at $x = 0$ with the acceleration $a = 6t$, where $a$ is in $\mathrm{m/s^2}$ and $t$ in seconds. Find $v(t)$ and $x(t)$, and their values at \qty{2}{s}.
2. A train at \qty{20}{m/s} brakes at $-\qty{0.50}{m/s^2}$. How long does it take to stop, and how far does it go?
3. A lift starts from rest, speeds up to \qty{6}{m/s} in \qty{3}{s} at constant acceleration, moves at \qty{6}{m/s} for \qty{4}{s} and stops in \qty{2}{s} at constant acceleration. Draw its $v$-$t$ graph and find how far it goes.
4. Show from @eq:const-a-position that the average velocity from $0$ to $t$ is $\tfrac12 (v_0 + v)$ when $a$ is constant.
:::
