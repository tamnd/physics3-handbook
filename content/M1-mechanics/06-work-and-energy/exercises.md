---
title: Problems
---

Take $g = 9.81\,\mathrm{m/s^2}$. Give each answer with the number of significant figures of the data.

## Work and kinetic energy

::: exercise exr:force-at-angle {level=1 kind=computation}
You pull a suitcase 40 m along a level floor with a strap at $35^\circ$ above the horizontal, as @fig:exr-force-at-angle shows. The tension in the strap is 60 N, and the suitcase moves at constant velocity. (a) What work does the tension do? (b) What work does friction do? (c) What work do the weight and the normal force do?
:::

::: figure fig:exr-force-at-angle {fig=m1-06-exr-force-at-angle width=0.5}
A suitcase pulled along a level floor by a strap at $35^\circ$ (@exr:force-at-angle).
:::

::: exercise exr:bridge-throw {level=1 kind=computation}
You stand on a bridge 20 m above a river and throw a stone at 5.0 m/s. Ignore the air. (a) How fast does the stone hit the water if you throw it straight down? (b) How fast if you throw it straight up? (c) How fast if you throw it horizontally?
:::

::: exercise exr:spring-energy-ratio {level=1 kind=computation}
A spring stretched by 2.0 cm stores 0.10 J. (a) What is its spring constant? (b) How much energy does it store at 6.0 cm? (c) How much work does your hand do to stretch it from 2.0 cm to 6.0 cm?
:::

::: exercise exr:stopping-distance {level=2 kind=context}
A driver needs 1.0 s to react before the brakes act, and the brakes then give $\mu = 0.7$ on a dry road, as in @ex:braking-distance. (a) Find the stopping distance, the reaction distance plus the braking distance, at 30, 50 and 100 km/h. (b) A child steps onto the road 20 m ahead of the car. At 30 km/h, does the car stop in time? At 50 km/h, how fast does the car still move when it reaches the child?
:::

::: exercise exr:incline-work {level=2 kind=computation}
You push a crate of 15 kg from rest 3.0 m up a ramp at $25^\circ$ with a horizontal force of 120 N, as @fig:exr-incline-work shows. The coefficient of kinetic friction is 0.20. Find the work of each force on the crate, the net work, and the speed of the crate after 3.0 m.
:::

::: figure fig:exr-incline-work {fig=m1-06-exr-incline-work width=0.9}
(a) A crate pushed up a ramp by a horizontal force. (b) Its free-body diagram (@exr:incline-work).
:::

::: exercise exr:sprinter-energy {level=1 kind=estimation}
Estimate the kinetic energy of a sprinter of 80 kg at a top speed of 12 m/s. Give it in food calories too (1 kcal = 4184 J). The muscles turn about one quarter of the food energy that they use into work. How much food energy goes into the speed? Compare it with a banana, about 100 kcal.
:::

## Potential energy and conservation

::: exercise exr:block-spring-rough {level=2 kind=computation}
A block of 0.50 kg is fixed to a spring with $k = 80\,\mathrm{N/m}$, as @fig:exr-block-spring-rough shows. You compress the spring by 0.20 m and release the block from rest. The coefficient of kinetic friction between the block and the floor is 0.30. (a) How fast does the block move when the spring passes its natural length? (b) How far beyond the natural length does the block go before it stops for an instant?
:::

::: figure fig:exr-block-spring-rough {fig=m1-06-exr-block-spring-rough width=0.5}
A block on a rough floor, fixed to a spring that is compressed by 0.20 m (@exr:block-spring-rough).
:::

::: exercise exr:pendulum-peg {level=2 kind=derivation}
A pendulum of length $L$ is released from rest with its string horizontal. A peg P at the distance $d$ below the pivot catches the string when the bob passes the lowest point, as @fig:exr-pendulum-peg shows. The bob then moves on a circle of radius $r = L - d$ about the peg. Show that the bob goes around the peg with the string tight only if $d \ge \tfrac35 L$.
:::

::: figure fig:exr-pendulum-peg {fig=m1-06-exr-pendulum-peg width=0.5}
A pendulum released with its string horizontal; a peg P below the pivot catches the string (@exr:pendulum-peg).
:::

::: exercise exr:chain-off-table {level=2 kind=derivation}
A uniform chain of length $L = 1.0\,\mathrm{m}$ lies on a smooth table, with a length $a = 0.20\,\mathrm{m}$ hanging over the edge. You release it from rest. Find the speed of the chain when its last link leaves the table. Take the zero of $U_g$ at the top of the table, and find the potential energy of the hanging part from the height of its centre.
:::

::: exercise exr:coaster-friction-start {level=2 kind=context}
A designer plans a loop of radius $R = 5.0\,\mathrm{m}$, as in @ex:loop-least-height and @fig:exr-coaster-friction-start. Measurements on a similar ride show that friction and the air take 10 percent of the energy $mgh$ of the start before the train reaches the top of the loop. Here $h$ is the height of the start above the bottom of the loop. What is the lowest start that keeps the train on the track at the top? How much higher is that than the frictionless answer? Real rides start higher still. Give one reason why.
:::

::: figure fig:exr-coaster-friction-start {fig=m1-06-exr-coaster-friction-start width=0.5}
A coaster train starts from rest at the height $h$ and runs through a loop of radius $R$ (@exr:coaster-friction-start).
:::

::: exercise exr:curl-free-potential {level=3 kind=derivation}
A force $\mathbf{F} = (F_x, F_y)$ acts in the whole plane, its parts have continuous derivatives, and $\partial F_y/\partial x = \partial F_x/\partial y$ everywhere. Show that the function
$$ U(x, y) = -\int_0^x F_x(s, 0)\,\mathrm{d}s - \int_0^y F_y(x, t)\,\mathrm{d}t $$
is a potential energy of $\mathbf{F}$: that $F_x = -\partial U/\partial x$ and $F_y = -\partial U/\partial y$. Then check your $U$ on $\mathbf{F}_1 = c\,(y, x)$ of @ex:loop-test.
:::
