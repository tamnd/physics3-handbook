---
title: Forces of constraint from multipliers
---

A roller coaster car runs over the crest of a hill and then dips into a valley. On the crest the riders feel light, and in the valley they are pressed into their seats. The designer needs the push of the rails on the wheels at every point of the track. If that push changes sign on a crest, the car lifts, and a second set of wheels under the rail must hold it down. Lagrange's equations threw this push away on purpose. Can they give it back, with no return to Newton's laws and no drawing of every force?

They can, at the cost of one more coordinate and one more unknown. This section keeps the coordinate that a constraint fixes, and reads the force of the constraint off its equation. The new unknown is a Lagrange multiplier.

## Keep the coordinate that the constraint fixes

Take the bead on a fixed hoop of radius $R$ in a vertical plane. @sec:lag-from-dalembert used the one coordinate $\theta$, because the wire fixes the distance $r$ of the bead from the centre. Now keep $r$ as a second coordinate, and write the constraint as an equation, $f(r, \theta) = r - R = 0$. The wire allows virtual displacements with $\delta r = 0$ and any $\delta\theta$. Its push does virtual work only in a change of $r$, the change that it forbids.

In general, take $n + 1$ coordinates $q_1, \ldots, q_{n+1}$ for a system with $n$ degrees of freedom, tied by one holonomic constraint $f(q, t) = 0$. The coordinates are no longer independent, so the step from @eq:cns-dalembert-q to separate equations fails. The force of the constraint must come back in.

::: derivation der:lag-multiplier (The force of a constraint from a multiplier)
Newton's second law for particle $i$ is $m_i\ddot{\mathbf{r}}_i = \mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})}$. Take the dot product with $\partial\mathbf{r}_i/\partial q_j$, and add over the particles. On the left is the inertial term of @eq:lag-inertia-q. The steps of @der:lag-lagrange turn it into $\mathrm{d}/\mathrm{d}t\,(\partial K/\partial\dot q_j) - \partial K/\partial q_j$. They used only that the positions are functions of the $q$ and $t$, never that the $q$ are independent. On the right, the applied forces give $Q_j = -\partial U/\partial q_j$, and the forces of constraint give their own generalized force:
$$ Q_j^{(\mathrm{c})} = \sum_{i=1}^{N} \mathbf{F}_i^{(\mathrm{c})}\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = Q_j^{(\mathrm{c})} . $$
The constraint is ideal, so @eq:cns-ideal gives $\sum_j Q_j^{(\mathrm{c})}\,\delta q_j = 0$ for every virtual displacement. A virtual displacement keeps $f = 0$ at a frozen time, so it obeys
$$ \sum_{j=1}^{n+1} \frac{\partial f}{\partial q_j}\,\delta q_j = 0 . $$
Treat the $Q_j^{(\mathrm{c})}$ and the $\partial f/\partial q_j$ as two vectors with $n + 1$ components. Every $\delta q$ at right angles to the second is also at right angles to the first. That holds only if the two vectors are parallel. So $Q_j^{(\mathrm{c})} = \lambda\,\partial f/\partial q_j$, with one number $\lambda$ for all $j$ at each instant.
:::

The result is Lagrange's equations with one more term on the right, together with the constraint itself:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = \lambda\,\frac{\partial f}{\partial q_j} , \qquad j = 1, \ldots, n + 1 , \qquad f(q, t) = 0 .
$$ {#eq:lag-multiplier}

The unknown $\lambda(t)$ is the **Lagrange multiplier** of the constraint. There are $n + 2$ equations for the $n + 1$ coordinates and $\lambda$. The generalized force of the constraint on the coordinate $q_j$ is $\lambda\,\partial f/\partial q_j$. A system with several constraints $f_k = 0$ has one multiplier for each, and the right side becomes $\sum_k \lambda_k\,\partial f_k/\partial q_j$.

The size of $\lambda$ depends on how you write $f$. With $f = 2(r - R)$ the multiplier halves, but $\lambda\,\partial f/\partial r$, the force, stays the same. The easy choice is a coordinate minus its fixed value. Then $\lambda$ is the generalized force of the constraint on that coordinate.

## The push of a hoop

For the bead on the hoop, with $\theta$ from the bottom, $\mathcal{L} = \tfrac12 m(\dot r^2 + r^2\dot\theta^2) + mgr\cos\theta$, with the kinetic energy of @ex:lag-polar. The constraint $f = r - R$ has $\partial f/\partial r = 1$ and $\partial f/\partial\theta = 0$, so @eq:lag-multiplier gives
$$ m\ddot r - mr\dot\theta^2 - mg\cos\theta = \lambda , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\bigl(mr^2\dot\theta\bigr) + mgr\sin\theta = 0 . $$
Now put $r = R$. The second equation is the pendulum again. The first is no longer an equation of motion: it gives $\lambda = -mR\dot\theta^2 - mg\cos\theta$. Since $\partial\mathbf{r}/\partial r$ is the unit vector away from the centre, $\lambda$ is the outward part of the push. The push toward the centre is $F_\mathrm{N} = -\lambda$.

::: example ex:lag-hoop-lambda (The push on a bead let go at the top)
*Problem.* A bead of \qty{5.0}{g} starts at rest at the top of a smooth hoop of radius \qty{0.20}{m} and slides down. Find the push of the wire at the bottom, at the side and at the top. Where is the push zero?

*Solution.* Multiply the equation for $\theta$, with $r = R$, by $\dot\theta$. It becomes the rate of $\tfrac12 mR^2\dot\theta^2 - mgR\cos\theta$, which keeps its value $mgR$ from the top. So $R\dot\theta^2 = 2g(1 + \cos\theta)$, and
$$ F_\mathrm{N} = -\lambda = mR\dot\theta^2 + mg\cos\theta = mg\,(2 + 3\cos\theta) . $$
The weight is $mg = \qty{0.0491}{N}$. At the bottom $F_\mathrm{N} = 5mg = \qty{0.245}{N}$, and at the side $2mg = \qty{0.098}{N}$, both toward the centre. Near the top $F_\mathrm{N} = -mg = \qty{-0.049}{N}$: the wire pushes the bead outward and holds it up. The push is zero where $\cos\theta = -2/3$, at $131.8^\circ$ from the bottom, or $48.2^\circ$ from the top.

*Check.* This is the result of @ex:cns-hoop-two-ways, found there with Newton's laws. The zero at $48.2^\circ$ from the top is where the ice of @fig:cns-dome leaves its dome.
:::

@fig:lag-multiplier draws the push round the hoop. The multiplier gave the force from the same Lagrangian as the motion, with one extra line of algebra. Newton's way needed the acceleration toward the centre first, and the Lagrangian supplied it as $-\partial\mathcal{L}/\partial r$.

::: figure fig:lag-multiplier {fig=m3-02-multiplier interactive=lag-multiplier width=0.9}
The push of the wire on a bead let go at the top of a hoop, from the multiplier of $f = r - R$. (a) The push at every $30^\circ$, drawn to scale: toward the centre on the lower part, outward near the top. (b) The push toward the centre in units of $mg$, against the angle from the bottom. On a fixed hoop (solid) it is $2 + 3\cos\theta$, and the dots are the result of Newton's laws in @ex:cns-hoop-two-ways. On a hoop that turns at $\Omega_\mathrm{c}$ (dashed), the push in its plane grows by $2\sin^2\theta$.
:::

In the moving version of @fig:lag-multiplier, a slider sets the rate of the hoop about its vertical diameter, and a second slider moves the bead. Keep $r$ in the Lagrangian @eq:lag-hoop, and the multiplier gives the push in the plane of the hoop as $mg(2 + 3\cos\theta) + 2mR\Omega^2\sin^2\theta$ (@exr:lag-turning-push). The hoop also pushes across its plane, which takes a multiplier of its own (@exr:lag-motor-torque).

## A marble on a dome

A block of ice slides off a smooth dome at $48.2^\circ$ from the top. A marble rolls, and part of its energy goes into spin. Does it leave the dome sooner than the ice, or later? Answering with Newton's laws takes the friction at the contact, the torque about the centre and the push. With a multiplier it takes one Lagrangian.

::: example ex:lag-dome (A marble rolls off a dome)
*Problem.* A marble of radius $a$ rolls without slipping from rest at the top of a fixed dome of radius $R$ (@fig:lag-dome). Find the push of the dome at the angle $\theta$ from the top, and the angle where the marble leaves.

*Solution.* Keep the distance $r$ of the centre of the marble from the centre of the dome, with $f = r - \rho$ and $\rho = R + a$. While it rolls, the centre moves at $\rho\dot\theta$ and the marble spins at $\rho\dot\theta/a$. Its spin energy is $\tfrac12\bigl(\tfrac25 ma^2\bigr)(\rho\dot\theta/a)^2 = \tfrac15 m\rho^2\dot\theta^2$. Write it with the fixed $\rho$, so that a change of $r$ by itself moves only the centre. Then the friction at the contact does no work in it, and only the push of the dome enters $\lambda$:
$$ \mathcal{L} = \tfrac12 m\bigl(\dot r^2 + r^2\dot\theta^2\bigr) + \tfrac15 m\rho^2\dot\theta^2 - mgr\cos\theta . $$
The equation for $r$ is $m\ddot r - mr\dot\theta^2 + mg\cos\theta = \lambda$. At $r = \rho$ it gives the outward push $\lambda = mg\cos\theta - m\rho\dot\theta^2$. The equation for $\theta$ keeps $\tfrac{7}{10}m\rho^2\dot\theta^2 + mg\rho\cos\theta$ at its value $mg\rho$ from the top. So $\rho\dot\theta^2 = \tfrac{10}{7}g(1 - \cos\theta)$, and
$$ \lambda = \frac{mg}{7}\,\bigl(17\cos\theta - 10\bigr) . $$
The dome can only push, so the marble leaves where $\lambda$ reaches zero, at $\cos\theta = 10/17$, or $\theta = 54.0^\circ$.

*Check.* Drop the spin term, and $\lambda = mg(3\cos\theta - 2)$: the ice, which leaves at $\cos\theta = 2/3$, or $48.2^\circ$.
:::

::: figure fig:lag-dome {fig=m3-02-dome width=0.65}
A block of ice and a marble start at rest at the top of a dome. The ice slides and leaves at $48.2^\circ$ from the top. The marble rolls and leaves later, at $54.0^\circ$, and flies off more slowly. Both flights are drawn to scale, for a marble that is small next to the dome.
:::

The marble stays on longer because it is slower. At each angle two sevenths of its kinetic energy is spin, so its centre moves more slowly than the ice. So it takes less of the weight to bend its path round the dome. @fig:lag-dome shows the two flights. A real marble slips a little before $54^\circ$, because the friction that keeps it rolling stays finite while the push falls to zero (@chk:lag-multipliers).

## The tension of a swing

A pendulum on a rope is the hoop again, with a rope in place of the wire. Keep the distance $r$ of the bob from the pivot, with $f = r - l$. The algebra of the hoop gives $\lambda = -ml\dot\theta^2 - mg\cos\theta$, and the rope pulls inward with the tension $T = -\lambda$. For a bob let go at rest at the angle $\theta_0$, the energy gives $l\dot\theta^2 = 2g(\cos\theta - \cos\theta_0)$, and

$$
T = mg\,\bigl(3\cos\theta - 2\cos\theta_0\bigr) .
$$ {#eq:lag-tension}

A person of \qty{60}{kg} on a rope swing of \qty{5.0}{m}, let go at $50^\circ$, pulls the rope at the bottom with $T = mg(3 - 2\cos 50^\circ) = 1.71\,mg = \qty{1010}{N}$. The length of the rope cancels. A rope that holds the person at rest may still fail at the bottom of the swing.

A rope can only pull, so $T$ must stay positive. From $\theta_0 = 90^\circ$ the tension is $3mg\cos\theta$, zero at the start. A bob let go at rest above the level of the pivot never swings, because $T = mg\cos\theta_0$ is negative at once. The rope is slack, and the bob falls straight down until the rope pulls tight. Kick the bob at the bottom instead, so that it would stop at some $\theta_0$ between $90^\circ$ and $180^\circ$. @eq:lag-tension still holds, with $\theta_0$ the angle where the speed would vanish. The tension reaches zero first, at $\cos\theta = \tfrac23\cos\theta_0$, while the bob still moves. There the rope goes slack, and the bob leaves the circle and flies inside it. The sign of the multiplier tells you when the constraint stops holding.

::: check chk:lag-multipliers
1. Write the constraint of the hoop as $f = r^2 - R^2$. What is the new $\lambda$, and is the push the same?
2. A bob of \qty{0.50}{kg} swings on a string of \qty{1.0}{m}, let go at $30^\circ$. Find the tension at the bottom and at the turning point.
3. In @ex:lag-dome the marble needs the friction $\tfrac27 mg\sin\theta$ to keep rolling. Why must it slip before it reaches $54.0^\circ$?
4. A bead slides on a hoop with $\lambda = 0$ at some instant. What does the wire do at that instant?
:::
