---
title: Translation and rotation together
---

A thrown spanner tumbles through the air, and a yo-yo spins as it falls on its string. Neither body turns about a fixed axis. Yet the motion of each one is simple if we look at it in the right way. The centre of mass moves as a particle, by Chapter 5, and the body turns about its centre of mass. This section shows that the two motions obey two separate laws, and that the kinetic energy splits into two separate parts.

## Two motions of a rigid body

We take a rigid body that moves in a plane: each particle moves parallel to one fixed plane, and the body turns about an axis at right angles to the plane. A wheel, a yo-yo and a ball that rolls on a straight track move in this way. Let $\mathbf{R}_\mathrm{cm}$ be the position of the centre of mass, and write the position of particle $i$ as $\mathbf{r}_i = \mathbf{R}_\mathrm{cm} + \mathbf{r}_i'$. Then $\mathbf{r}_i'$ is the position of the particle seen from the centre of mass. In the frame of the centre of mass, the body is rigid, and it turns about the axis through the centre of mass with the angular velocity $\omega$. So each particle has the velocity $\mathbf{v}_i = \mathbf{v}_\mathrm{cm} + \mathbf{v}_i'$, with $v_i' = \omega r_{\perp i}'$, where $r_{\perp i}'$ is the distance of the particle from that axis.

**The motion of the centre.** The centre of mass moves as a particle of mass $M$ under the sum of the external forces, @eq:cm-motion:
$$ M\mathbf{a}_\mathrm{cm} = \mathbf{F}_\text{ext} . $$
This law does not care where the forces act on the body. A force at the rim and the same force at the centre give the centre of mass the same acceleration.

**The kinetic energy.** @eq:k-cm-rel of Chapter 6 splits the kinetic energy of any system into two parts. They are the energy $\tfrac12Mv_\mathrm{cm}^2$ of the motion of the centre of mass and the energy $K_\text{rel}$ of the motion relative to it. For a rigid body, the motion relative to the centre of mass is a turn about it, so $K_\text{rel} = \sum_i \tfrac12m_i\omega^2r_{\perp i}'^2 = \tfrac12I_\mathrm{cm}\omega^2$. So
$$ K = \tfrac12Mv_\mathrm{cm}^2 + \tfrac12I_\mathrm{cm}\omega^2 . $$ {#eq:kinetic-energy-split}
For a rolling body, this is @eq:rolling-energy. But @eq:kinetic-energy-split holds for any motion in a plane, also when the body slides.

## The law of rotation about the centre of mass

The law $\tau = I\alpha$ of @eq:tau-i-alpha holds for a fixed axis. The centre of mass of a yo-yo accelerates, so its axis is not fixed. But the law still holds about the axis through the centre of mass.

::: derivation der:tau-cm (The law of rotation about the centre of mass)
For particle $i$, the second law is $m_i\mathbf{a}_i = \mathbf{F}_i + \sum_j \mathbf{F}_{ij}$, with the external force $\mathbf{F}_i$ and the internal forces $\mathbf{F}_{ij}$. Take the cross product with $\mathbf{r}_i'$ from the left and add over all particles:
$$ \sum_i \mathbf{r}_i'\times\mathbf{F}_i + \sum_{i,j} \mathbf{r}_i'\times\mathbf{F}_{ij} = \sum_i m_i\,\mathbf{r}_i'\times\mathbf{a}_i . $$
The first sum is the torque $\boldsymbol{\tau}_\mathrm{cm}$ of the external forces about the centre of mass. In the second sum, the forces between two particles are equal, opposite and along one line, so their torques cancel about any point, as in @der:tau-i-alpha.

On the right, write $\mathbf{a}_i = \mathbf{a}_\mathrm{cm} + \mathbf{a}_i'$, where $\mathbf{a}_i'$ is the acceleration of the particle seen from the centre of mass. The right side becomes
$$ \Big(\sum_i m_i\mathbf{r}_i'\Big)\times\mathbf{a}_\mathrm{cm} + \sum_i m_i\,\mathbf{r}_i'\times\mathbf{a}_i' . $$
The first sum is zero, because the centre of mass is at $\mathbf{r}' = 0$ in its own frame: $\sum_i m_i\mathbf{r}_i' = 0$ by @def:centre-of-mass. In the second sum, each particle moves on a circle about the axis through the centre of mass, which is fixed in this frame. So the second sum is the same as in @der:tau-i-alpha, and its part along the axis is $I_\mathrm{cm}\alpha$. So
$$ \tau_{\mathrm{cm},z} = I_\mathrm{cm}\alpha . $$ {#eq:tau-cm}
:::

The acceleration of the centre of mass drops out because of one property of the centre of mass: the mass is balanced about it. About any other moving point, the law $\tau = I\alpha$ is in general wrong. So for a body that moves in a plane, we use two laws: @eq:cm-motion for the centre of mass, and @eq:tau-cm for the turn about it. Together with a condition such as @eq:rolling-condition, they give the motion.

## Three examples

::: example ex:yo-yo (A yo-yo)
A yo-yo of mass $M = \qty{0.050}{kg}$ is close to a uniform disc of radius $R = \qty{3.0}{cm}$. Its string is wound on an axle of radius $r = \qty{0.50}{cm}$, and the top of the string is held still. The yo-yo falls from rest, and the string unwinds without slipping, as in @fig:yo-yo-fbd. Find the acceleration of the yo-yo, the tension in the string, and the speed and the rate of turn after a fall of $\qty{0.80}{m}$.

*Solution.* Two forces act: the weight $Mg$ down at the centre and the tension $F_T$ up, at the distance $r$ from the centre. Take down as positive. @eq:cm-motion and @eq:tau-cm give
$$ Mg - F_T = Ma , \qquad F_Tr = I_\mathrm{cm}\alpha . $$
The string does not slip on the axle, and its top is fixed. So the yo-yo rolls down the string as a wheel of radius $r$ rolls on the ground, and $a = \alpha r$. With $I_\mathrm{cm} = \tfrac12MR^2$, the second equation gives $F_T = \tfrac12(R/r)^2Ma$, and the first gives
$$ a = \frac{g}{1 + I_\mathrm{cm}/Mr^2} = \frac{g}{1 + \tfrac12(R/r)^2} = \frac{\const{g}}{19} = \qty{0.516}{m/s^2} . $$
The tension is $F_T = M(g - a) = \qty{0.050}{kg} \times (\const{g} - \qty{0.516}{m/s^2}) = \qty{0.46}{N}$, a little under the weight, $\qty{0.49}{N}$. After $\qty{0.80}{m}$, $v = \sqrt{2 \times 0.516 \times 0.80}\,\mathrm{m/s} = \qty{0.91}{m/s}$, and $\omega = v/r = \qty{182}{rad/s}$, about 1740 rpm.

*Check.* @eq:rolling-acceleration has the same form with $\theta = \qty{90}{°}$ and the radius $r$ of the axle in place of $R$. A small axle gives a large ratio $I_\mathrm{cm}/Mr^2$, here 18. So the yo-yo falls slowly and spins fast: $\tfrac{18}{19}$ of its kinetic energy, 95 percent, is in the turn. At the bottom of the string the yo-yo keeps spinning, and a good yo-yo "sleeps" there.
:::

::: figure fig:yo-yo-fbd {fig=m1-08-yo-yo-fbd width=0.8}
(a) A yo-yo falls as its string unwinds from the axle of radius $r$. (b) Its free-body diagram: the weight $M\mathbf{g}$ at the centre and the tension $\mathbf{F}_T$ at the distance $r$ from the centre. The tension slows the fall, and its torque about the centre speeds up the turn.
:::

A ball that skids is the next example. Here the contact point slides, so the friction is kinetic, and @eq:rolling-condition does not hold until the slide stops.

::: example ex:bowling-ball (A bowling ball skids and then rolls)
A bowler throws a ball of radius $R = \qty{0.11}{m}$ along the lane at $v_0 = \qty{8.0}{m/s}$, without spin. The ball is close to a uniform solid ball, and the coefficient of kinetic friction between the ball and the lane is $\mu_k = \qty{0.10}{}$. Find when the ball starts to roll without slipping, how far it has gone, and its speed then.

*Solution.* At first the bottom of the ball slides forward on the lane, so the kinetic friction $F_f = \mu_kMg$ points backward. It slows the centre: by @eq:cm-motion, $v = v_0 - \mu_kgt$. Its torque $F_fR$ about the centre speeds up the turn: by @eq:tau-cm, $\mu_kMgR = \tfrac25MR^2\alpha$, so $\alpha = \tfrac52\mu_kg/R$ and $\omega R = \tfrac52\mu_kgt$. @fig:skid-to-roll shows the two speeds. The slide stops when $v = \omega R$:
$$ v_0 - \mu_kgt_1 = \tfrac52\mu_kgt_1 , \qquad t_1 = \frac{2v_0}{7\mu_kg} = \frac{2 \times \qty{8.0}{m/s}}{7 \times 0.10 \times \const{g}} = \qty{2.33}{s} . $$
Then $v_1 = v_0 - \mu_kgt_1 = \tfrac57v_0 = \qty{5.7}{m/s}$. The ball has gone $\tfrac12(v_0 + v_1)t_1 = \qty{16.0}{m}$, close to the end of a lane of $\qty{18.3}{m}$. From then on it rolls without slipping, and the friction is zero on a level lane.

*Check.* The final speed $\tfrac57v_0$ does not depend on $\mu_k$ or on the mass and the radius. The friction sets only how long the slide lasts. The kinetic energy falls from $\tfrac12Mv_0^2$ to $\tfrac12Mv_1^2 \times \tfrac75 = \tfrac57 \times \tfrac12Mv_0^2$. So $\tfrac27$ of the energy goes into heat while the ball slides on the lane. Chapter 9 finds $\tfrac57v_0$ in one line from the angular momentum.
:::

::: figure fig:skid-to-roll {fig=m1-08-skid-to-roll width=1}
A bowling ball thrown at $\qty{8.0}{m/s}$ without spin, with $\mu_k = \qty{0.10}{}$. The speed $v$ of the centre falls, and the speed $\omega R$ of the rim about the centre grows, both linearly. They meet at $t_1 = \qty{2.33}{s}$, at $\tfrac57v_0 = \qty{5.7}{m/s}$. From then on the ball rolls without slipping at a constant speed.
:::

On a slope the friction has a second job. @fig:slip-then-roll shows the same ball put down at $\qty{3.0}{m/s}$ without spin on a slope of $\qty{10}{°}$, with $\mu_k = \qty{0.10}{}$. While the ball slides, the friction acts up the slope. The centre then speeds up only at $g(\sin\theta - \mu_k\cos\theta)$, and $\omega R$ grows at $\tfrac52\mu_kg\cos\theta$. The two meet at $t_1 = \qty{1.79}{s}$, at $\qty{4.32}{m/s}$. From then on the ball rolls with the acceleration $\tfrac57g\sin\theta$ of @eq:rolling-acceleration. The friction turns $\qty{2.59}{J}$ for each kilogram of the ball into heat, all of it before $t_1$. The program sims/M1/slip-roll computes this motion step by step.

::: figure fig:slip-then-roll {fig=m1-08-slip-then-roll width=1}
A solid ball put down at $\qty{3.0}{m/s}$ without spin on a slope of $\qty{10}{°}$, with $\mu_k = \qty{0.10}{}$. (a) The speed $v$ of the centre and the speed $\omega R$ of the rim about the centre meet at $t^* = \qty{1.79}{s}$, and then the ball rolls. (b) The kinetic energy of translation and of rotation, and the energy that the friction turns into heat. The loss stops at $t^*$.
:::

The last example has a fixed axis, the hinge of a falling stick. The hinge pushes on the stick, and we find this force from the motion of the centre of mass.

::: example ex:falling-stick (A stick that falls faster than a stone)
A metre stick of mass $M = \qty{0.10}{kg}$ and length $L = \qty{1.00}{m}$ turns on a hinge at one end, as in @fig:falling-stick. You hold it horizontal and let it go. Find the acceleration of its free end and the force of the hinge at the first instant.

*Solution.* The weight acts at the centre, at $L/2$ from the hinge, and @eq:tau-i-alpha about the hinge gives $Mg\,L/2 = \tfrac13ML^2\alpha$. So $\alpha = 3\const{g}/(2L) = \qty{14.7}{rad/s^2}$. At the first instant $\omega = 0$, so the stick has no acceleration toward the hinge. The free end has the acceleration $\alpha L = \tfrac32\const{g} = \qty{14.7}{m/s^2}$, straight down. The centre has $\alpha L/2 = \tfrac34g$, and @eq:cm-motion gives the hinge force $F$, up: $Mg - F = M\,\tfrac34g$, so $F = \tfrac14M\const{g} = \qty{0.25}{N}$.

*Check.* The end of the stick falls faster than a free stone. A coin on the end is left behind, and it falls freely while the stick drops away from it. The centre falls slower than $g$, because the hinge holds the stick up with a quarter of its weight.
:::

::: figure fig:falling-stick {fig=m1-08-falling-stick width=1}
(a) A stick on a hinge, let go from rest at the angle $\varphi$ above the horizontal. (b) The downward acceleration of the free end at the first instant, $\tfrac32g\cos^2\varphi$, against $\varphi$. Below $\qty{35}{°}$ the end falls faster than $g$, so a coin on the end is left behind.
:::

If the stick starts from rest at the angle $\varphi$ above the horizontal, the lever arm of the weight is $\tfrac12L\cos\varphi$, and the end moves at right angles to the stick with the acceleration $\tfrac32g\cos\varphi$. The downward part of it is $\tfrac32g\cos^2\varphi$. This is larger than $g$ if $\cos^2\varphi > \tfrac23$, that is for $\varphi < \qty{35.3}{°}$.

::: check chk:translation-and-rotation
1. A spanner slides across a smooth table and turns. Where is the point that moves on a straight line at a constant speed?
2. A solid ball rolls without slipping at $\qty{2.0}{m/s}$. Its mass is $\qty{0.50}{kg}$. Find its kinetic energy and the part in the turn.
3. For the yo-yo of @ex:yo-yo, what is the acceleration if the axle has the radius $\qty{1.0}{cm}$?
4. In @ex:bowling-ball, in which direction does the friction act while the ball slides? What does it do to the turn?
5. Why does $\tau = I\alpha$ hold about the centre of mass of a body that accelerates, but not about an arbitrary point of it?
:::
