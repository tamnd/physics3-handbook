---
title: Mechanical energy
---

Watch a skateboarder roll down one side of a half-pipe and up the other. On the way down she loses height and gains speed. On the way up she trades the speed back for height, and she rises almost to the level where she started. Something stays the same through the trade, and this section names it and states when it stays the same.

## The energy of a system

Chapter 3 gave three stores of energy. A moving body has kinetic energy $K$. A raised body has gravitational potential energy $U_g$, and a stretched spring has elastic energy $U_s$. Each energy belongs to a system that you name. For a cart on a track, the system is the cart and the Earth, since $U_g$ belongs to the two together (@sec:kpe-gravity). If a spring pushes the cart, the spring joins the system too.

The **mechanical energy** of a system is the sum of its kinetic energy and its potential energies:
$$ E = K + U_g + U_s . $$ {#eq:cen-mechanical}

Write $U = U_g + U_s$ for the sum of the potential energies of the system. Each term is in joules, so $E$ is in joules. A store that the system does not have counts as zero: a cart with no spring has $U_s = 0$. The value of $U_g$ depends on the level of zero that you choose. So the value of $E$ depends on it too, but its changes do not.

## When the sum stays the same

Gravity does work on the skateboarder, and that work changes her kinetic energy. Chapter 3 also wrote the same work as a change of potential energy. Put the two together, and you get a rule for the sum.

::: derivation der:cen-mechanical (The mechanical energy stays the same)
Let gravity and a spring be the only forces that do work on a body between two moments, 1 and 2. The work-energy theorem, @eq:kpe-work-energy, says that $W_\text{net} = \Delta K$. Here the net work is the work of gravity plus the work of the spring. By @eq:kpe-work-gravity, $W_g = -\Delta U_g$. A spring that relaxes does positive work, and its elastic energy falls by the same amount (@sec:kpe-springs). So its work is $-\Delta U_s$. Then
$$ -\Delta U_g - \Delta U_s = \Delta K , \qquad \text{so} \qquad \Delta K + \Delta U_g + \Delta U_s = 0 . $$
The change of $E$ is zero, so $E$ has the same value at moment 2 as at moment 1.
:::

::: law law:cen-mechanical (Conservation of mechanical energy) {evidence=lab:cen-track lean="none: it follows in one line from the work-energy theorem and the potential energies of Chapter 3; the evidence is the pendulum of the lab and every swing and slide with little friction"}
When only gravity and springs inside a system do work, the mechanical energy of the system stays the same. Between any two moments 1 and 2 of the motion,
$$ K_1 + U_1 = K_2 + U_2 . $$ {#eq:cen-conservation}
:::

This rule is the **conservation of mechanical energy**. The subscript 1 marks the first moment, and 2 marks the second; you choose both. The rule says nothing about the path between them, but read its condition with care.

- Gravity and springs may do work, if they are inside the system. Their work is already in the equation, as the change of $U$. Do not count it a second time.
- Other forces may act if they do no work. The normal force of a smooth fixed track is perpendicular to the motion at every point, so its work is zero (@sec:wrk-angle). The tension of a pendulum string acts in the same way, @sec:cen-pendulum.
- Friction, drag and pushes from outside the system break the rule. Kinetic friction does negative work, and the energy that it takes becomes thermal energy, @sec:cen-friction. A hand or a motor that pushes adds energy to the system.

@fig:cen-condition shows the two cases for a cart on a curved track.

::: figure fig:cen-condition {fig=s15-04-condition width=1}
The forces on a cart on a curved track, with the velocity of the cart as an open arrow. (a) On a smooth track, the normal force makes a right angle with the velocity, so it does no work. Only the weight does work. (b) On a rough track, friction acts back along the track and does negative work.
:::

## A slide

How fast is a child at the bottom of a playground slide? If the slide is smooth enough, the rule needs only the height to give the answer.

::: example ex:cen-slide (The speed at the bottom of a slide)
A child of \qty{25}{kg} slides from rest down a slide \qty{3.0}{m} high, @fig:cen-ex-slide. Friction and drag are too small to count. Find the speed of the child at the bottom.

Inputs: $m = \qty{25}{kg}$; $h = \qty{3.0}{m}$, the drop from the top to the bottom; $v_1 = 0$; $g = \const{g}$.

Estimate: with $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 3 = 60$ in SI units. Since $8^2 = 64$, the speed is a little under \qty{8}{m/s}.

*The system and the moments.* The system is the child and the Earth, with the level of zero at the bottom of the slide. Moment 1 is at the top and moment 2 at the bottom, and only gravity does work, so @eq:cen-conservation holds.

*The energies.* At the top $K_1 = 0$ and
$$ U_1 = m g h = \qty{25}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{735.75}{J} . $$
At the bottom $U_2 = 0$, so $K_2 = U_1 = \qty{735.75}{J}$.

*The speed.* From $\frac{1}{2} m v_2^2 = m g h$, the mass cancels, and
$$ v_2 = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{3.0}{m}} = \qty{7.6720}{m/s} \approx \qty{7.67}{m/s} . $$

Units: the square root of $\mathrm{m/s^2}$ times $\mathrm{m}$ is $\mathrm{m/s}$.

Check: a drop of zero height gives zero speed. The result is the speed after a free fall of \qty{3.0}{m}, @eq:ffa-fall-speed, and it agrees with the estimate.
:::

::: figure fig:cen-ex-slide {fig=s15-04-ex-slide width=1}
The child of @ex:cen-slide at rest at the top of the slide, drawn dashed, and at the bottom. The level of zero is at the bottom. The bars show the energies at the top and at the bottom. The bar of $E_\text{th}$, thermal energy, stays empty, since nothing rubs.
:::

## Any shape, any mass

The shape of the slide did not enter the working, since on any smooth shape the normal force does no work. The work of gravity depends only on the drop, as the ramps of @ex:wrk-ramps showed. So every smooth slide with a drop of \qty{3.0}{m} gives \qty{7.67}{m/s} at the bottom, @fig:cen-shapes.

::: figure fig:cen-shapes {fig=s15-04-shapes width=1}
Three smooth slides with the same drop. (a) A straight slide. (b) A slide that is steep at the top. (c) A slide that starts gently. The open arrows show the same speed at the bottom of each slide.
:::

The mass dropped out too. An adult on the same smooth slide reaches the same speed as the child, with twice the kinetic energy if twice the mass. The slides do take different times, and the one that is steep at the top wins. Energy gives speeds, but not times, as @sec:cen-choosing shows.

A spring fits into the same bookkeeping, as the ball that a spring launched up into the air in @sec:kpe-bar-charts showed. In each of its bar charts, $K + U_g + U_s$ kept the same total.

::: check chk:cen-mechanical
1. Name the stores in the mechanical energy of a system of a ball, a spring and the Earth.
2. A cart of \qty{0.50}{kg} moves at \qty{2.0}{m/s}, \qty{0.30}{m} above the level of zero. Find its mechanical energy.
3. Does the normal force of a smooth fixed track do work on a cart that runs along it? Give the reason.
4. A smooth slide is \qty{5.0}{m} high. Find the speed at the bottom of a child who starts from rest at the top.
5. Two children of \qty{20}{kg} and \qty{40}{kg} go down the same smooth slide from rest. Compare their speeds and their kinetic energies at the bottom.
:::
