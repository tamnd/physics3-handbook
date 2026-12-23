---
title: Work at an angle
---

The rope of the sledge in @ex:fan-sledge pulls at \qty{30}{°} above the snow, and the sledge moves along the snow. The pull and the motion are neither in line nor at right angles. @sec:wrk-force-and-distance gave the work for these two cases only. How much of the pull does work?

## The component along the motion

Split the force into two components, as in @sec:fan-components, @fig:wrk-angle. One component lies along the displacement, and the other lies across it. Let $\theta$ be the angle between the force and the displacement. The component along the displacement is $F\cos\theta$, and it does work as in @eq:wrk-along. The component across the displacement does no work, as the push of the porter on the flat showed. So the work of the force is
$$ W = F d\cos\theta . $$ {#eq:wrk-angle}

The rule holds for a force that stays the same in size and direction while its point moves along a straight line. The angle $\theta$ is measured between the force and the displacement, not from the horizontal. For the sledge on level snow the two angles are the same, but on a slope they differ.

::: figure fig:wrk-angle {fig=s15-02-angle width=0.9 interactive=wrk-angle}
A force $F$ pulls a box at the angle $\theta$ to its displacement $d$. The dashed arrows are the components of the force along the displacement, $F\cos\theta$, and across it. Only the component along the displacement does work.
:::

In the moving version of @fig:wrk-angle, one slider turns the pull from \qty{0}{°} to \qty{180}{°}, and another sets its size. The component along the motion and the work change with them. The work falls to zero at \qty{90}{°} and becomes negative beyond it.

@eq:wrk-angle has a second reading, if you group it as $W = F\,(d\cos\theta)$. Then $d\cos\theta$ is the component of the displacement along the force. So the work is also the force times the distance moved along the force. The two readings always give the same number, so pick the one that makes the sum easier.

::: example ex:wrk-stairs (The porter on the stairs)
The porter of @fig:wrk-opening climbs a flight of stairs at a steady pace, with the bag of \qty{15}{kg}. The stairs rise \qty{6.0}{m} over a run of \qty{9.0}{m}, @fig:wrk-stairs. Find the work of his push on the bag.

Inputs: $m = \qty{15}{kg}$; rise \qty{6.0}{m}; run \qty{9.0}{m}; $g = \const{g}$.

Estimate: the push is about \qty{150}{N} up, and the bag rises \qty{6}{m}, so the work is about \qty{900}{J}.

*The force.* The bag moves at a steady speed, so the push of the hand equals the weight, straight up:
$$ F = m g = \qty{147.15}{N} . $$

*The displacement.* By Pythagoras, the bag moves
$$ d = \sqrt{(\qty{9.0}{m})^2 + (\qty{6.0}{m})^2} = \qty{10.817}{m} . $$
The angle between the vertical push and the slanted displacement has the tangent $9.0 / 6.0$, so $\theta = \qty{56.31}{°}$.

*The work.* By @eq:wrk-angle,
$$ W = F d\cos\theta = \qty{147.15}{N} \times \qty{10.817}{m} \times \cos\qty{56.31}{°} = \qty{882.9}{J} \approx \qty{883}{J} . $$

Units: $\cos\theta$ has no unit, so the work is in newton metres, that is joules.

Check: the second reading is shorter, since the component of the displacement along the push is $d\cos\theta = \qty{6.0}{m}$, the rise. So $W = \qty{147.15}{N} \times \qty{6.0}{m} = \qty{882.9}{J}$, the same number. On the flat the porter did no work on the bag, and on the stairs he did \qty{883}{J}.
:::

::: figure fig:wrk-stairs {fig=s15-02-stairs width=0.9}
The bag of @ex:wrk-stairs carried up the stairs. The solid arrow is the upward push of the hand. The open arrow is the displacement of the bag, at the angle $\theta$ to the push. The dashed line marks the component of the displacement along the push: the rise of \qty{6.0}{m}.
:::

## Positive, zero and negative work

The cosine of an angle between \qty{0}{°} and \qty{90}{°} is positive, and at \qty{90}{°} it is zero. Beyond \qty{90}{°}, up to \qty{180}{°}, a calculator set to degrees gives a negative cosine: $\cos\qty{120}{°} = -0.5$ and $\cos\qty{180}{°} = -1$ (math3:S19, Chapter 5). So @eq:wrk-angle gives three kinds of work, @fig:wrk-signs.

- For $\theta$ less than \qty{90}{°}, the work is positive. The force helps the motion along, like a pull on a sledge.
- For $\theta = \qty{90}{°}$, the work is zero. The force acts across the motion, like the push of the porter on the flat.
- For $\theta$ more than \qty{90}{°}, the force does **negative work**. It acts against the motion, like a hand that slows a rolling ball.

::: figure fig:wrk-signs {fig=s15-02-signs width=1}
The sign of the work. In each part the open arrow is the displacement of the box and the solid arrow is a force on it. (a) The force at \qty{30}{°} to the displacement: positive work. (b) The force at \qty{90}{°}: zero work. (c) The force at \qty{150}{°}: negative work.
:::

What does the sign of a work mean? It tells whether a force helps the motion or works against it, not a direction in space. Work has no direction at all: it is a number with a sign, like a temperature, and not a vector like a force. So two works add as plain numbers, with their signs.

## Normal force and friction on a level floor

A box slides along a level floor, and two forces act on it from the floor. Which of them does work on the box? The normal force points straight up, at \qty{90}{°} to the displacement. So the normal force of a level floor does no work on the box. The weight points straight down, also at \qty{90}{°}, and it does no work either.

Kinetic friction acts along the floor, against the motion of the box (@sec:frc-friction). It is at \qty{180}{°} to the displacement, where $\cos\qty{180}{°} = -1$. So the work of kinetic friction on the box is
$$ W_f = -F_{f,k}\,d . $$ {#eq:wrk-friction}

This rule holds for a body that slides over a floor at rest, with $d$ the distance that it slides. The work of friction on the body is then always negative.

::: example ex:wrk-slide (A box that slides to rest)
A box of \qty{5.0}{kg} is given a shove and slides \qty{2.4}{m} along a level floor before it stops, @fig:wrk-ex-slide. The coefficient of kinetic friction is $\mu_k = 0.30$. Find the work of friction on the box while it slides.

Inputs: $m = \qty{5.0}{kg}$; $d = \qty{2.4}{m}$; $\mu_k = 0.30$; $g = \const{g}$.

Estimate: the weight is about \qty{50}{N}, so the friction is about \qty{15}{N}, and the work is about $-\qty{15}{N} \times \qty{2.4}{m} = -\qty{36}{J}$.

*The friction.* On a level floor with no other force across it, the normal force equals the weight, $F_N = m g = \qty{49.05}{N}$. By @eq:frc-kinetic,
$$ F_{f,k} = \mu_k F_N = 0.30 \times \qty{49.05}{N} = \qty{14.715}{N} . $$

*The work.* By @eq:wrk-friction,
$$ W_f = -F_{f,k}\,d = -\qty{14.715}{N} \times \qty{2.4}{m} = -\qty{35.316}{J} \approx -\qty{35.3}{J} . $$

Units: newtons times metres give joules.

Check: the result is close to the estimate, and the sign is negative because friction acts against the motion. The shove before the slide does not count here, since the question asks only about the slide.
:::

::: figure fig:wrk-ex-slide {fig=s15-02-ex-slide width=0.9}
The box of @ex:wrk-slide slides to rest. The open arrow is its displacement of \qty{2.4}{m}, and the solid arrow is the kinetic friction, which points the other way.
:::

## The sledge of Chapter 1

The sledge of @ex:fan-sledge has four forces on it, and each one does its own work. Take the sledge and the child as one body, pulled \qty{50}{m} along level snow, @fig:wrk-sledge-fbd.

::: example ex:wrk-sledge (The work of each force on a sledge)
The sledge and the child have a mass of \qty{25}{kg}. The rope pulls with \qty{120}{N} at \qty{30}{°} above the snow, and $\mu_k = 0.10$. Find the work of each force on the sledge while it moves \qty{50}{m}.

Inputs: $m = \qty{25}{kg}$; $F_T = \qty{120}{N}$; $\theta = \qty{30}{°}$; $\mu_k = 0.10$; $d = \qty{50}{m}$; $g = \const{g}$.

Estimate: most of the pull is forward, about \qty{100}{N}, so the rope does about \qty{5000}{J}. Friction is about \qty{20}{N}, so it does about $-\qty{1000}{J}$.

*The forces.* @ex:fan-sledge found them: $F_g = \qty{245.25}{N}$, $F_N = \qty{185.25}{N}$ and $F_{f,k} = \qty{18.525}{N}$.

*The works.* Each force has its own angle to the displacement, and @eq:wrk-angle gives its work.

| Force | Size (N) | Angle to $d$ | Work (J) |
| --- | --- | --- | --- |
| tension $F_T$ | 120 | \qty{30}{°} | $+5196.15$ |
| kinetic friction $F_{f,k}$ | 18.525 | \qty{180}{°} | $-926.25$ |
| weight $F_g$ | 245.25 | \qty{90}{°} | 0 |
| normal force $F_N$ | 185.25 | \qty{90}{°} | 0 |

So the rope does about \qty{5.20}{kJ} of work on the sledge, and friction does about $-\qty{926}{J}$, while the weight and the normal force do none.

Units: each work is newtons times metres, in joules; \qty{1}{kJ} is \qty{1000}{J}.

Check: the work of the rope is $\qty{120}{N} \times \qty{50}{m} \times 0.866 = \qty{5196}{J}$, less than the \qty{6000}{J} of a rope laid flat along the snow, as it should be.
:::

::: figure fig:wrk-sledge-fbd {fig=s15-02-sledge-fbd width=1}
(a) The sledge of @ex:wrk-sledge pulled \qty{50}{m} over level snow by a rope at \qty{30}{°}. (b) Its free-body diagram, with the forces to scale and the displacement as an open arrow. Look at the angle that each force makes with the displacement.
:::

The rope pulls upward as well as forward, but the sledge does not rise. So the upward component of the pull does no work on the sledge. It still matters, because it lowers the normal force and so the friction, as @sec:fan-pulling-at-an-angle showed.

::: check chk:wrk-angle
1. A rope pulls a crate \qty{20}{m} along a level floor with \qty{60}{N} at \qty{40}{°} above the floor. Find the work of the pull.
2. A force does zero work on a moving body. What is the angle between the force and the displacement?
3. Find the work of a force of \qty{30}{N} on a body that moves \qty{4.0}{m} at \qty{120}{°} to the force.
4. Is work a vector? Give the reason.
5. A hockey puck of \qty{0.17}{kg} slides \qty{12}{m} on ice with $\mu_k = 0.05$. Find the work of friction on it.
:::
