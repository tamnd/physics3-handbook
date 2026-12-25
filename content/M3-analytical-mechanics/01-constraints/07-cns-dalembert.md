---
title: D'Alembert's principle
---

The principle of virtual work holds only for bodies at rest. But the bead on the hoop moves, and so does the Atwood machine. M1 showed a way to turn a motion into a balance: in an accelerated frame, add an inertial force $-m\mathbf{A}$ and treat the body as if it were at rest (@eq:linear-inertial-force). D'Alembert did the same for each particle of a moving system in 1743 [@dalembert1743]. This section follows him, and the forces of constraint drop out of the motion as they did out of the balance.

## Motion as a balance

Write Newton's second law for particle $i$ as

$$ \mathbf{F}_i^{(\mathrm{a})} + \mathbf{F}_i^{(\mathrm{c})} - m_i\ddot{\mathbf{r}}_i = 0 . $$

The last term, $-m_i\ddot{\mathbf{r}}_i$, has the form of a force. It is the [[inertial-force|inertial force]] of the particle, as in @sec:inertial-force, but each particle now has its own. With it the three terms balance, as forces on a body at rest do. Take the dot product with a virtual displacement and add over the particles. The forces of ideal constraints drop out by @eq:cns-ideal, and what is left is **d'Alembert's principle**:

$$
\sum_{i=1}^{N} \bigl(\mathbf{F}_i^{(\mathrm{a})} - m_i\ddot{\mathbf{r}}_i\bigr)\cdot\delta\mathbf{r}_i = 0 \quad \text{for every virtual displacement.}
$$ {#eq:cns-dalembert}

For a system at rest it is the principle of virtual work. For a moving system it gives the equations of motion. Again the forces of the constraints never enter, so the equations hold the applied forces, the masses and the accelerations only.

## The bead and the Atwood machine again

Take the bead on the fixed hoop, with $\theta$ from the bottom. Its position is $\mathbf{r} = R(\sin\theta, -\cos\theta)$, and a virtual displacement is $\delta\mathbf{r} = R\,\mathbf{e}_\theta\,\delta\theta$, along the wire (@fig:cns-inertial). The weight has the component $-mg\sin\theta$ along $\mathbf{e}_\theta$. The acceleration has the component $R\ddot\theta$ along $\mathbf{e}_\theta$ and the component $R\dot\theta^2$ toward the centre, which is at right angles to $\delta\mathbf{r}$. @eq:cns-dalembert gives

$$ \bigl(-mg\sin\theta - mR\ddot\theta\bigr)R\,\delta\theta = 0 , \qquad \ddot\theta = -\frac{g}{R}\sin\theta . $$

This is the equation of the pendulum, as the energy of @ex:cns-hoop-two-ways gave, and the push of the wire did not appear. Here no energy was used, so the method does not need the forces of constraint to do zero real work. It needs them to do zero virtual work.

::: figure fig:cns-inertial {fig=m3-01-inertial width=0.6}
D'Alembert's principle for the bead on the hoop. The weight $m\mathbf{g}$ and the inertial force $-m\ddot{\mathbf{r}}$ act on the bead, with the push of the wire dashed. In the virtual displacement $\delta\mathbf{r}$ along the wire, the push does no work, and the virtual works of the other two sum to zero.
:::

For the Atwood machine of @ex:cns-atwood, let mass 1 rise by $\delta y$ and mass 2 fall by $\delta y$. Mass 1 has the acceleration $\ddot y$ upward and mass 2 the acceleration $\ddot y$ downward. @eq:cns-dalembert gives

$$ (-m_1 g - m_1\ddot y)\,\delta y + (m_2 g - m_2\ddot y)\,\delta y = 0 , \qquad \ddot y = \frac{m_2 - m_1}{m_1 + m_2}\, g , $$

which is @eq:atwood-a again, in one line and with no tension.

## The bead on the turning hoop

The energy method failed for the turning hoop of @sec:cns-holonomic, because the motor does work. Newton's laws work, but they need the push of the hoop, which has a part in the plane of the hoop and a part across it. Both are unknown, and the acceleration of the bead in three dimensions has four terms. D'Alembert's principle uses only the part along the wire.

::: example ex:cns-turning-hoop (The bead on a turning hoop)
*Problem.* A hoop of radius $R = \qty{0.20}{m}$ turns about its vertical diameter at the steady rate $\Omega$. A bead slides on it without friction. Find the equation of motion of the angle $\theta$ from the bottom. Find where the bead can stay at rest on the hoop when $\Omega = \qty{5.0}{rad/s}$, and where when $\Omega = \qty{10.0}{rad/s}$.

*Solution by d'Alembert's principle.* The position is @eq:cns-turning-hoop. At a frozen time the bead can move only along the wire, so $\delta\mathbf{r} = R\,\mathbf{e}_\theta\,\delta\theta$ with $\mathbf{e}_\theta = (\cos\theta\cos\Omega t,\ \cos\theta\sin\Omega t,\ \sin\theta)$. Differentiate @eq:cns-turning-hoop twice and keep only the part of $\ddot{\mathbf{r}}$ along $\mathbf{e}_\theta$:
$$ \ddot{\mathbf{r}}\cdot\mathbf{e}_\theta = R\ddot\theta - R\Omega^2\sin\theta\cos\theta . $$
The other terms, $R\dot\theta^2$ toward the centre and $2R\Omega\dot\theta\cos\theta$ across the hoop, are at right angles to $\delta\mathbf{r}$. The weight gives $-mg\sin\theta$ along $\mathbf{e}_\theta$, as before. @eq:cns-dalembert gives $\bigl(-mg\sin\theta - mR\ddot\theta + mR\Omega^2\sin\theta\cos\theta\bigr)R\,\delta\theta = 0$, so

$$
\ddot\theta = \Bigl(\Omega^2\cos\theta - \frac{g}{R}\Bigr)\sin\theta .
$$ {#eq:cns-turning-hoop-motion}

The bead can rest where $\ddot\theta = 0$: at the bottom, at the top, and where $\cos\theta = g/(R\Omega^2)$. The third place exists only when $g/(R\Omega^2) < 1$, that is above the rate $\Omega_\mathrm{c} = \sqrt{g/R} = \qty{7.00}{rad/s}$. At $\qty{5.0}{rad/s}$ the bead rests only at the bottom or the top. At $\qty{10.0}{rad/s}$ it can also rest where $\cos\theta = 0.4905$, at $\theta = 60.6^\circ$, on either side of the axle.

*Check by Newton's laws.* At rest on the hoop, the bead moves round a horizontal circle of radius $R\sin\theta$ at the rate $\Omega$. The push $F_\mathrm{N}$ of the hoop then points to the centre of the hoop. Its vertical part holds the weight, $F_\mathrm{N}\cos\theta = mg$. Its horizontal part gives the acceleration toward the axle, $F_\mathrm{N}\sin\theta = mR\Omega^2\sin\theta$. Divide: $\cos\theta = g/(R\Omega^2)$, as above.
:::

Which of the places of rest are stable? Near the bottom $\theta$ is small, and @eq:cns-turning-hoop-motion becomes $\ddot\theta \approx (\Omega^2 - g/R)\,\theta$. Below $\Omega_\mathrm{c}$ the bracket is negative, and the bead swings about the bottom. Above $\Omega_\mathrm{c}$ it is positive, and the bead runs away from the bottom to one of the two tilted places, which are stable (@exr:cns-turning-small). @fig:cns-turning-balance shows the places of rest against the rate. One stable state splits into two at $\Omega_\mathrm{c}$, as the rate goes up.

::: figure fig:cns-turning-balance {fig=m3-01-turning-balance width=0.75}
The places where the bead can rest on the turning hoop of radius \qty{0.20}{m}, against the rate $\Omega$. Below $\Omega_\mathrm{c} = \qty{7.00}{rad/s}$ only the bottom is stable. Above it the bottom is unstable (dashed), and the bead rests at $\cos\theta = g/(R\Omega^2)$ on either side. The dots mark the rates of @ex:cns-turning-hoop.
:::

## The step to Lagrange's equations

Write the virtual displacements of @eq:cns-dalembert in the generalized coordinates with @eq:cns-virtual-displacement, and use the generalized forces of @eq:cns-generalized-force. D'Alembert's principle becomes

$$
\sum_{j=1}^{n} \Bigl[\, Q_j - \sum_{i=1}^{N} m_i\ddot{\mathbf{r}}_i\cdot\frac{\partial\mathbf{r}_i}{\partial q_j} \Bigr]\,\delta q_j = 0 .
$$ {#eq:cns-dalembert-q}

For holonomic constraints the $\delta q_j$ are independent, so each bracket is zero. That gives $n$ equations of motion for $n$ coordinates, with no forces of constraint. The inner sum still holds the accelerations of the particles. Chapter 2 writes it through the kinetic energy $K(q, \dot q, t)$ only, and the brackets become Lagrange's equations, as Lagrange found in 1788 [@lagrange1788].
