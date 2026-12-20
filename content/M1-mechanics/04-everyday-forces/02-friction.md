---
title: Friction
---

Push a heavy box across the floor. At first nothing happens: you push harder and harder, and the box stays where it is. Then it gives way, and once it moves, a smaller push keeps it moving. The floor exerts a force along its surface that grows with your push, reaches a largest value, and then drops. This force is friction. This section gives a model of it, explains why the model works, and says where it fails.

## Static and kinetic friction

Take the axis $x$ along the floor, and push the box with a horizontal force $\mathbf{F}$. While the box stays at rest, the net force on it is zero. So the floor pulls back on the box with a force $\mathbf{F}_f$ of the same size as your push. This is static friction: it acts between two surfaces that do not slide on each other. Like the normal force, it has no formula of its own. It takes the value that keeps the surfaces from sliding, up to a limit.

@fig:friction-vs-push shows the friction on a box of weight 20 N against the push. The friction follows the push along the line $F_f = F$ up to 10 N. Past that push the box slips, and the friction drops at once to 7 N. It stays at 7 N whatever the push: a larger push gives the box a larger acceleration, not a larger friction.

::: figure fig:friction-vs-push {fig=m1-04-friction-vs-push width=1.0 interactive=friction-vs-push}
(a) The four forces on a box on a level floor: the push $\mathbf{F}$, the friction $\mathbf{F}_f$, the weight and the normal force. (b) The friction against the push, for a box of weight 20 N with $\mu_s = 0.50$ and $\mu_k = 0.35$. At rest, static friction equals the push, up to $\mu_s F_N = \qty{10}{N}$. Then the box slides, and kinetic friction stays at $\mu_k F_N = \qty{7}{N}$. In the moving figure you raise the push and watch the friction follow it.
:::

Measurements on many pairs of dry surfaces show that the largest static friction and the kinetic friction are both close to proportional to the normal force. They depend on the two materials and on the state of their surfaces, but not on the area of contact or, to a first approximation, on the speed of sliding. These facts make a model.

::: model mod:dry-friction (Dry friction) {lean="none: an empirical model of dry friction; the evidence is the tilt lab lab:friction-tilt"}
Assumptions: two dry, solid surfaces press on each other with the normal force $F_N$; the materials do not change while they slide.

**Static friction** acts while the surfaces do not slide on each other. It points along the surface, against the slip that would start without it, and its size takes any value up to a limit:
$$ F_{f,s} \le \mu_s F_N. $$ {#eq:static-friction}
**Kinetic friction** acts while the surfaces slide. It points along the surface, against the velocity of the sliding, and its size is
$$ F_{f,k} = \mu_k F_N. $$ {#eq:kinetic-friction}
The **coefficients of friction** $\mu_s$ (static) and $\mu_k$ (kinetic) are pure numbers that depend on the pair of surfaces. Usually $\mu_k < \mu_s$.
:::

Note the word "up to" in @eq:static-friction. The equation does not say that $F_{f,s} = \mu_s F_N$. That is true only at the instant before the slip starts. A book at rest on a level table has no friction on it at all, whatever $\mu_s$ is, because nothing tries to make it slide.

Note also the direction. Friction opposes the slip between the two surfaces, not the motion of the body. When you walk, your foot pushes back on the floor, and static friction of the floor pushes your foot forward. When a truck speeds up, friction of the truck bed pushes a box in it forward, in the direction of its motion. The misconceptions of Section 4.9 come back to this.

The coefficients depend on both surfaces and on their state. Dust, water, oil or a fresh polish can change them by a factor of 2 or more. So you cannot look up the $\mu_s$ of your shoes on your kitchen floor in a table. You measure it, as in @lab:friction-tilt.

## Why the area does not matter

The model says that a brick has the same friction on its large face and on its narrow face, as in @fig:friction-area. This seems strange at first. A larger face has more surface in contact, so why is the grip not larger?

::: figure fig:friction-area {fig=m1-04-friction-area width=1.0}
A brick of weight 20 N pulled at a constant speed on a board, with $\mu_k = 0.35$. (a) On its large face. (b) On its narrow face. The spring scale reads 7.0 N both times: the friction does not depend on the area of contact.
:::

The answer is that the area you see is not the area in contact. [Bowden and Tabor]{.idx} showed in the 1940s that a surface that looks flat is rough on the scale of micrometres [@bowden2001]. Two such surfaces touch only at the tips of their highest bumps, as in @fig:rough-contact. The [real area of contact]{.idx} is a small part of the area you see, often much less than 1 percent.

::: figure fig:rough-contact {fig=m1-04-rough-contact width=1.0}
(a) A block on a table. (b) The surface of contact under a microscope, with the heights drawn larger than they are. The two surfaces touch at a few spots, and the gap between them is open everywhere else. The picture is a sketch, not a measured profile.
:::

At each spot the pressure is so large that the tips of the bumps flatten until each spot can carry its share of the load. Twice the load flattens the tips until the real area of contact is twice as large. On the narrow face of the brick, each spot carries more load and grows, but there are fewer spots, and the real area stays the same. Friction is the force needed to shear these spots of contact, so it is proportional to the real area of contact, and through it to the load. It does not depend on the area you see. This picture explains both facts of the model: friction is proportional to $F_N$, and it does not depend on the apparent area.

## The angle of repose

Pour dry sand onto a floor. It forms a cone, and the side of the cone always makes about the same angle with the floor, the angle of repose of the sand. If you pour more sand, the cone grows, but its angle stays, as in @fig:repose-angle.

::: figure fig:repose-angle {fig=m1-04-repose-angle width=0.8}
(a) A pile of dry sand stands at its angle of repose $\theta_r$. (b) The free-body diagram of a grain on the surface of the pile, at the limit of static friction.
:::

A grain on the side of the pile, @fig:repose-angle, has three forces on it: its weight, the normal force and static friction along the slope. Section 4.3 splits the weight into its parts along the slope and across it: $mg\sin\theta$ and $mg\cos\theta$. The grain stays where it is while $mg\sin\theta \le \mu_s\,mg\cos\theta$. At the steepest slope that holds, the two sides are equal, and the mass $m$ and $g$ cancel.

::: definition def:angle-of-repose (Angle of repose)
The **angle of repose** $\theta_r$ of a body on a surface is the steepest angle of the surface at which the body stays at rest. In the model of [dry friction]{.idx key="friction!dry"}
$$ \tan\theta_r = \mu_s. $$ {#eq:repose}
:::

This gives a direct way to measure $\mu_s$: tilt a surface until the body slides, and take the tangent of the angle. The book of @fig:opening-book-on-slope slides at 22°, so $\mu_s = \tan 22° = 0.40$ for the book on that board.

::: example ex:phone-on-book (When a phone slides off a book)
A phone lies on the cover of a book, and $\mu_s = 0.35$ between the phone and the cover. You lift one edge of the book slowly. At what angle does the phone start to slide? Does the answer change for a phone of twice the mass?

@fig:ex-phone-on-book shows the free-body diagram. Take the axis $x$ down the cover and the axis $y$ across it. While the phone stays at rest, the forces along each axis cancel:
$$ F_N = mg\cos\theta, \qquad F_{f,s} = mg\sin\theta. $$
Static friction can hold the phone while $F_{f,s} \le \mu_s F_N$, that is, while $\tan\theta \le \mu_s$. So the phone starts to slide at
$$ \theta = \arctan 0.35 = 19.3°. $$
The mass cancels. A phone of twice the mass has twice the weight, but also twice the normal force and twice the largest friction. It slides at the same angle.
:::

::: figure fig:ex-phone-on-book {fig=m1-04-ex-phone-on-book width=0.8}
@ex:phone-on-book. (a) A phone on the cover of a book tilted at $\theta$. (b) The free-body diagram of the phone, with the axis $x$ down the cover and the axis $y$ across it.
:::

## Where the model fails

The model of dry friction is a good first description for dry metal, wood, stone, plastic and paper. Even there the coefficients are not exact constants. For many materials $\mu_k$ changes by a few hundredths when the speed changes tenfold, and $\mu_s$ grows slowly with the time for which the surfaces rest in contact [@persson2000]. The model fails outright in several cases that matter in daily life and in engineering.

- *Rubber.* A tyre or a shoe sole is soft. It flows into the bumps of the road, and its friction grows with the area of contact and changes with the speed and the temperature. Racing cars use wide tyres for this reason. A friction coefficient of rubber larger than 1 is common.
- *[Stick-slip]{.idx key="stick-slip"}.* For many pairs of surfaces the kinetic friction is larger at small speeds than at larger ones. Then the sliding is not smooth: the surfaces stick, slip, stick again. A violin bow on a string, a squeaking door and chalk on a board work in this way. The same stick-slip, on the scale of a fault in the crust of the Earth, makes earthquakes.
- *[Lubricants]{.idx key="lubricant"}.* A film of oil or water keeps the two surfaces apart. Then friction depends on the speed and on the viscosity of the film, more than on $F_N$. Ice near its melting point is slippery because a thin layer of water or of loose molecules covers it; physicists still study how this layer forms.
- *Clean surfaces in vacuum.* Two clean pieces of the same metal in vacuum can weld where they touch, and $\mu$ can grow far above 1.

In each case the force still acts along the surface and against the slip, but the simple rules @eq:static-friction and @eq:kinetic-friction no longer give its size.

::: check chk:friction
1. A box of 20 kg rests on a level floor, with $\mu_s = 0.50$ and $\mu_k = 0.40$. You push it horizontally with 60 N. Does it move? What is the friction on it?
2. You push the same box with 120 N. Find the friction and the acceleration.
3. A coin on a book starts to slide when the book is tilted at 17°. What is $\mu_s$ between the coin and the book?
4. A car speeds up from rest on a level road. Which way does the friction of the road on the driving wheels point? Which way does the car move?
:::
