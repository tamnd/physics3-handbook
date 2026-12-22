---
title: Collisions in one dimension
---

Two carts roll toward each other on a straight track and hit. You know how fast each one came. How fast does each one leave? Chapter 5 gave one rule for the [collision]{.idx sub="in one dimension"}: the total momentum is the same before and after it. But you have two speeds to find, and one equation cannot give two unknowns. You need to know something more about how the carts meet. This section adds the second rule for two cases: the carts stick together, or they part without any loss of kinetic energy.

## The model of a short collision

::: model mod:short-collision (The short collision) {lean="none: a model of the time scales of a collision; it gives no equation to prove"}
Two bodies move along one line, the axis $x$. Before the collision each body moves at a constant velocity, and after the collision each one again moves at a constant velocity. The model makes three assumptions.

1. The contact is short. During the contact the bodies push on each other with large internal forces, and the external forces along $x$, such as friction from the floor, give only a small impulse.
2. The bodies do not move far during the contact. So we can say that the collision happens at one place and at one instant.
3. The bodies do not turn, and they move only along $x$. Each body is a point with the mass of the body, as in Chapter 5.
:::

The first assumption is the important one. In a collision of two cars the contact lasts about \qty{0.1}{s}, and the speed of each car changes by several metres per second. During the same \qty{0.1}{s}, friction of the road with a coefficient of 0.7 can change the speed by at most $0.7 \times \const{g} \times \qty{0.1}{s} = \qty{0.7}{m/s}$, and much less when the wheels roll. For two billiard balls the contact lasts about \qty{0.2}{ms}, and the friction of the cloth changes almost nothing. In the model the total momentum of the two bodies is the same before and after the collision (@der:momentum-conservation). For velocities $v$ along $x$, with the index $\mathrm{i}$ for the initial values, before the collision, and $\mathrm{f}$ for the final values, after it,
$$ m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}} = m_1 v_{1\mathrm{f}} + m_2 v_{2\mathrm{f}} . $$ {#eq:momentum-1d}
Each velocity has a sign: positive to the right, negative to the left.

The kinetic energy is another matter. @fig:collision-1d-cases shows three collisions of the same two carts with the same velocities before the collision. The momentum after the collision is the same in all three. The kinetic energy is not.

::: figure fig:collision-1d-cases {fig=m1-07-collision-1d-cases width=1}
Three collisions of two carts of \qty{1.0}{kg}. Before each one, cart A moves at \qty{2.0}{m/s} and cart B is at rest. (a) The carts have springs on their bumpers: A stops and B moves on at \qty{2.0}{m/s}. (b) The bumpers are of hard rubber: A moves on at \qty{0.5}{m/s} and B at \qty{1.5}{m/s}. (c) The bumpers have clay on them and the carts stick: both move at \qty{1.0}{m/s}. The bars on the right show the total momentum and the total kinetic energy after each collision. The momentum is $\qty{2.0}{kg m/s}$ each time. The kinetic energy is \qty{2.0}{J}, \qty{1.25}{J} and \qty{1.0}{J}.
:::

::: definition def:elastic-collision (Elastic collision)
A collision is an **elastic collision** when the total kinetic energy of the bodies is the same before and after it.
:::

::: definition def:inelastic-collision (Inelastic collision)
A collision is an **inelastic collision** when the total kinetic energy of the bodies after it is less than before it. The kinetic energy that is lost becomes internal energy of the bodies, sound and vibration.
:::

::: definition def:perfectly-inelastic-collision (Perfectly inelastic collision)
A collision is a **perfectly inelastic collision** when the bodies stick together and move with one velocity after it.
:::

The word "elastic" does not mean that the bodies are soft or stretchy. A steel ball on a steel plate bounces back almost as high as it fell, and its collision is close to elastic. A ball of soft dough does not bounce at all. In each real collision of large bodies some kinetic energy is lost. An elastic collision is a limit that some collisions come close to. Collisions of the atoms of a noble gas at room temperature are elastic. The energy of such a collision is far too small to change the state of the electrons in an atom, and an atom has no other internal motion.

The kinetic energy can also go up in a collision. This happens when the bodies have stored energy that the contact sets free, as a loaded spring between two carts does. Such a collision is partly an explosion. We do not treat it here, but @eq:momentum-1d holds for it too.

## Bodies that stick

In a perfectly inelastic collision $v_{1\mathrm{f}} = v_{2\mathrm{f}} = v_\mathrm{f}$. Now @eq:momentum-1d has only one unknown, and
$$ v_\mathrm{f} = \frac{m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}}}{m_1 + m_2} . $$ {#eq:sticky}
This is the velocity of the centre of mass of the two bodies (@eq:p-equals-mv). The centre of mass moves at a constant velocity through the collision (@eq:cm-motion), and after the collision the two bodies move with it.

When body 2 is at rest before the collision, $v_\mathrm{f} = m_1 v_{1\mathrm{i}}/(m_1 + m_2)$. The ratio of the kinetic energies after and before the collision is
$$ \frac{K_\mathrm{f}}{K_\mathrm{i}} = \frac{\tfrac12 (m_1 + m_2) v_\mathrm{f}^2}{\tfrac12 m_1 v_{1\mathrm{i}}^2} = \frac{m_1}{m_1 + m_2} . $$ {#eq:sticky-energy-ratio}
So the fraction $m_2/(m_1 + m_2)$ of the kinetic energy is lost. A car that hits a fly in the air loses almost none of its kinetic energy, because only the speed of the fly changes much. When a car hits a parked van of the same mass, half of the kinetic energy is lost. A bullet that stops in a heavy block loses almost all of its kinetic energy, and the bullet and the wood around it get warm. @fig:sticky-loss-vs-mass-ratio shows the fraction for all mass ratios.

::: figure fig:sticky-loss-vs-mass-ratio {fig=m1-07-sticky-loss-vs-mass-ratio width=1}
The fraction of the kinetic energy that a perfectly inelastic collision turns into other forms, against the mass ratio $m_2/m_1$ on a log scale. Body 2 is at rest before the collision. The curve is $m_2/(m_1 + m_2)$. It is one half for equal masses and goes to 1 for a light body that hits a heavy one.
:::

::: example ex:sticky-cars (A car hits a parked car)
A car of \qty{1200}{kg} moves at \qty{15.0}{m/s} (\qty{54}{km/h}) and hits a parked car of \qty{1500}{kg} from behind. The bumpers lock and the two cars move on together. Find their speed immediately after the collision, and the kinetic energy that the collision turns into other forms.

*Estimate.* The total mass is a little more than twice the mass of the moving car, so the speed falls to a little less than half: about \qty{7}{m/s}. A little more than half of the kinetic energy is lost.

*Solution.* By @eq:sticky,
$$ v_\mathrm{f} = \frac{1200 \times 15.0}{1200 + 1500}\,\mathrm{m/s} = \qty{6.67}{m/s} . $$
The kinetic energy before is $\tfrac12 \times 1200 \times 15.0^2\,\mathrm{J} = \qty{135}{kJ}$, and after it is $\tfrac12 \times 2700 \times 6.667^2\,\mathrm{J} = \qty{60.0}{kJ}$. The collision turns $\qty{75.0}{kJ}$ into other forms. This is the fraction $1500/2700 = 5/9$ of @eq:sticky-energy-ratio.

*Check.* The momentum is $\qty{18\,000}{kg m/s}$ before and $2700 \times 6.67\,\mathrm{kg\,m/s} = \qty{18\,000}{kg m/s}$ after. No momentum is lost. The \qty{75}{kJ} goes into the bending of the metal of both cars, into heat and into sound. @fig:car-crash-sticky shows the accounts.
:::

::: figure fig:car-crash-sticky {fig=m1-07-car-crash-sticky width=1}
The collision of @ex:sticky-cars. Left: the car of \qty{1200}{kg} at \qty{15.0}{m/s} and the parked car before the collision, and the two locked cars at \qty{6.67}{m/s} after it. Right: bars of the momentum and of the kinetic energy before and after. The momentum bar keeps its height, $\qty{18\,000}{kg m/s}$. The kinetic energy bar falls from \qty{135}{kJ} to \qty{60}{kJ}, and the shaded part, \qty{75}{kJ}, becomes the bending of metal, heat and sound.
:::

The momentum is not lost in a sticky collision. It is the kinetic energy that is lost. Both statements come from the same internal forces: they push equally and oppositely on the two bodies, so their impulses cancel. But the bodies move through different distances while they push, and they bend, so the works of the forces do not cancel.

## Elastic collisions

In an elastic collision the kinetic energy gives the second equation. We look for the velocities after the collision.

::: derivation der:elastic-1d (The elastic collision in one dimension)
Write @eq:momentum-1d and the equality of the kinetic energies with the terms of each body on one side:
$$ m_1 (v_{1\mathrm{i}} - v_{1\mathrm{f}}) = m_2 (v_{2\mathrm{f}} - v_{2\mathrm{i}}) , $$
$$ m_1 (v_{1\mathrm{i}}^2 - v_{1\mathrm{f}}^2) = m_2 (v_{2\mathrm{f}}^2 - v_{2\mathrm{i}}^2) . $$
Factor the differences of squares in the second line: $m_1 (v_{1\mathrm{i}} - v_{1\mathrm{f}})(v_{1\mathrm{i}} + v_{1\mathrm{f}}) = m_2 (v_{2\mathrm{f}} - v_{2\mathrm{i}})(v_{2\mathrm{f}} + v_{2\mathrm{i}})$. One solution is $v_{1\mathrm{f}} = v_{1\mathrm{i}}$ and $v_{2\mathrm{f}} = v_{2\mathrm{i}}$: the bodies miss each other. For each other solution, divide the second line by the first. This gives $v_{1\mathrm{i}} + v_{1\mathrm{f}} = v_{2\mathrm{f}} + v_{2\mathrm{i}}$, or
$$ v_{2\mathrm{f}} - v_{1\mathrm{f}} = -(v_{2\mathrm{i}} - v_{1\mathrm{i}}) . $$ {#eq:relative-velocity-reverses}
This equation is linear. Together with @eq:momentum-1d it gives one solution:
$$ v_{1\mathrm{f}} = \frac{(m_1 - m_2)\,v_{1\mathrm{i}} + 2m_2 v_{2\mathrm{i}}}{m_1 + m_2} , \qquad v_{2\mathrm{f}} = \frac{(m_2 - m_1)\,v_{2\mathrm{i}} + 2m_1 v_{1\mathrm{i}}}{m_1 + m_2} . $$ {#eq:elastic-1d}
So the two conservation laws have exactly two solutions: the bodies miss, or they collide as @eq:elastic-1d says.
:::

::: lean der:elastic-1d
Lean checks the result of this derivation on a line, for masses $m_1 > 0$ and $m_2 > 0$. The final velocities have the momentum and the kinetic energy of the start if and only if $v_{1\mathrm{f}} = v_{1\mathrm{i}}$ and $v_{2\mathrm{f}} = v_{2\mathrm{i}}$, or the final velocities are those of @eq:elastic-1d. So in Lean too the two conservation laws have exactly two solutions, and both solutions obey the two laws.
:::

@eq:relative-velocity-reverses is the form to remember. In an elastic collision the relative velocity of the bodies reverses: they move apart after the collision as fast as they came together before it. @fig:relative-velocity-reverses shows this on a graph of position against time.

@fig:elastic-energy-ellipse shows the two solutions as a picture. Each pair of final velocities $(v_{1\mathrm{f}}, v_{2\mathrm{f}})$ is a point of a plane. The momentum law allows the points of a straight line, and the energy law allows the points of an ellipse. The line cuts the ellipse in two points. One is the start, and the other is the result of the collision.

::: figure fig:elastic-energy-ellipse {fig=m1-07-elastic-energy-ellipse width=1}
The plane of the final velocities for a cart of \qty{2.0}{kg} at \qty{3.0}{m/s} that hits a cart of \qty{1.0}{kg} at rest. The points on the straight line have the momentum of the start, $\qty{6.0}{kg m/s}$. The points on the ellipse have its kinetic energy, \qty{9.0}{J}. The line cuts the ellipse at $(3.0, 0)$, where the carts miss each other, and at $(1.0, 4.0)$, the result of the elastic collision. The point $(2.0, 2.0)$ inside the ellipse is the perfectly inelastic collision, with less kinetic energy.
:::

::: example ex:elastic-two-carts (An elastic collision of two carts)
A cart of \qty{2.0}{kg} moves at \qty{3.0}{m/s} and hits a cart of \qty{1.0}{kg} at rest. The bumpers have springs, and the collision is elastic. Find the velocities after the collision.

*Estimate.* The first cart is heavier, so it keeps moving forward, but slower. The light cart moves off faster than the heavy one came, because the relative velocity reverses.

*Solution.* With $v_{2\mathrm{i}} = 0$, @eq:elastic-1d gives
$$ v_{1\mathrm{f}} = \frac{2.0 - 1.0}{2.0 + 1.0} \times 3.0\,\mathrm{m/s} = \qty{1.0}{m/s} , \qquad v_{2\mathrm{f}} = \frac{2 \times 2.0}{2.0 + 1.0} \times 3.0\,\mathrm{m/s} = \qty{4.0}{m/s} . $$

*Check.* The momentum is $\qty{6.0}{kg m/s}$ before and $(2.0 \times 1.0 + 1.0 \times 4.0)\,\mathrm{kg\,m/s} = \qty{6.0}{kg m/s}$ after. The kinetic energy is \qty{9.0}{J} before and $(1.0 + 8.0)\,\mathrm{J} = \qty{9.0}{J}$ after. The relative velocity is $-\qty{3.0}{m/s}$ before and $+\qty{3.0}{m/s}$ after. @fig:elastic-example-bars shows the shares.
:::

::: figure fig:elastic-example-bars {fig=m1-07-elastic-example-bars width=1}
The momentum and the kinetic energy of the two carts of @ex:elastic-two-carts, before and after the collision. Each bar is split into the share of cart 1 and the share of cart 2. The heavy cart gives $\qty{4.0}{kg m/s}$ of its momentum and \qty{8.0}{J} of its kinetic energy to the light cart. The totals do not change.
:::

::: figure fig:relative-velocity-reverses {fig=m1-07-relative-velocity-reverses width=1}
The positions of the carts of @ex:elastic-two-carts against time. Before the collision the gap between the carts closes at \qty{3.0}{m/s}. After it the gap opens at \qty{3.0}{m/s}. The dashed line is the centre of mass, which moves at \qty{2.0}{m/s} all the time.
:::

## Three special cases

Put $v_{2\mathrm{i}} = 0$ in @eq:elastic-1d. With the mass ratio $q = m_2/m_1$,
$$ \frac{v_{1\mathrm{f}}}{v_{1\mathrm{i}}} = \frac{1 - q}{1 + q} , \qquad \frac{v_{2\mathrm{f}}}{v_{1\mathrm{i}}} = \frac{2}{1 + q} . $$ {#eq:elastic-at-rest}
@fig:elastic-1d-solution plots both. Three cases are worth remembering.

- *Equal masses*, $q = 1$. The moving body stops, and the body at rest moves off with the full velocity. The bodies exchange their velocities. A head-on hit in billiards and the clicks of [Newton's cradle]{.idx} work this way.
- *A heavy body hits a light one*, $q \to 0$. The heavy body goes on almost as before, and the light body moves off at almost $2v_{1\mathrm{i}}$. A bowling ball that hits a ping pong ball at rest sends it off at almost twice the speed of the bowling ball.
- *A light body hits a heavy one*, $q \to \infty$. The heavy body hardly moves, and the light body bounces back with almost its full speed. A ball that hits a wall does this.

::: figure fig:elastic-1d-solution {fig=m1-07-elastic-1d-solution width=1 interactive=elastic-1d-solution}
The velocities after an elastic collision, in units of the velocity $v_{1\mathrm{i}}$ of body 1, when body 2 is at rest before it. The mass ratio $m_2/m_1$ is on a log scale. Body 1 goes on for $m_2 < m_1$, stops for equal masses, and bounces back for $m_2 > m_1$. Body 2 always moves forward, at between 0 and twice $v_{1\mathrm{i}}$.
:::

In an elastic collision, a heavier body that hits a lighter one at rest always keeps moving forward, but a lighter one bounces back. So the heavy body does not "win" by pushing harder. The forces on the two bodies are equal and opposite at each instant. Only their accelerations differ.

::: check chk:collisions-1d
1. A cart of \qty{2.0}{kg} at \qty{3.0}{m/s} hits a cart of \qty{1.0}{kg} at rest, and the two stick. Find their speed after the collision and the kinetic energy that the collision turns into other forms.
2. A ball of \qty{0.10}{kg} at \qty{4.0}{m/s} hits a ball of the same mass at rest, head on. The collision is elastic. What are the velocities after it?
3. Two bodies move toward each other with a relative speed of \qty{5.0}{m/s} and collide elastically. How fast do they move apart?
4. A ping pong ball hits a bowling ball at rest head on, at \qty{10}{m/s}, and the collision is elastic. About how fast does the ping pong ball bounce back?
:::
