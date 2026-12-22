---
title: Friction
---

Push on a heavy box that stands on the floor, gently at first. Nothing happens. Push harder, and at some point the box starts to slide all at once. Once it slides, a smaller push keeps it moving. One force of the floor explains all three things that you feel, and this section builds a model of it.

## A push that does not move the box

The box stays at rest while you push it, so the net force on it is zero (@law:inr-first-law). Some force must point against your push and match it. Only the floor touches the box, so the floor exerts this force, along its surface. It is the friction of the floor, $F_f$. Up and down, the normal force of the floor balances the weight, as in @sec:wgt-normal.

While the box and the floor do not slide over each other, the friction is **static friction**, $F_{f,s}$. Push with \qty{10}{N}, and static friction is \qty{10}{N} the other way. Push with \qty{30}{N}, and it is \qty{30}{N}. Static friction takes the size that keeps the surfaces from sliding, and no more, @fig:frc-push-box. With no push at all there is no static friction: a book at rest on a level table, with nothing else pushing it, feels none.

::: figure fig:frc-push-box {fig=s14-10-push-box width=1 interactive=frc-push-box}
A hand pushes a box along a level floor, with the forces along the floor drawn to the right of the box, to one scale. (a) A small push: the box stays at rest, and the friction of the floor matches the push. (b) A larger push: the friction grows with it and reaches its limit. (c) The box slides: the friction is now smaller than the push. Look at the length of the friction arrow in each panel.
:::

Static friction cannot grow without end. At some push the box starts to slide, so the floor has a largest static friction for this box. This largest value is the **limiting friction**. Experiments with blocks and weights show that it is proportional to the normal force: put a second, equal box on top, and the limit doubles. So the limit is a number times $F_N$, and the number $\mu_s$ depends on the two surfaces:

$$ F_{f,s} \le \mu_s F_N . $$ {#eq:frc-static}

The rule says two things. Below the limit, static friction is whatever the other forces need, so you find it from the first or the second law, not from $\mu_s F_N$. At the limit, $F_{f,s} = \mu_s F_N$, and any larger push makes the box slide. The direction of static friction is the one that stops the surfaces from sliding. Chapter 8 showed that this can point forward, as at the foot of a walker (@sec:trd-walking, @mis:trd-friction-opposes).

## Kinetic friction

What happens to the friction once the box slides? The floor still pulls back on it along the surface. Friction between surfaces that slide over each other is **kinetic friction**, $F_{f,k}$. It points against the sliding of the box over the floor. For dry surfaces it is nearly the same at any push and any speed, and it is proportional to the normal force:

$$ F_{f,k} = \mu_k F_N . $$ {#eq:frc-kinetic}

The numbers $\mu_s$ and $\mu_k$ are the **coefficients of friction** of the two surfaces, static and kinetic. They are ratios of two forces, so they have no unit. For most pairs of surfaces $\mu_k$ is smaller than $\mu_s$. This is why the box starts with a jerk. At the moment it starts to slide, your push equals the limit, which is larger than the kinetic friction. The net force then speeds the box up, unless you ease off.

@fig:frc-friction-graph puts the whole story on one graph. While the box stays at rest, the friction equals the push, so the graph is a straight line through zero. At the limit the box slides, the friction drops to $\mu_k F_N$, and it stays there however hard you push.

::: figure fig:frc-friction-graph {fig=s14-10-friction-graph width=0.9}
The friction of the floor on the box of @ex:frc-box-start against the push of the hand. Left of the limit, the box stays at rest and the friction equals the push. At the limit the box starts to slide, and the friction drops to the kinetic value. Look at the gap between the two levels: it is what makes the box jerk.
:::

::: example ex:frc-box-start (Starting a box and keeping it moving)
A box of mass \qty{10}{kg} stands on a level floor. Between the box and the floor $\mu_s = 0.5$ and $\mu_k = 0.4$. You push it along the floor. (a) Find the friction when you push with \qty{30}{N}. (b) Find the push that starts the box. (c) Find the push that keeps it sliding at a steady speed. (d) You keep pushing with the starting push after the box slides. Find its acceleration.

Inputs: $m = \qty{10}{kg}$; $g = \const{g}$; $\mu_s = 0.5$; $\mu_k = 0.4$. Nothing else pushes up or down on the box.

Estimate: the weight is about \qty{100}{N}, so the limit is about half of it, \qty{50}{N}, and kinetic friction about \qty{40}{N}.

The box does not move up or down, so the normal force equals the weight:
$$ F_N = m g = \qty{98.1}{N} . $$

(a) The limit is \qty{49}{N}, and \qty{30}{N} is less, so the box stays at rest. The net force is zero, and static friction matches the push: $F_{f,s} = \qty{30}{N}$, against the push.

(b) The box starts when the push reaches the limit:
$$ F_{f,s} = \mu_s F_N = \qty{49.05}{N} \approx \qty{49}{N} . $$

(c) At a steady speed the net force is zero again, so the push equals kinetic friction:
$$ F_{f,k} = \mu_k F_N = \qty{39.24}{N} \approx \qty{39}{N} . $$

(d) The push of \qty{49.05}{N} now meets kinetic friction of \qty{39.24}{N}. By the second law (@law:snd-second-law),
$$ a = \frac{\qty{49.05}{N} - \qty{39.24}{N}}{m} = \qty{0.981}{m/s^2} . $$

Units: $\mu_s$ and $\mu_k$ have no unit, so each friction is in newtons, and a newton for each kilogram is a metre per second squared.

Check: the results lie close to the estimates. The friction in (a) is not $\mu_s F_N$: below the limit, the push sets the friction.
:::

## The model and its conditions

The two rules @eq:frc-static and @eq:frc-kinetic are a model, not exact laws. They hold for dry, clean surfaces that are not too soft. Under these conditions the friction depends little on the area of contact and little on the speed of sliding [@ling2016, Section 6.2]. The model fails for oiled or wet surfaces, for soft rubber, and for sliding at high speed. Static friction also grows slowly with the time that two surfaces stay in contact [@persson2000].

The rules use the normal force, not the weight. On a level floor with only the weight and the normal force up and down, the two are equal. A push down on the box, a pull up on it, or a slope makes them differ, as in @sec:wgt-normal. The table gives typical coefficients, and @fig:frc-coefficients shows them as bars.

| Surfaces | $\mu_s$ | $\mu_k$ |
| --- | --- | --- |
| rubber on dry concrete | 1.0 | 0.7 |
| shoes on wood | 0.9 | 0.7 |
| steel on steel, dry | 0.6 | 0.3 |
| wood on wood | 0.5 | 0.3 |
| shoes on ice | 0.1 | 0.05 |
| steel on ice | 0.04 | 0.02 |
| Teflon on steel | 0.04 | 0.04 |

::: figure fig:frc-coefficients {fig=s14-10-coefficients width=1}
Typical coefficients of static and kinetic friction for seven pairs of dry surfaces, from Table 6.1 of [@ling2016]. Look at how the kinetic bar is shorter than the static bar or equal to it, and at the low values on ice.
:::

These values are typical, not exact. Two real surfaces of the same kind can differ from the table by a quarter or more, because dust, water and wear change them. So a coefficient is good to about one significant digit unless you measure it, as in @sec:frc-tilt-lab.

## Why the area matters little

A brick slides as easily on its small face as on its large face, @fig:frc-faces. Why does the large face not give more friction, when it touches more of the floor? The answer lies in the shape of the surfaces on a scale far too small to see.

::: figure fig:frc-faces {fig=s14-10-faces width=1}
The same brick pulled at a steady speed along the same floor by a force meter. (a) The brick lies on its large face. (b) It stands on its small face. The normal force is the weight in both panels. Look at the force meters: they show the same reading.
:::

Under a microscope, even a smooth surface has bumps. Two surfaces pressed together touch only at the tips of the highest bumps, @fig:frc-contacts. The true area of contact is a tiny fraction of the area of the face [@bowden2001]. At each contact the tips are squeezed and stick a little, and the friction comes from breaking these contacts as one surface slides.

::: figure fig:frc-contacts {fig=s14-10-contacts width=1}
Two surfaces seen under a microscope, with their bumps drawn much larger than they are. (a) Pressed lightly together: they touch at a few small spots. (b) Pressed harder: the tips flatten, and the spots grow larger and more numerous. Look at the total length of the spots in each panel.
:::

Press the surfaces harder, and the tips flatten, so the spots of contact grow in size and in number. The true area of contact grows in proportion to the normal force, and so does the friction. Now stand the brick on its small face. Its weight is the same, but it rests on a smaller face, so each spot is pressed harder and flattens more. The true area of contact comes out about the same, and so does the friction.

::: check chk:frc-friction
1. A crate of \qty{20}{kg} stands on a level floor, with $\mu_s = 0.6$. You push it along the floor with \qty{50}{N}, and it does not move. Find the friction of the floor on it.
2. Find the smallest push along the floor that starts the crate of question 1.
3. Once the crate slides, $\mu_k = 0.4$. Find the push that keeps it moving at a steady speed.
4. Why does a box often start to move with a jerk?
5. A book lies at rest on a level table, and nothing pushes it along the table. What is the friction on it?
:::
