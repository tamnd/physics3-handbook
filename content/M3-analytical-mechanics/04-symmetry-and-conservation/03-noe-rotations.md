---
title: Space is the same in every direction
---

A lab turned to face north instead of east gives the same results, because space has no special directions. @sec:noe-translations got the conservation of momentum from the sameness of space in every place. This section does the same for directions, and the conserved quantity is the angular momentum. It also shows what happens when only some turns leave the Lagrangian unchanged, as in the bowl.

## Turn every position

Turn every particle of a system by a small angle $\varepsilon$ about an axis through the origin along the unit vector $\mathbf{n}$ (@fig:noe-turn). Each place moves by $\varepsilon\,\mathbf{n}\times\mathbf{r}_i$, at right angles to the axis and to $\mathbf{r}_i$. Each velocity turns in the same way:

$$ \delta\mathbf{r}_i = \varepsilon\,\mathbf{n}\times\mathbf{r}_i , \qquad \delta\dot{\mathbf{r}}_i = \varepsilon\,\mathbf{n}\times\dot{\mathbf{r}}_i . $$ {#eq:noe-turn}

A turn keeps the length of each velocity, so the kinetic energy does not change. Suppose $U$ does not change either, as when it depends only on the distances between the particles and from the origin. Then

$$ \delta\mathcal{L} = \varepsilon\sum_i\Bigl(\frac{\partial\mathcal{L}}{\partial\mathbf{r}_i}\cdot(\mathbf{n}\times\mathbf{r}_i) + \frac{\partial\mathcal{L}}{\partial\dot{\mathbf{r}}_i}\cdot(\mathbf{n}\times\dot{\mathbf{r}}_i)\Bigr) = 0 . $$

By Lagrange's equations $\partial\mathcal{L}/\partial\mathbf{r}_i = \dot{\mathbf{p}}_i$, with $\mathbf{p}_i = m_i\dot{\mathbf{r}}_i$. The bracket is then the rate of $\mathbf{p}_i\cdot(\mathbf{n}\times\mathbf{r}_i)$, by the product rule. That triple product equals $\mathbf{n}\cdot(\mathbf{r}_i\times\mathbf{p}_i)$. So

$$ \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(\mathbf{n}\cdot\sum_i\mathbf{r}_i\times\mathbf{p}_i\Bigr) = 0 , \qquad \mathbf{n}\cdot\mathbf{L} = \text{constant} , $$ {#eq:noe-l-kept}

with $\mathbf{L}$ the total angular momentum about the origin, @eq:l-system. Each axis about which a turn leaves $\mathcal{L}$ unchanged keeps one part of $\mathbf{L}$.

::: figure fig:noe-turn {fig=m3-04-turn width=0.7}
A system of three bodies (grey) turned by a small angle $\varepsilon$ about an axis through $O$, out of the page (ink). Each body moves by $\varepsilon\,\mathbf{n}\times\mathbf{r}_i$, at right angles to its line from $O$. The distances from $O$ and between the bodies stay the same.
:::

As with shifts, the turn can be made a coordinate. Turn the whole system by the angle $\phi$ about $\mathbf{n}$, and measure the other coordinates in the turned system. If a turn leaves $\mathcal{L}$ unchanged, $\phi$ is cyclic, and $p_\phi$ is the part of $\mathbf{L}$ along $\mathbf{n}$. For the marble of @sec:noe-cyclic, $\phi$ was such an angle, and $p_\phi$ was the angular momentum about the axis of the bowl.

## A planet keeps its plane

The gravity of the Sun depends only on the distance from the Sun. A turn about any axis through the Sun leaves the Lagrangian of a planet unchanged, so all three parts of $\mathbf{L}$ are constant. The planet's place and velocity stay at right angles to the fixed $\mathbf{L}$, so the orbit stays in one plane. The size of $\mathbf{L}$ fixes the rate at which the line from the Sun sweeps out area, @eq:kepler-second. Kepler's second law is the sameness of space in every direction around the Sun.

## Turns about one axis only

The bowl looks the same after a turn about its vertical axis, and after no other turn. A turn about a level axis tips the bowl, and it moves the bottom. So only $L_z$, the part along the vertical, is kept. The same holds for gravity near the ground, which marks the vertical but no level direction.

A cone with its tip down has the same symmetry as the bowl. On a cone, unlike in the bowl, the place where the bead turns back can be found by hand.

::: example ex:noe-cone (A bead on a cone)
*Problem.* A bead slides without friction inside a cone with its tip down and its axis vertical. The wall makes $\alpha = 30^\circ$ with the axis. The bead starts \qty{0.10}{m} above the tip and moves level round the cone at \qty{0.80}{m/s}. Find the lowest point of its path and its speed there.

*Solution.* At the height $z$ above the tip, the bead is at $\rho = z\tan\alpha$ from the axis. A turn about the axis leaves $\mathcal{L}$ unchanged, so $L_z = m\rho v_\phi$ is kept, and $v_\phi = v_0 z_0/z$. The wall does no work, so $\tfrac12 v^2 + gz$ is kept too. At the lowest point the bead moves level, $v = v_\phi$, so

$$ \tfrac12 v_0^2\frac{z_0^2}{z^2} + gz = \tfrac12 v_0^2 + gz_0 . $$

Multiply by $z^2$. The cubic in $z$ has the root $z = z_0$, the start, and dividing by $z - z_0$ leaves $gz^2 - \tfrac12 v_0^2 z - \tfrac12 v_0^2 z_0 = 0$. Its positive root is

$$ z_\mathrm{low} = \frac{\tfrac12 v_0^2 + \sqrt{\tfrac14 v_0^4 + 2gv_0^2 z_0}}{2g} = \qty{0.076}{m} . $$ {#eq:noe-cone-low}

There the bead goes round at $v_0 z_0/z_\mathrm{low} = \qty{1.06}{m/s}$.

*Check.* A bead that goes round at one height needs the push of the wall to give the centripetal force, and this gives $v^2 = gz$. At \qty{0.10}{m} that is \qty{0.99}{m/s}. The bead starts slower, so it must slide down, as found. With $v_0^2 = gz_0$, @eq:noe-cone-low gives $z_\mathrm{low} = z_0$: it does not move up or down.
:::

::: figure fig:noe-cone {fig=m3-04-cone width=1}
The bead of @ex:noe-cone, computed. (a) The cone seen from the side, with the band between \qty{0.076}{m} and \qty{0.10}{m} in which the bead moves. (b) Its path seen from above for \qty{1.2}{s}. Each swing down and up carries it about $415^\circ$ round the axis.
:::

So a cone and a bowl keep the same quantity, for the same reason, and the question of @fig:noe-predict has the same answer for both. The shapes differ only in $U_\mathrm{eff}$, which sets where the bead turns back.

## The pucks on the slope

The pucks of @ex:noe-slope have a smaller symmetry still. A turn about an axis at right angles to the slope changes the direction of the slope. So the angular momentum about a fixed point is not kept. But the motion about the centre of mass depends only on the distance between the pucks. Turn the two pucks about their centre of mass, in the plane of the slope, and their Lagrangian of relative motion stays the same. So their angular momentum about the centre of mass, at right angles to the slope, is kept. In @ex:noe-slope it is zero, since the flick was along the spring, and the spring never turns.

::: check chk:noe-rotations
1. A particle moves under a force that always points to a fixed line, the $z$ axis, with a size that depends only on the distance from it. Which part of $\mathbf{L}$ is kept?
2. Show that $\mathbf{p}\cdot(\mathbf{n}\times\mathbf{r}) = \mathbf{n}\cdot(\mathbf{r}\times\mathbf{p})$ for $\mathbf{n} = (0, 0, 1)$.
3. A bead on the cone of @ex:noe-cone starts at \qty{0.10}{m} at \qty{0.99}{m/s}, level. What does it do?
4. Why does an orbit under a central force stay in one plane?
:::
