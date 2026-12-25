---
title: From d'Alembert to Lagrange
---

D'Alembert's principle in generalized coordinates, @eq:cns-dalembert-q, gives one equation for each coordinate, with no forces of constraint. But it still holds the acceleration $\ddot{\mathbf{r}}_i$ of every particle, and accelerations are hard to write. The lower bob of the double pendulum has an acceleration with four terms: one along each rod and one across each rod. Its speed is easier. The kinetic energy of @eq:cns-double-pendulum-k needed only first derivatives of the positions. This section rewrites the inertial terms through the kinetic energy, and Lagrange's equations come out.

## The inertial terms

Take holonomic constraints, so that the $\delta q_j$ of @eq:cns-dalembert-q are independent. Then each bracket is zero by itself, and

$$
\sum_{i=1}^{N} m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = Q_j , \qquad j = 1, \ldots, n ,
$$ {#eq:lag-inertia-q}

with the generalized forces $Q_j$ of @eq:cns-generalized-force on the right. The left side is the inertial term of the coordinate $q_j$. For the bead on the hoop, $\partial\mathbf{r}/\partial\theta = R\,\mathbf{e}_\theta$, a vector of length $R$ along the wire. The left side is then $mR^2\ddot\theta$: the mass, times the part of the acceleration along the wire, times $R$.

Can the left side of @eq:lag-inertia-q be written with the kinetic energy only? Two facts about velocities show that it can.

## Two facts about velocities

By @eq:cns-velocity, each velocity $\dot{\mathbf{r}}_i$ is a function of the coordinates $q_j$, the rates $\dot q_j$ and the time. So the kinetic energy $K = \sum_i \tfrac12 m_i\dot{\mathbf{r}}_i^{\,2}$ is a function $K(q, \dot q, t)$, and the $q_j$ and the $\dot q_j$ are separate arguments of it. A partial derivative $\partial K/\partial\dot q_j$ changes one rate and holds fixed all the coordinates, the other rates and the time. Only after the derivatives are taken do you put in a motion, with $\dot q_j(t)$ the rate of $q_j(t)$.

For the bead, $K = \tfrac12 mR^2\dot\theta^2$, so $\partial K/\partial\dot\theta = mR^2\dot\theta$ and $\partial K/\partial\theta = 0$. For the double pendulum, $\partial K/\partial\theta_1$ is not zero, because of the factor $\cos(\theta_1 - \theta_2)$ in @eq:cns-double-pendulum-k.

The first fact comes from @eq:cns-velocity at once. Differentiate it with respect to $\dot q_j$. Only one term holds $\dot q_j$, and its factor depends only on $q$ and $t$, so

$$
\frac{\partial\dot{\mathbf{r}}_i}{\partial\dot q_j} = \frac{\partial\mathbf{r}_i}{\partial q_j} .
$$ {#eq:lag-dots}

The dots cancel. For the bead, $\dot{\mathbf{r}} = R\dot\theta\,\mathbf{e}_\theta$, and both sides are $R\,\mathbf{e}_\theta$.

The second fact is about the rate of change of $\partial\mathbf{r}_i/\partial q_j$, a function of $q$ and $t$. Along a motion the chain rule gives its rate, in the same way as @eq:cns-velocity gives the rate of $\mathbf{r}_i$:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathbf{r}_i}{\partial q_j} = \sum_{l=1}^{n} \frac{\partial^2\mathbf{r}_i}{\partial q_l\,\partial q_j}\,\dot q_l + \frac{\partial^2\mathbf{r}_i}{\partial t\,\partial q_j} = \frac{\partial\dot{\mathbf{r}}_i}{\partial q_j} .
$$ {#eq:lag-swap}

The last step is @eq:cns-velocity differentiated with respect to $q_j$, with the order of the two partial derivatives swapped, which is allowed for smooth functions (math3:N2). The time derivative and the derivative with respect to $q_j$ can trade places. For the bead, $\mathbf{e}_\theta$ turns as $\theta$ changes, and both sides are $-R\dot\theta\,\mathbf{e}_r$, with $\mathbf{e}_r$ the unit vector from the centre to the bead.

## Lagrange's equations

Now put the two facts into the inertial term.

::: derivation der:lag-lagrange (Lagrange's equations from d'Alembert's principle)
Take one particle of the left side of @eq:lag-inertia-q, and use the product rule backward:
$$ m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(m_i\dot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j}\Bigr) - m_i\dot{\mathbf{r}}_i\cdot\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathbf{r}_i}{\partial q_j} . $$
Replace $\partial\mathbf{r}_i/\partial q_j$ in the first term by @eq:lag-dots, and the last factor of the second term by @eq:lag-swap:
$$ m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} = \frac{\mathrm{d}}{\mathrm{d}t}\Bigl(m_i\dot{\mathbf{r}}_i\cdot\frac{\partial\dot{\mathbf{r}}_i}{\partial\dot q_j}\Bigr) - m_i\dot{\mathbf{r}}_i\cdot\frac{\partial\dot{\mathbf{r}}_i}{\partial q_j} . $$
The derivative of $\tfrac12 m_i\dot{\mathbf{r}}_i^{\,2}$ with respect to $\dot q_j$ is $m_i\dot{\mathbf{r}}_i\cdot\partial\dot{\mathbf{r}}_i/\partial\dot q_j$, and the same holds for $q_j$. So the bracket is $\partial K_i/\partial\dot q_j$ and the last term is $\partial K_i/\partial q_j$, with $K_i$ the kinetic energy of particle $i$. Add over the particles, and @eq:lag-inertia-q becomes
$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial K}{\partial\dot q_j} - \frac{\partial K}{\partial q_j} = Q_j , \qquad j = 1, \ldots, n .
$$ {#eq:lag-lagrange-k}
:::

These are $n$ equations for the $n$ coordinates. They hold the kinetic energy as a function of the $q$ and the $\dot q$, and the generalized forces of the applied forces. No acceleration of a particle appears, and no force of constraint. The constraints may move, since @eq:cns-velocity allowed a term $\partial\mathbf{r}_i/\partial t$. They must be holonomic, because the step to @eq:lag-inertia-q needed independent $\delta q_j$.

::: example ex:lag-hoop-k (The bead on the hoop from its kinetic energy)
*Problem.* Find the equation of motion of the bead on a fixed hoop from @eq:lag-lagrange-k.

*Solution.* The kinetic energy is $K = \tfrac12 mR^2\dot\theta^2$. The weight has the generalized force $Q_\theta = -mgR\sin\theta$, from @eq:cns-generalized-force or from $U = -mgR\cos\theta$. Then
$$ \frac{\partial K}{\partial\dot\theta} = mR^2\dot\theta , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial K}{\partial\dot\theta} = mR^2\ddot\theta , \qquad \frac{\partial K}{\partial\theta} = 0 , $$
and @eq:lag-lagrange-k gives $mR^2\ddot\theta = -mgR\sin\theta$, or $\ddot\theta = -(g/R)\sin\theta$.

*Check.* This is the equation of the pendulum, @eq:sho-pendulum, with the length $R$, as in @ex:cns-hoop-two-ways. For small angles the bead swings with the period $2\pi\sqrt{R/g}$.
:::

## The Lagrangian

Most applied forces in mechanics come from a potential energy $U(q, t)$: weights, springs, gravity between bodies. For them @sec:cns-virtual-work showed that $Q_j = -\partial U/\partial q_j$. Move this term to the left of @eq:lag-lagrange-k. Since $U$ does not depend on the rates, $\partial U/\partial\dot q_j = 0$, and $U$ can be put inside the first derivative at no cost. Define the **Lagrangian**

$$
\mathcal{L}(q, \dot q, t) = K - U .
$$ {#eq:lag-lagrangian}

Then @eq:lag-lagrange-k becomes **Lagrange's equations**:

$$
\frac{\mathrm{d}}{\mathrm{d}t}\frac{\partial\mathcal{L}}{\partial\dot q_j} - \frac{\partial\mathcal{L}}{\partial q_j} = 0 , \qquad j = 1, \ldots, n .
$$ {#eq:lag-euler-lagrange}

One scalar function now holds the whole motion of the system, and $n$ equations follow from it by differentiation. @fig:lag-steps shows what each step keeps. Newton's laws need every particle, every force and every vector. D'Alembert's principle drops the forces of constraint. Lagrange's equations drop the vectors as well, and keep two scalar functions of the coordinates. Why $K - U$, and not the energy $K + U$? The minus sign comes from moving $Q_j = -\partial U/\partial q_j$ to the left, and Chapter 3 gives it a meaning of its own.

::: figure fig:lag-steps {fig=m3-02-steps width=1}
Three ways to the equations of motion. Newton's laws: $3N$ equations, with the forces of constraint as unknowns. D'Alembert's principle: $n$ equations, with no forces of constraint, but with the acceleration of each particle. Lagrange's equations: $n$ equations from the one function $\mathcal{L} = K - U$ of the generalized coordinates and their rates.
:::

The Lagrangian has the unit of energy, but it is not the energy. The energy is $K + U$. The minus sign of $K - U$ comes from moving $Q_j$ to the left, so it is bookkeeping, not a statement about energy. For a ball thrown straight up, $K + U$ stays the same during the flight, while $K - U$ falls from its value at the launch to $-U$ at the top. Chapter 3 gives $\mathcal{L}$ a meaning of its own.

The first check of the recipe is a case that you know. Take one particle in Cartesian coordinates, with $\mathcal{L} = \tfrac12 m(\dot x^2 + \dot y^2 + \dot z^2) - U(x, y, z)$. Then $\partial\mathcal{L}/\partial\dot x = m\dot x$ and $\partial\mathcal{L}/\partial x = -\partial U/\partial x$, and @eq:lag-euler-lagrange gives $m\ddot x = -\partial U/\partial x$. With $y$ and $z$ this is Newton's second law, @eq:second-law, for the force $-\nabla U$. Lagrange's equations hold no new physics. They are Newton's law in a form that holds in every set of coordinates.

::: example ex:lag-polar (A particle in polar coordinates)
*Problem.* A particle moves in a plane under a central force with the potential energy $U(r)$ (@fig:lag-polar). Find its equations of motion in the polar coordinates $r$ and $\phi$.

*Solution.* The position is $(r\cos\phi, r\sin\phi)$. Its velocity has the part $\dot r$ along the radius and the part $r\dot\phi$ across it, so
$$ \mathcal{L} = \tfrac12 m\bigl(\dot r^2 + r^2\dot\phi^2\bigr) - U(r) . $$
For $r$: $\partial\mathcal{L}/\partial\dot r = m\dot r$ and $\partial\mathcal{L}/\partial r = mr\dot\phi^2 - U'(r)$. For $\phi$: $\partial\mathcal{L}/\partial\dot\phi = mr^2\dot\phi$ and $\partial\mathcal{L}/\partial\phi = 0$. Lagrange's equations are
$$ m\ddot r - mr\dot\phi^2 = -U'(r) , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\bigl(mr^2\dot\phi\bigr) = 0 . $$

*Check.* M1 found the acceleration in polar coordinates, @eq:polar-acceleration. Its radial part is $\ddot r - r\dot\phi^2$, and its part across the radius is $r\ddot\phi + 2\dot r\dot\phi = (1/r)\,\mathrm{d}(r^2\dot\phi)/\mathrm{d}t$. The two equations above are Newton's law along these two directions. For a circular orbit, $r$ is constant and the first equation gives $U'(r) = mr\dot\phi^2$: the pull toward the centre equals the mass times the centripetal acceleration.
:::

::: figure fig:lag-polar {fig=m3-02-polar width=0.55}
A particle at the polar coordinates $r$ and $\phi$. Its velocity has the part $\dot r$ along the radius and the part $r\dot\phi$ across it, so $K = \tfrac12 m(\dot r^2 + r^2\dot\phi^2)$ with no unit vectors to differentiate.
:::

The term $mr\dot\phi^2$ came from $\partial K/\partial r$: the kinetic energy depends on $r$ through the speed across the radius. In Newton's way it comes from the turning of the unit vectors, which takes a page of M1 to find. The second equation says that $mr^2\dot\phi$ stays the same, and this is the angular momentum about the centre, the quantity behind Kepler's second law in M1. It came out because $\mathcal{L}$ does not depend on $\phi$. Chapter 4 makes that a rule.

::: check chk:lag-from-dalembert
1. For the bead on the wire $y = x^2/(2a)$, $K = \tfrac12 m(1 + x^2/a^2)\dot x^2$. Find $\partial K/\partial\dot x$ and $\partial K/\partial x$.
2. Check @eq:lag-dots for the coordinate $x = R\sin\theta$ of the bead on the hoop.
3. A ball of mass $m$ flies straight up and down, with $\mathcal{L} = \tfrac12 m\dot z^2 - mgz$. Write Lagrange's equation. Does $\mathcal{L}$ keep its value during the flight?
4. Why does the step from @eq:cns-dalembert-q to @eq:lag-inertia-q fail for a coin that rolls on a table?
:::
