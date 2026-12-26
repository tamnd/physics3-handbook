---
title: Momentum
---

A shopping trolley rolls slowly toward you, and one hand stops it. A loaded truck at the same slow speed would push you along with it. A tennis ball thrown gently is easy to catch, but the same ball from a fast serve stings the hand. To stop a body, you must deal with its mass and its velocity together, and physics joins the two in one quantity.

## Mass times velocity

The **momentum** of a body is its mass times its velocity:
$$ \mathbf{p} = m \mathbf{v} . $$ {#eq:imp-momentum}
The mass is a positive number, so the momentum is a vector in the direction of the velocity, and its size is $p = m v$. The unit is the kilogram times the metre per second, kg m/s, and it has no name of its own. The figures of this chapter draw a momentum as an arrow with a hollow head, in a second colour. A velocity stays an open arrow, as in earlier chapters.

::: example ex:imp-car (The momentum of a car)
A car of \qty{1500}{kg} drives to the right along a straight road at \qty{20}{m/s}, as the left car in @fig:imp-line. Find its momentum.

Inputs: $m = \qty{1500}{kg}$; $v = \qty{20}{m/s}$, to the right.

Estimate: 1000 kg at 20 m/s would give 20 000 kg m/s, so the answer is a little more than that.

*The size.* By @eq:imp-momentum,
$$ p = m v = \qty{1500}{kg} \times \qty{20}{m/s} = \qty{30000}{kg m/s} . $$
The momentum points to the right, the same way as the velocity.

Units: $\mathrm{kg} \times \mathrm{m/s} = \mathrm{kg\,m/s}$.

Check: a car at rest has $v = 0$, so its momentum is zero. With twice the speed or twice the mass, the momentum doubles.
:::

## A sign on a line

When a body moves along a line, choose one direction as positive, and say which one. Then the velocity has a sign, as in @sec:vel-average, and so does the momentum. The product $p = m v$ is positive for a body that moves the positive way and negative for a body that moves the other way. The sign gives the direction, and the size of $p$ gives the length of the arrow. In this chapter a momentum on a line always carries its sign.

::: example ex:imp-signs (Two cars on one road)
In @fig:imp-line the positive direction is to the right. The car of @ex:imp-car moves to the right at \qty{20}{m/s}. A car of \qty{1200}{kg} moves to the left at \qty{15}{m/s}. Find the momentum of each car, with its sign.

Inputs: the masses and the velocities of the two cars, with the positive direction to the right.

Estimate: the second car is a little lighter and slower, so its momentum is a little more than half the size of the first. It points the other way.

*The car that moves to the right.* With $m = \qty{1500}{kg}$ and $v = \qty{20}{m/s}$,
$$ p = m v = \qty{30000}{kg m/s} . $$

*The car that moves to the left.* With $m = \qty{1200}{kg}$ and $v = \qty{-15}{m/s}$,
$$ p = m v = \qty{1200}{kg} \times (\qty{-15}{m/s}) = \qty{-18000}{kg m/s} . $$

Units: kg m/s for both.

Check: the two momenta have opposite signs, because the cars move opposite ways. The ratio of their sizes is $18000 / 30000 = 0.6$, a little more than half, as estimated.
:::

::: figure fig:imp-line {fig=s15-06-line width=0.9}
Two cars on a straight road, with the positive direction to the right. Each velocity is an open arrow, and each momentum is an arrow with a hollow head. The momentum of the car that moves to the left is negative.
:::

## A truck, a car and a bullet

Which has more momentum, a slow truck or a fast bullet? The mass and the speed both count, so a large mass does not win by itself, and neither does a large speed.

::: example ex:imp-truck-bullet (A truck, a car and a bullet)
A loaded truck of \qty{12000}{kg} rolls at \qty{1.5}{m/s}, about the pace of a walk. A bullet of \qty{10}{g} flies at \qty{400}{m/s}. These are typical values, not measured ones. Compare their momenta with the momentum of the car of @ex:imp-car, @fig:imp-arrows.

Inputs: the truck has $m = \qty{12000}{kg}$ and $v = \qty{1.5}{m/s}$; the bullet has $m = \qty{0.010}{kg}$ and $v = \qty{400}{m/s}$.

Estimate: the truck has about 10 000 kg times 2 m/s, some 20 000 kg m/s. The bullet has about 0.01 kg times 400 m/s, a few kg m/s.

*The truck.* With $m = \qty{12000}{kg}$ and $v = \qty{1.5}{m/s}$,
$$ p = m v = \qty{12000}{kg} \times \qty{1.5}{m/s} = \qty{18000}{kg m/s} . $$

*The bullet.* With $m = \qty{0.010}{kg}$ and $v = \qty{400}{m/s}$,
$$ p = m v = \qty{0.010}{kg} \times \qty{400}{m/s} = \qty{4.0}{kg m/s} . $$

The truck has $18000 / 4.0 = 4500$ times the momentum of the bullet. The car of @ex:imp-car, with \qty{30000}{kg m/s}, has more than either of them.

Units: the mass of the bullet must be in kilograms, \qty{10}{g} = \qty{0.010}{kg}.

Check: the bullet is about 270 times as fast as the truck. The truck has more than a million times the mass of the bullet, so the truck must win.
:::

::: figure fig:imp-arrows {fig=s15-06-arrows width=0.9}
A truck, a car and a bullet, with their momenta drawn to one scale. The slow truck has less momentum than the car, and the momentum of the bullet is too small to draw. The velocity arrows are not to scale.
:::

Momentum grows in step with the speed, but kinetic energy grows with the square of the speed, @eq:kpe-kinetic. So momentum and kinetic energy are different quantities, with different units. One body can have more momentum than another and still have less kinetic energy.

## Newton's form of the second law

Newton did not write his second law as $F_\text{net} = m a$. He stated it with momentum [@urone2022, Section 8.1]. In his form, the net force on a body equals its change of momentum divided by the time of the change:
$$ F_\text{net} = \frac{\Delta p}{\Delta t} . $$ {#eq:imp-newton}
Here $\Delta p = p_\text{final} - p_\text{initial}$ is the change of momentum in the time $\Delta t$. The law gives the rate at which the momentum changes (math3:S9, Chapter 4). If the force changes during $\Delta t$, @eq:imp-newton gives the mean net force, as $\Delta v / \Delta t$ gives the mean acceleration. In vector form, $\mathbf{F}_\text{net} = \Delta\mathbf{p} / \Delta t$, so the change of momentum points the same way as the net force.

::: derivation der:imp-newton (The two forms agree)
Let the mass $m$ of the body stay the same. Then $\Delta p = m v_\text{final} - m v_\text{initial} = m \Delta v$. Divide both sides by $\Delta t$; by @eq:acc-definition, $\Delta v / \Delta t = a$, so $\Delta p / \Delta t = m a$, and @eq:imp-newton becomes @eq:snd-second-law.
:::

So the two forms say the same thing when the mass stays the same, as it does for every body in this chapter. The form with momentum leads to impulse in @sec:imp-impulse.

::: example ex:imp-newton (A car speeds up)
A car of \qty{1200}{kg} speeds up from \qty{10}{m/s} to \qty{25}{m/s} in \qty{6.0}{s} on a straight road, @fig:imp-newton. The positive direction is forward. Find the mean net force on the car.

Inputs: $m = \qty{1200}{kg}$; $v_\text{initial} = \qty{10}{m/s}$; $v_\text{final} = \qty{25}{m/s}$; $\Delta t = \qty{6.0}{s}$.

Estimate: in 6 s the momentum grows by about 1000 kg times 15 m/s, so the force is about 15 000 / 6 = 2500 N.

*The change of momentum.*
$$ \Delta p = m (v_\text{final} - v_\text{initial}) = \qty{1200}{kg} \times \qty{15}{m/s} = \qty{18000}{kg m/s} . $$

*The net force.* By @eq:imp-newton,
$$ F_\text{net} = \frac{\Delta p}{\Delta t} = \frac{\qty{18000}{kg m/s}}{\qty{6.0}{s}} = \qty{3000}{N} . $$
It is positive, so it points forward.

Units: $(\mathrm{kg\,m/s}) / \mathrm{s} = \mathrm{kg\,m/s^2} = \mathrm{N}$.

Check: the acceleration is $a = (v_\text{final} - v_\text{initial}) / \Delta t = \qty{2.5}{m/s^2}$, and @eq:snd-second-law gives $F_\text{net} = m a = \qty{3000}{N}$ too. If the speed did not change, $\Delta p$ would be zero, and so would the net force.
:::

::: figure fig:imp-newton {fig=s15-06-newton width=0.8}
The car of @ex:imp-newton at the start and at the end of the six seconds, with its momentum arrows. The change of momentum, drawn from the tip of the first arrow, points forward, the same way as the net force.
:::

Chapter 7 comes back to momentum, when two bodies push on each other in a collision and their total momentum stays the same.

::: check chk:imp-momentum
1. Find the momentum of a runner of \qty{60}{kg} who runs at \qty{5.0}{m/s}.
2. East is the positive direction. A ball of \qty{0.40}{kg} moves west at \qty{10}{m/s}. Give its momentum with its sign.
3. A cyclist and her bicycle have a mass of \qty{80}{kg} and move at \qty{6.0}{m/s}. At what speed does a car of \qty{1200}{kg} have the same momentum?
4. Two balls have the same momentum, and one has twice the mass of the other. Compare their speeds. Which ball has more kinetic energy?
5. The net force on a cart changes its momentum by \qty{12}{kg m/s} in \qty{3.0}{s}. Find the mean net force.
:::
