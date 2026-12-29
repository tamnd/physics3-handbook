---
title: One coordinate left
---

The top has three angles and three constants, $p_\psi$, $p_\phi$ and $E$. The two momenta fix $\dot\psi$ and $\dot\phi$ at each tilt, by @eq:gyr-phidot, so only the tilt is left to find, and the energy gives it. The result has the form of a particle on a line in a potential, as the radius of an orbit had in @sec:orb-effective.

## The effective potential

Put $\dot\phi$ from @eq:gyr-phidot into the energy @eq:gyr-energy. Do it in the energy and not in the Lagrangian, since the Lagrangian would give the wrong sign to the new term (@sec:noe-cyclic). Move the constant energy of the spin to the left, and call $E' = E - p_\psi^2/2I_3$. Then

$$ E' = \tfrac12 I_1\dot\theta^2 + V(\theta) , \qquad V(\theta) = \frac{(p_\phi - p_\psi\cos\theta)^2}{2I_1\sin^2\theta} + mgl\cos\theta . $$ {#eq:gyr-veff}

The tilt moves like a particle of mass $I_1$ in the effective potential $V$. The first term is the energy of the swing round the vertical. Like the barrier of an orbit, it grows without bound at $\theta = 0$ and $\theta = \pi$, unless $p_\phi = \pm p_\psi$. So the axis cannot reach the vertical unless its two momenta match. The second term is the weight, and between the two ends $V$ has a single minimum.

## Turning points

Can the tilt grow until the top lies flat? Not if $E'$ is too small. Since $\tfrac12 I_1\dot\theta^2 \ge 0$, the tilt stays where $V(\theta) \le E'$. The line at the height $E'$ cuts the well of $V$ at two angles, $\theta_1 < \theta_2$, the turning points of the tilt (@fig:gyr-potential). There $\dot\theta = 0$ and the axis turns back, so the tilt swings for ever between $\theta_1$ and $\theta_2$. This swing is the nod of M1, the nutation. If $E'$ sits at the bottom of the well, the two turning points merge and the tilt stays fixed. That is the steady precession of @sec:gyr-precession.

::: figure fig:gyr-potential {fig=m3-08-potential width=1}
The top of @fig:gyr-opening, spun at 20 turns a second and let go at rest at $30^\circ$. (a) The effective potential $V(\theta)$, in millijoules. The line $E'$ cuts it at the turning points $30^\circ$ and $38.1^\circ$, and the well has its bottom near $33.8^\circ$. (b) The same motion in $u = \cos\theta$: the cubic $f(u) = \dot u^2$ is positive between its roots $u_2 = 0.787$ and $u_1 = 0.866$.
:::

## The cubic

The turning points are easier to find in $u = \cos\theta$, with $\dot u = -\sin\theta\,\dot\theta$ and $\sin^2\theta = 1 - u^2$. Multiply @eq:gyr-veff by $2(1 - u^2)/I_1$ and write

$$ \alpha = \frac{2E'}{I_1} , \qquad \beta = \frac{2mgl}{I_1} , \qquad a = \frac{p_\psi}{I_1} , \qquad b = \frac{p_\phi}{I_1} . $$

The equation becomes

$$ \dot u^2 = f(u) = (1 - u^2)(\alpha - \beta u) - (b - au)^2 . $$ {#eq:gyr-cubic}

The function $f$ is a cubic in $u$, with the term $\beta u^3$ leading. At the ends of the range it is negative or zero, $f(\pm1) = -(b \mp a)^2$, and for large $u$ it is positive. A real motion needs $f \ge 0$ somewhere between $-1$ and $1$, so $f$ has two roots $u_2 \le u_1$ there and a third root above $1$ (math3:N1). The third root has no meaning for the motion, and the other two are $\cos\theta_2$ and $\cos\theta_1$.

Does the tilt reach a turning point in a finite time? Near a single root $f(u)$ is close to $c\,(u_1 - u)$, so the time to get there is $\int\mathrm{d}u/\sqrt{c\,(u_1 - u)}$. This integral converges (math3:N1), as it did for an orbit, so the tilt arrives, turns back, and the nod has the period

$$ T_\theta = 2\int_{u_2}^{u_1} \frac{\mathrm{d}u}{\sqrt{f(u)}} . $$ {#eq:gyr-nod-period}

::: example ex:gyr-let-go (A top let go at rest)
*Problem.* The top of @fig:gyr-opening spins at 20 turns a second, $\omega_3 = \qty{125.66}{rad/s}$. It is held with its axis at $\theta_0 = 30^\circ$ and let go with $\dot\theta = \dot\phi = 0$. Find how far the axis dips, and compare the same start at 100 turns a second.

*Estimate.* At the start the axis is at rest, so the swing round the vertical has no energy. As the axis dips, the weight gives energy to the swing. The spin turns that swing into a lift, so the dip stays small for a fast top. A slow spin should let the axis drop several degrees, and a fast one only a fraction of a degree.

*Solution.* At the start @eq:gyr-momenta gives $p_\phi = p_\psi u_0$, with $u_0 = \cos\theta_0$, and $E' = mgl\,u_0$. So $b = au_0$ and $\alpha = \beta u_0$, and @eq:gyr-cubic splits into two factors,
$$ f(u) = (u_0 - u)\left[\beta(1 - u^2) - a^2(u_0 - u)\right] . $$
One root is $u_0$ itself, so the top starts at a turning point, the higher one. The bracket vanishes at $u^2 - 2\lambda u + 2\lambda u_0 - 1 = 0$, with $\lambda = a^2/2\beta = p_\psi^2/(4I_1 mgl)$. Its root below $1$ is
$$ u_2 = \lambda - \sqrt{\lambda^2 - 2\lambda u_0 + 1} . $$
With $p_\psi = \qty{2.827e-3}{kg m^2/s}$, $\lambda = 2.415$ and $u_2 = 0.7873$, so $\theta_2 = 38.06^\circ$ and the axis dips by $8.06^\circ$. The third root is $\lambda + \sqrt{\cdots} = 4.04$, above $1$ as it must be. At 100 turns a second $\lambda$ grows 25 times, to $60.39$, and $\theta_2 = 30.240^\circ$, so the dip shrinks to $0.240^\circ$.

*Check.* For large $\lambda$ the dip is small, and the bracket gives $u_0 - u_2 \approx \sin^2\theta_0/2\lambda$, or
$$ \theta_2 - \theta_0 \approx \frac{2I_1\,mgl\sin\theta_0}{I_3^2\omega_3^2} . $$
This gives $0.237^\circ$ at 100 turns a second and $5.93^\circ$ at 20. The dip goes as $1/\omega_3^2$, and the rule holds well for the fast top but falls short by a quarter for the slow one. The simulation of @fig:gyr-opening reaches $38.06^\circ$, and @eq:gyr-nod-period gives the period of the nod, \qty{0.153}{s}, as the simulation does.
:::

::: check chk:gyr-effective
1. Put $\dot\phi$ from @eq:gyr-phidot into the Lagrangian instead of the energy. What goes wrong with the term of the swing?
2. A top has $p_\phi = p_\psi$. What is $V(0)$, and what can its axis do that other tops cannot?
3. The cubic of a top has a double root between $-1$ and $1$. What does the axis do?
:::
