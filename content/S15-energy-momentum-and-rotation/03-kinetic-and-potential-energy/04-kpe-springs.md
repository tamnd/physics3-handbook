---
title: Elastic energy
---

Push a ball down into the tube of a toy launcher, squash the spring, and let go. The ball shoots out fast, yet your hand never touched it while it moved along the tube. Where did its kinetic energy come from? It came from the squashed spring, and this section finds how much energy a stretched or squashed spring holds.

## Work stored in a spring

Chapter 2 found the work to stretch a spring slowly from its natural length (@sec:wrk-graphs). The pull grows as $F = k x$, and the work is the area of the triangle under the line, @eq:wrk-spring. The spring does not lose this work: let go, and the spring pulls back on the load and gives the work out again. A spring that obeys Hooke's law gives back all of it, as long as nothing rubs.

So a stretched spring holds energy, ready to do work on whatever it pulls. We call this store **elastic potential energy**, or elastic energy for short. For a spring with the spring constant $k$, stretched or squashed by $x$ from its natural length,
$$ U_s = \tfrac12 k x^2 . $$ {#eq:kpe-spring}

The rule holds for a spring that obeys Hooke's law, @eq:spr-hooke, over the whole range from 0 to $x$. Past the limit of proportionality the graph of force against extension bends (@sec:spr-hooke). The area under it is then no longer a triangle, and @eq:kpe-spring gives the wrong energy. Newtons per metre times metres squared give newton metres, that is joules, the unit of every energy.

A coil spring that obeys Hooke's law both ways has the same $k$ when you squash it. So a compression of \qty{2}{cm} stores as much energy as an extension of \qty{2}{cm}. The square in @eq:kpe-spring makes the energy grow fast: twice the compression stores four times the energy, and three times the compression stores nine times.

Elastic energy has a level of zero that nobody needs to choose. At its natural length the spring holds no elastic energy, and any stretch or squash, in either direction, adds some. Gravitational potential energy is different, because you pick its level of zero (@sec:kpe-gravity). As a spring relaxes, it does positive work on the load, and its elastic energy falls by the same amount.

## A toy launcher

A spring launcher turns elastic energy into kinetic energy, @fig:kpe-launcher. While you hold the ball, the squashed spring stores $U_s$ and the ball has no kinetic energy. After you let go, the spring pushes the ball along the tube until the spring reaches its natural length. There the ball leaves, with the energy that the spring gave up as kinetic energy.

::: figure fig:kpe-launcher {fig=s15-03-launcher width=1 interactive=kpe-spring}
A spring launcher, level on a table. (a) A catch holds the ball against the spring, squashed by $x$; the bar shows the elastic energy $U_s$. (b) The spring is back at its natural length, and the ball leaves with the speed $v$. The bar of its kinetic energy $K$ has the same height as before.
:::

In the moving version of @fig:kpe-launcher, a slider sets the compression, and $U_s$ and the launch speed change with it.

::: example ex:kpe-launcher (The launch speed of a toy)
A level toy launcher has a spring of $k = \qty{400}{N/m}$. You squash it by \qty{5.0}{cm} behind a ball of \qty{50}{g} and let go. (a) Find the elastic energy stored in the spring. (b) Find the speed of the ball as it leaves.

Inputs: $k = \qty{400}{N/m}$; $x = \qty{0.050}{m}$; $m = \qty{0.050}{kg}$. We leave out the spring's own mass and the friction in the tube. The launcher is level, so the height of the ball does not change.

Estimate: the push of the spring falls from $k x = \qty{20}{N}$ to zero over \qty{5}{cm}. That is about \qty{10}{N} on average, so the spring does about \qty{0.5}{J} of work. A ball of \qty{50}{g} with \qty{0.5}{J} has $v^2 = 2 \times 0.5 / 0.05 = 20$ in SI units, so $v$ is between 4 and \qty{5}{m/s}.

*The elastic energy.* By @eq:kpe-spring, @fig:kpe-ex-launcher,
$$ U_s = \tfrac12 k x^2 = \tfrac12 \times \qty{400}{N/m} \times (\qty{0.050}{m})^2 = \qty{0.50}{J} . $$

*The speed.* The ball starts at rest, and all of $U_s$ becomes its kinetic energy, so $\tfrac12 m v^2 = U_s$. Then
$$ v = \sqrt{\frac{2 U_s}{m}} = \sqrt{\frac{2 \times \qty{0.50}{J}}{\qty{0.050}{kg}}} = \qty{4.472}{m/s} \approx \qty{4.5}{m/s} . $$

Units: joules per kilogram are metres squared per second squared, and the square root gives metres per second.

Check: put $U_s = \tfrac12 k x^2$ into the formula for the speed, and you get $v = x \sqrt{k/m}$. With no compression, the ball does not move. A stiffer spring gives a faster ball, and a heavier ball leaves more slowly. Twice the compression, \qty{10}{cm}, gives twice the speed, \qty{8.944}{m/s}.
:::

::: figure fig:kpe-ex-launcher {fig=s15-03-ex-launcher width=0.9}
The push of the spring of @ex:kpe-launcher on the ball against its compression. The push is \qty{20}{N} at the compression of \qty{0.050}{m}. The shaded triangle under the line has the area \qty{0.50}{J}, the elastic energy of the squashed spring.
:::

A real launcher gives a little less than \qty{4.5}{m/s}. The coils of the spring move too, so they take part of the energy, and friction in the tube takes some more. Point the launcher up, and the ball also rises a few centimetres before it leaves. The bar charts of @sec:kpe-bar-charts follow that part of the energy.

## A trampoline

A trampoline is a large spring launcher for people. As a jumper lands, the bed sinks and the springs round its edge stretch. The jumper slows down, and the kinetic energy that the jumper loses goes into the stretched springs as elastic energy. At the lowest point the jumper stops for a moment, and the springs hold the most energy they hold in that bounce. Then the springs pull the bed back up, and the elastic energy becomes kinetic energy again.

The jumper also falls and rises as the bed sinks and lifts, so the gravitational potential energy changes too. Why do the bounces die away when the jumper keeps still? A real bed does not give back all the energy it takes. So each bounce is a little lower than the one before, unless the jumper pushes down with the legs at the bottom. Chapter 4 follows the energy that the bed does not give back.

::: check chk:kpe-springs
1. A spring with $k = \qty{250}{N/m}$ is stretched by \qty{0.20}{m} from its natural length. Find its elastic energy.
2. The compression of a launcher spring triples. By what factor does its elastic energy grow?
3. Two springs are stretched by the same amount. One has twice the spring constant of the other. Which spring holds more energy, and how many times more?
4. A squashed spring holds \qty{0.32}{J} at a compression of \qty{4.0}{cm}. Find its spring constant.
5. Give two reasons why a real launcher gives a slower ball than @ex:kpe-launcher.
:::
