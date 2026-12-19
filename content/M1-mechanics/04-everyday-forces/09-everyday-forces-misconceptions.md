---
title: Misconceptions about everyday forces
---

The forces of this chapter are the forces of daily life, and daily life gives each of them a picture that is often wrong. Studies of students in first courses on mechanics found ideas like the ones below, and found that many of them survive the course [@clement1982; @halloun1985]. Each box names the idea, says why it fails and points to the place where the text settles it.

::: misconception mis:normal-equals-weight (The normal force always equals the weight)
"The table pushes up with $mg$, because the book weighs $mg$." This holds only for a body at rest or at constant velocity on a level surface, with no other vertical force. The normal force has no formula of its own. It takes the value that keeps the body from moving into the surface, and you find it from Newton's second law. @fig:misconception-normal-equals-weight shows three bodies of 1.0 kg with the same weight and three different normal forces. A hand that presses down makes $F_N$ larger than the weight. On a slope $F_N = mg\cos\theta$ is smaller. In a lift that speeds up on its way up, $F_N = m(g + a_y)$ is larger, by @eq:apparent-weight. See @sec:weight-and-normal-force and @fig:normal-adjusts.
:::

::: figure fig:misconception-normal-equals-weight {fig=m1-04-misconception-normal-equals-weight width=1.0}
<!-- phb:allow U008 9.81 N is the weight of a body of 1.0 kg, not the constant g -->
Three bodies of 1.0 kg, each with the weight $F_g = \qty{9.81}{N}$, drawn to one scale. (a) A book at rest on a table, pressed down by a hand with 5.0 N: $F_N = \qty{14.81}{N}$. (b) A block at rest on a slope of 30°: $F_N = mg\cos 30° = \qty{8.50}{N}$, and static friction holds it along the slope. (c) A parcel on the floor of a lift that accelerates upward at $\qty{2.0}{m/s^2}$: $F_N = \qty{11.81}{N}$.
:::

::: misconception mis:friction-opposes-motion (Friction always opposes the motion of the body)
"Friction always acts backward, against the motion." Friction opposes the slip between two surfaces, not the motion of the body. Look at a box of 20 kg on the bed of a truck that speeds up at $\qty{1.5}{m/s^2}$, in @fig:misconception-friction-opposes-motion. The box speeds up with the truck, so a forward force of $\qty{20}{kg} \times \qty{1.5}{m/s^2} = \qty{30}{N}$ must act on it. The only horizontal force on the box is static friction from the bed, so friction points forward, in the direction of the motion. Without it the bed would slide forward under the box. With $\mu_s = 0.40$ the box stays in place up to an acceleration of $\mu_s g = \qty{3.9}{m/s^2}$. The same holds for your foot when you walk and for the tyres of a car that speeds up. See @sec:friction.
:::

::: figure fig:misconception-friction-opposes-motion {fig=m1-04-misconception-friction-opposes-motion width=1.0}
(a) A box of 20 kg on the bed of a truck that speeds up to the right at $\qty{1.5}{m/s^2}$; the box does not slide on the bed. (b) The free-body diagram of the box: the weight, the normal force of the bed, and the static friction $F_{f,s} = \qty{30}{N}$, which points forward, in the direction of the motion and of the acceleration.
:::

::: misconception mis:friction-area (Friction grows with the area of contact)
"A wide tyre or a brick on its large face grips better, because more surface touches." Dry friction, $F_{f,k} = \mu_k F_N$ or at most $\mu_s F_N$, does not depend on the apparent area. The real contact is made at the tips of small bumps, and the real area of contact grows with the load, not with the apparent area. A larger face spreads the same load over more bumps, and each bump presses less. @fig:friction-area shows the brick on two faces with the same friction. A tyre is a different case: rubber does not follow the model of dry friction, as @sec:friction explains.
:::

::: misconception mis:heavy-slides-faster (A heavier body slides down a slope faster)
"A heavy crate slides down the ramp faster than a light one." On a slope without friction, $a = g\sin\theta$. With kinetic friction, $a = g(\sin\theta - \mu_k\cos\theta)$, by @eq:slope-friction. The mass is in none of these. A heavier body has a larger pull down the slope, but also a larger normal force and so a larger friction, and a larger mass to accelerate, and the three grow in the same ratio. The idea has a true source in air: at high speed the drag does not grow with the mass, so a heavy body of the same shape has a larger terminal speed, by @eq:terminal-speed. That is an effect of drag, not of friction. See @sec:slopes and @sec:drag.
:::

::: misconception mis:centrifugal-force (A body in circular motion feels an outward force)
"In a sharp curve a force throws you outward against the door." Seen from the road, which is an inertial frame, no force pushes you outward. Your body tends to go on in a straight line, by the first law, while the car turns under you. The door then pushes you inward, toward the centre of the curve, and this inward push is the net force that makes you follow the curve. In the free-body diagram of a body in circular motion, the net force points toward the centre and has the size $mv^2/r$. There is no outward force to add. An outward "centrifugal force" appears only in the frame that turns with the car, as an inertial force, and Chapter 13 treats it there. See @sec:forces-in-circles.
:::

::: misconception mis:pulley-same-tension (The tension is the same on both sides of any pulley)
"A rope over a pulley has one tension everywhere." This is true for an ideal pulley, with no mass and no friction, and an ideal rope. A real pulley has mass. To make it turn faster, the rope must pull harder on one side than on the other, and the difference of the two tensions sets how fast the turning speeds up. A pulley with friction in its axle needs a difference of tensions even at a constant speed. A rope that grips a fixed post is the extreme case: the tensions on the two sides differ by the factor $e^{\mu_s\theta}$ of @eq:capstan. See @sec:tension; Chapter 8 finds the tensions on a pulley that has mass.
:::
