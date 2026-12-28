---
title: The effective potential
---

The body of mass $\mu$ moves in a plane, with two constants, $\ell$ and $E$. This section uses them to turn the motion in the plane into a motion along the one coordinate $r$. The result is the effective potential of M1 (@eq:effective-potential), now for any central force, with the time and the angle as integrals.

## The radial equation

Lagrange's equation for $r$, from @eq:orb-polar-lagrangian, is

$$ \mu\ddot r = \mu r\dot\phi^2 - U'(r) . $$ {#eq:orb-radial}

The first term on the right is the centripetal term of polar coordinates. Put $\dot\phi = \ell/(\mu r^2)$ from @eq:orb-ell into it. Then $\mu r\dot\phi^2 = \ell^2/(\mu r^3)$, and

$$ \mu\ddot r = -\frac{\mathrm{d}}{\mathrm{d}r}\left(U(r) + \frac{\ell^2}{2\mu r^2}\right) = -U_\mathrm{eff}'(r) , \qquad U_\mathrm{eff}(r) = U(r) + \frac{\ell^2}{2\mu r^2} . $$ {#eq:orb-ueff}

The [[effective-potential]] $U_\mathrm{eff}$ is the true potential plus a barrier $\ell^2/(2\mu r^2)$ that grows fast near the centre. The barrier is the kinetic energy of the motion round the centre, $\tfrac12\mu r^2\dot\phi^2$, written with the constant $\ell$. Put $\ell$ into the equation of motion, never into $\mathcal{L}$: put into $\mathcal{L}$, the barrier gets the wrong sign, as @exr:noe-wrong-sign showed for the marble in a bowl.

The energy @eq:orb-energy takes the same form:

$$ E = \tfrac12\mu\dot r^2 + U_\mathrm{eff}(r) . $$ {#eq:orb-radial-energy}

This is the energy of a particle of mass $\mu$ on a line, in the potential $U_\mathrm{eff}$. All the tools of the energy diagrams of M1 apply. The body can be only where $U_\mathrm{eff}(r) \le E$. It turns back in $r$ where $U_\mathrm{eff}(r) = E$, at a [[turning-point]]. A bound orbit swings between a near point $r_1$ and a far point $r_2$ (@fig:orb-ueff a). The two points are the apses of the orbit. At each of them $\dot r = 0$, so the velocity is at right angles to the radius.

::: figure fig:orb-ueff {fig=m3-05-ueff interactive=orb-effective width=1}
Effective potentials, in units with $\mu = 1$. (a) For $U = -\kappa/r$ with $\kappa = 1$, and three values of $\ell$. The level $E = -0.42$ meets the curve of $\ell = 1$ at the turning points $r_1 = 0.714$ and $r_2 = 1.667$. (b) For $U = \tfrac12 kr^2$ with $k = 1$ and $\ell = 1$: the potential (dashed), the barrier (dotted) and their sum. The level $E = 1.5$ meets it at $0.618$ and $1.618$.
:::

For the pull of gravity, $U = -\kappa/r$, the barrier wins near the centre and $U$ wins far away. The curve has one minimum, and each $E$ between that minimum and zero gives a bound orbit between two apses. For a spring, $U = \tfrac12 kr^2$, the curve rises at both ends, so every orbit is bound.

In the moving version of @fig:orb-ueff you set $\ell$ and $E$ for the pull $U = -1/r$, in units with $\mu = \kappa = 1$. The level line meets the curve at the turning points, and the orbit beside it swings between them. At $\ell = 1$ and $E = -0.42$ they are $0.714$ and $1.667$, as in (a). Lower $E$ to the minimum $-1/(2\ell^2)$ and the orbit becomes a circle. Raise $E$ to zero or above and the far point is gone: the orbit opens.

::: example ex:orb-puck (The puck on a spring)
*Problem.* The puck of @ex:noe-puck, of mass \qty{0.10}{kg}, is tied to a pin by a spring of $k = \qty{4.0}{N/m}$ and of zero length when slack, so that $U = \tfrac12 kr^2$. It starts at $(\qty{0.20}{m}, 0)$ with the velocity $(\qty{0.30}{m/s}, \qty{0.60}{m/s})$. Find its nearest and farthest distances from the pin.

*Solution.* The pin is fixed, so $\mu = m$. The constants are

$$ \ell = m(xv_y - yv_x) = (\qty{0.10}{kg})(\qty{0.20}{m})(\qty{0.60}{m/s}) = \qty{0.012}{kg.m^2/s} , $$

$$ E = \tfrac12 mv^2 + \tfrac12 kr^2 = \qty{0.0225}{J} + \qty{0.0800}{J} = \qty{0.1025}{J} . $$

At an apse $E = \ell^2/(2mr^2) + \tfrac12 kr^2$. Multiply by $r^2$: this is a quadratic in $r^2$,

$$ \tfrac12 k\,r^4 - E\,r^2 + \frac{\ell^2}{2m} = 0 , \qquad r^2 = \frac{E \pm \sqrt{E^2 - k\ell^2/m}}{k} . $$

With the numbers, $r^2 = \qty{0.04285}{m^2}$ or \qty{0.008402}{m^2}, so $r_2 = \qty{0.2070}{m}$ and $r_1 = \qty{0.0917}{m}$.

*Check.* Chapter 4 found the orbit of this puck from its three constants: an ellipse of \qty{0.207}{m} by \qty{0.092}{m} about the pin. The apses are the ends of its two axes. The area of the ellipse is also fixed by equal areas. In one period $2\pi\sqrt{m/k} = \qty{0.993}{s}$ the line sweeps $\ell/(2m)$ times the period, \qty{0.0596}{m^2}, and $\pi(\qty{0.2070}{m})(\qty{0.0917}{m}) = \qty{0.0596}{m^2}$.
:::

## The time and the angle as integrals

@eq:orb-radial-energy can be solved for the radial speed, $\dot r = \pm\sqrt{(2/\mu)(E - U_\mathrm{eff})}$. Then the time to go from $r_a$ to $r_b$, and the angle turned in that time, $\mathrm{d}\phi = (\ell/\mu r^2)\,\mathrm{d}t$, are

$$ t = \int_{r_a}^{r_b}\frac{\mathrm{d}r}{\sqrt{(2/\mu)\,(E - U_\mathrm{eff}(r))}} , \qquad \phi = \int_{r_a}^{r_b}\frac{\ell\,\mathrm{d}r}{\mu r^2\sqrt{(2/\mu)\,(E - U_\mathrm{eff}(r))}} . $$ {#eq:orb-quadrature}

These integrals, the quadratures, solve the motion for any $U(r)$. Often they cannot be done in closed form, but a computer does them in a moment.

At a turning point the root in the bottom of each integral goes to zero. The integral is still finite. Near a turning point $r_1$ the difference $E - U_\mathrm{eff}$ grows in proportion to $r - r_1$, and $\int\mathrm{d}r/\sqrt{r - r_1}$ converges (math3:N1). So the body reaches its turning point in a finite time and turns back. The case where the integral fails to converge is the subject of @exr:orb-creep.

::: example ex:orb-fall (A fall into the Sun)
*Problem.* Stop the Earth in its orbit and let it fall straight towards the Sun from $r_0 = \qty{1}{au}$. Ignore the size of the Sun. How long does it take to reach \qty{0.5}{au}, and to reach the centre?

*Solution.* With no motion round the Sun, $\ell = 0$ and $U_\mathrm{eff} = U = -GM_\odot\mu/r$. With $E = U(r_0)$ the energy gives $\dot r^2 = 2GM_\odot(1/r - 1/r_0)$, where $GM_\odot$ stands for $\const{GM_sun}$ and the mass of the Earth is left out. So

$$ t = \int_r^{r_0}\frac{\mathrm{d}r'}{\sqrt{2GM_\odot(1/r' - 1/r_0)}} = \sqrt{\frac{r_0}{2GM_\odot}}\int_r^{r_0}\sqrt{\frac{r'}{r_0 - r'}}\,\mathrm{d}r' . $$

Put $r' = r_0\cos^2\eta$. Then $\mathrm{d}r' = -2r_0\cos\eta\sin\eta\,\mathrm{d}\eta$ and the root is $\cos\eta/\sin\eta$, so

$$ t = \sqrt{\frac{r_0^3}{2GM_\odot}}\int_0^\eta 2\cos^2\eta'\,\mathrm{d}\eta' = \sqrt{\frac{r_0^3}{2GM_\odot}}\left(\eta + \tfrac12\sin 2\eta\right) , \qquad \cos^2\eta = \frac{r}{r_0} . $$ {#eq:orb-fall}

The constant is $\sqrt{r_0^3/2GM_\odot} = \qty{3.55e6}{s} = \qty{41.1}{d}$. At \qty{0.5}{au}, $\eta = \pi/4$, and $t = (\pi/4 + \tfrac12)(\qty{41.1}{d}) = \qty{52.8}{d}$. At the centre, $\eta = \pi/2$, and $t = (\pi/2)(\qty{41.1}{d}) = \qty{64.6}{d}$ (@fig:orb-fall).

*Check.* A fall along a line is the limit of a thin ellipse with the Sun at one end and the far point at $r_0$. Its semi-major axis is $r_0/2$, so by Kepler's third law its period is the year divided by $2^{3/2}$, \qty{129.1}{d}. The fall from the far point to the Sun is half of it, \qty{64.6}{d}.
:::

::: figure fig:orb-fall {fig=m3-05-fall width=0.65}
A body let go at rest \qty{1}{au} from the Sun falls straight in, from @eq:orb-fall. It takes \qty{52.8}{d} to fall half way and \qty{64.6}{d} to reach the centre: the last half takes less than a quarter of the time.
:::

## Circular orbits and their stability

A circular orbit sits at the bottom or the top of $U_\mathrm{eff}$, where $U_\mathrm{eff}'(r_0) = 0$. With @eq:orb-ueff this fixes $\ell$:

$$ U'(r_0) = \frac{\ell^2}{\mu r_0^3} . $$ {#eq:orb-circle}

The left side is the pull towards the centre, and the right side is $\mu r_0\dot\phi^2$, the mass times the centripetal acceleration. So a circle needs a force that pulls inward, $U' > 0$.

Is the circle stable? Give the body a small push in $r$. If $U_\mathrm{eff}$ has a minimum at $r_0$, the body swings about $r_0$ with the angular frequency $\omega_r$, where $\mu\omega_r^2 = U_\mathrm{eff}''(r_0)$, as in M2. From @eq:orb-ueff, $U_\mathrm{eff}'' = U'' + 3\ell^2/(\mu r^4)$, and with @eq:orb-circle the last term is $3U'(r_0)/r_0$. The rate round the circle is $\dot\phi^2 = U'(r_0)/(\mu r_0)$. So the ratio of the two rates is

$$ \frac{\omega_r^2}{\dot\phi^2} = 3 + \frac{r_0 U''(r_0)}{U'(r_0)} . $$ {#eq:orb-ratio}

For a force that varies as a power of the distance, $F = -kr^n$ with $k > 0$, we have $U' = kr^n$ and $r_0U''/U' = n$, so

$$ \frac{\omega_r^2}{\dot\phi^2} = n + 3 . $$ {#eq:orb-power-ratio}

The circle is stable when $n + 3 > 0$, a force that falls off more slowly than $1/r^3$. @fig:orb-stability shows the three cases. For $n = -2$ the circle sits at a minimum. For $n = -3$ the barrier and the pull have the same form, and with the $\ell$ of the circle they cancel exactly: $U_\mathrm{eff}$ is flat. For $n = -4$ the circle sits at a maximum, and the smallest push sends the body in or out.

::: figure fig:orb-stability {fig=m3-05-stability width=0.7}
Effective potentials for the forces $-k/r^2$, $-k/r^3$ and $-k/r^4$, each with the $\ell$ of a circular orbit at $r = 1$ (units with $\mu = k = 1$). The circle is stable at a minimum for $n = -2$, has no restoring force for $n = -3$, and is unstable at a maximum for $n = -4$.
:::

The ratio @eq:orb-power-ratio also says how the orbit looks. For gravity, $n = -2$, the ratio is 1, so $\omega_r = \dot\phi$: the radius swings in and out once in each turn, so the orbit closes after one turn, as M1 found (@sec:circular-orbits). For a spring, $n = 1$, the ratio is 4, so $\omega_r = 2\dot\phi$: the radius swings twice in each turn. For other powers the two rates do not match, and the orbit does not close after one turn. The next section finds the shape.

::: check chk:orb-effective
1. For $U = -\kappa/r$, find the radius of the circular orbit with angular momentum $\ell$, and the energy of that orbit.
2. A body on a circle in $U = \tfrac12 kr^2$ gets a small push outward. How many times does its distance swing in and out in one turn?
3. Use @eq:orb-ratio to show that a circle is always stable when the force pulls inward and grows outward, $U' > 0$ and $U'' > 0$.
4. In @ex:orb-fall, how long does the body take to fall from \qty{0.5}{au} to the centre? Why is it so much shorter than the time to fall the first half?
:::
