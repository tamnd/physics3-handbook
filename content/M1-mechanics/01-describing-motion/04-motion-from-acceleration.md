---
title: Motion from acceleration
---

@sec:velocity and @sec:acceleration went from the position to the velocity and from the velocity to the acceleration, with derivatives. A phone works in the other direction. Its sensor measures the acceleration, and you want the velocity and the position. This section goes back, with integrals. The way back needs two more numbers: the velocity and the position at the start.

## Velocity from acceleration {#sec:velocity-from-acceleration}

In a short time $\Delta t$ the velocity changes by about $a\,\Delta t$. Cut the interval from $0$ to $t$ into $N$ short steps of length $\Delta t = t/N$, and add the changes of all the steps. The sum $\sum_k a(t_k)\,\Delta t$ is a Riemann sum, and as $N$ grows it tends to an integral (math3:N1, Chapter 10):
$$ v(t) = v(0) + \int_0^t a(t')\,\mathrm{d}t'. $$ {#eq:velocity-from-acceleration}
The prime on $t'$ marks the variable of integration, so that it is not the end point $t$. The fundamental theorem of calculus (math3:N1, Chapter 11) says that the derivative of the right side is $a(t)$, so the formula undoes @eq:acceleration. The units agree: $\mathrm{m/s^2}$ times $\mathrm{s}$ is $\mathrm{m/s}$.

The integral is the area under the $a$-$t$ graph from $0$ to $t$, with the area below the $t$ axis taken as negative. This area is the change of the velocity, not the velocity. A record of the acceleration cannot give $v(0)$. A car at rest and a car at a constant 100 km/h both have $a = 0$ at each instant, and the two records are the same. You must know the velocity at one instant from another source.

## Position from velocity {#sec:position-from-velocity}

The same step takes you from the velocity to the position:
$$ x(t) = x(0) + \int_0^t v(t')\,\mathrm{d}t'. $$ {#eq:position-from-velocity}
The displacement from $0$ to $t$ is the area under the $v$-$t$ graph. Where $v < 0$ the particle moves back, and the area below the axis counts as negative. The distance travelled is the integral of the speed, $\int_0^t \lvert v \rvert\,\mathrm{d}t'$, where each area counts as positive. @fig:area-under-vt shows the areas for the cart of @ex:cart.

::: figure fig:area-under-vt {fig=m1-01-area-under-vt width=0.85}
The velocity of the cart of @ex:cart. The three areas between the graph and the $t$ axis are $+8\ \mathrm{m}$, $-8\ \mathrm{m}$ and $+8\ \mathrm{m}$. Their sum, 8 m, is the displacement in 8 s. The sum of their sizes, 24 m, is the distance travelled.
:::

You can check the areas with the formula of the cart. From $v(t) = 0.75\,t^2 - 6\,t + 9$, the integral from 0 to 2 s is $0.25 \times 8 - 3 \times 4 + 9 \times 2 = 8\ \mathrm{m}$. This is $x(2\ \mathrm{s}) - x(0)$, as @eq:position-from-velocity says.

## Constant acceleration {#sec:constant-acceleration}

Motion with **constant acceleration** has the same $a$ at each instant. Then the two integrals are easy, and they give the three equations that you met at school.

::: derivation der:constant-acceleration (The equations of constant acceleration)
Let $a$ be constant, and let $v_0$ and $x_0$ be the velocity and the position at $t = 0$. From @eq:velocity-from-acceleration, $v(t) = v_0 + \int_0^t a\,\mathrm{d}t' = v_0 + a t$. Put this into @eq:position-from-velocity: $x(t) = x_0 + \int_0^t (v_0 + a t')\,\mathrm{d}t' = x_0 + v_0 t + \tfrac12 a t^2$. Take $t = (v - v_0)/a$ from the first result and put it into the second; the terms in $v_0 v$ cancel, and what remains is the third equation:
$$ v = v_0 + a t, $$ {#eq:const-a-velocity}
$$ x = x_0 + v_0 t + \tfrac12 a t^2, $$ {#eq:const-a-position}
$$ v^2 = v_0^2 + 2 a (x - x_0). $$ {#eq:const-a-speed}
Each term of each equation has the units of the left side: $\mathrm{m/s}$, $\mathrm{m}$ and $\mathrm{m^2/s^2}$.
:::

The graph gives the same result without integrals. For constant $a$ the $v$-$t$ graph is a straight line. The area under it from $0$ to $t$ is a rectangle of height $v_0$ and a triangle of height $a t$, as in @fig:constant-a-derivation. Their areas are $v_0 t$ and $\tfrac12 a t^2$, and their sum is the displacement of @eq:const-a-position. The same picture shows that the average velocity is $\tfrac12 (v_0 + v)$, the value at the middle of the interval. This is true only when $a$ is constant.

::: figure fig:constant-a-derivation {fig=m1-01-constant-a-derivation width=0.75}
The $v$-$t$ graph of a constant acceleration is a straight line from $v_0$ to $v_0 + a t$. The area under it is the rectangle $v_0 t$ and the triangle $\tfrac12 a t^2$, which is the displacement $x - x_0$.
:::

The equations hold only while $a$ is constant. Bolt's acceleration changes from about $6\ \mathrm{m/s^2}$ to zero in a few seconds (@fig:bolt-acceleration), so no single set of $v_0$ and $a$ describes his race. Use the equations for each part of a motion where $a$ is constant, as in the next example.

::: example ex:braking (The stopping distance of a car)
A car moves at 50 km/h on a dry road. The driver sees a child on the road, reacts after 1.0 s and then brakes at $-7.0\ \mathrm{m/s^2}$. How far does the car go before it stops?

The speed is $50\ \mathrm{km/h} = 13.9\ \mathrm{m/s}$. During the reaction time the velocity is constant, and the car goes $13.9\ \mathrm{m/s} \times 1.0\ \mathrm{s} = 13.9\ \mathrm{m}$. During the braking the acceleration is constant. Put $v = 0$ into @eq:const-a-speed: $x - x_0 = v_0^2 / (2 \times 7.0\ \mathrm{m/s^2}) = 13.8\ \mathrm{m}$. The braking lasts $v_0 / (7.0\ \mathrm{m/s^2}) = 1.98\ \mathrm{s}$. The stopping distance is $13.9\ \mathrm{m} + 13.8\ \mathrm{m} = 27.7\ \mathrm{m}$, and the car stops 3.0 s after the driver sees the child.

At 60 km/h, which is 16.7 m/s, the reaction distance is 16.7 m and the braking distance is 19.8 m, a total of 36.5 m. The braking distance grows as the square of the speed. @fig:braking-vt shows the two distances as areas.
:::

::: figure fig:braking-vt {fig=m1-01-braking-vt width=0.8}
The velocity of the car of @ex:braking. The rectangle is the distance during the reaction time, 13.9 m, and the triangle is the braking distance, 13.8 m. The dashed line is the same car at 60 km/h: both areas grow.
:::

## Acceleration that changes {#sec:changing-acceleration}

The integrals work for any $a(t)$, not only for a constant one. A phone lies on a table that shakes back and forth. Its acceleration is $a(t) = a_0 \cos \omega t$, with $a_0 = 2.0\ \mathrm{m/s^2}$ and $\omega = 2\pi\ \mathrm{rad/s}$, one shake each second. The phone starts at rest at $x = 0$. Then
$$ v(t) = \int_0^t a_0 \cos \omega t'\,\mathrm{d}t' = \frac{a_0}{\omega} \sin \omega t, \qquad x(t) = \int_0^t \frac{a_0}{\omega} \sin \omega t'\,\mathrm{d}t' = \frac{a_0}{\omega^2} \left( 1 - \cos \omega t \right). $$
The velocity swings between $\pm a_0/\omega = \pm 0.32\ \mathrm{m/s}$. The position swings between $0$ and $2a_0/\omega^2 = 10.1\ \mathrm{cm}$, and the phone never goes far. @fig:changing-acceleration shows the three graphs. The units check: $a_0/\omega$ is $(\mathrm{m/s^2})/(\mathrm{1/s}) = \mathrm{m/s}$.

::: figure fig:changing-acceleration {fig=m1-01-changing-acceleration width=0.85}
A phone on a shaking table, from rest. The acceleration is $a_0 \cos \omega t$, the velocity $(a_0/\omega) \sin \omega t$ and the position $(a_0/\omega^2)(1 - \cos \omega t)$. Each graph is the area under the graph below it, read from the bottom up. The dashed line in the top graph starts with $v(0) = 0.05\ \mathrm{m/s}$ instead of zero, and it drifts away.
:::

The starting values matter here too. Suppose you take $v(0) = 0.05\ \mathrm{m/s}$ by mistake. Then @eq:position-from-velocity adds $0.05\ \mathrm{m/s} \times t$ to each position. After 10 s the phone seems to be 50 cm from its true place, five times its real swing. A small error at the start of an integral does not stay small. @sec:sensor-data meets the same effect in each record of a phone.

::: check chk:motion-from-acceleration
1. A particle starts from rest at $x = 0$ with the acceleration $a = 6t$, where $a$ is in $\mathrm{m/s^2}$ and $t$ in seconds. Find $v(t)$ and $x(t)$, and their values at 2 s.
2. A train at 20 m/s brakes at $-0.50\ \mathrm{m/s^2}$. How long does it take to stop, and how far does it go?
3. A lift starts from rest, speeds up to 6 m/s in 3 s at constant acceleration, moves at 6 m/s for 4 s and stops in 2 s at constant acceleration. Draw its $v$-$t$ graph and find how far it goes.
4. Show from @eq:const-a-position that the average velocity from $0$ to $t$ is $\tfrac12 (v_0 + v)$ when $a$ is constant.
:::
