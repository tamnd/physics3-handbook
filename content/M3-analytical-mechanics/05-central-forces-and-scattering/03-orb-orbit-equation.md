---
title: The shape of an orbit
---

The quadratures of @eq:orb-quadrature give $t(r)$ and $\phi(r)$. To see the shape of an orbit we want $r$ as a function of $\phi$, with no time in it. M1 found the equation for gravity (@sec:binet). This section derives it for any central force from the radial equation, solves it for gravity and for a spring, and asks which forces give orbits that close.

## The equation of the orbit

Use the angle as the variable in place of the time, and $u = 1/r$ in place of $r$. Write a prime for $\mathrm{d}/\mathrm{d}\phi$. With $\dot\phi = \ell u^2/\mu$ from @eq:orb-ell,

$$ \dot r = -\frac{1}{u^2}\,u'\dot\phi = -\frac{\ell}{\mu}\,u' , \qquad \ddot r = -\frac{\ell}{\mu}\,u''\dot\phi = -\frac{\ell^2u^2}{\mu^2}\,u'' . $$

Put these into the radial equation @eq:orb-radial, with $\mu r\dot\phi^2 = \ell^2u^3/\mu$ and $U'(r) = -u^2\,\mathrm{d}U/\mathrm{d}u$, and divide by $-\ell^2u^2/\mu$:

$$ u'' + u = -\frac{\mu}{\ell^2}\,\frac{\mathrm{d}U}{\mathrm{d}u} . $$ {#eq:orb-binet}

This is the orbit equation, the Binet equation of @eq:binet for any $U$. The energy gives a first integral of it. With $\dot r = -(\ell/\mu)u'$, @eq:orb-radial-energy becomes

$$ u'^2 + u^2 = \frac{2\mu}{\ell^2}\,\bigl(E - U\bigr) . $$ {#eq:orb-energy-u}

The left side is the barrier and the radial kinetic energy, both measured in units of $\ell^2/(2\mu)$.

## Gravity: the ellipse with the centre at a focus

For $U = -\kappa/r = -\kappa u$, the right side of @eq:orb-binet is the constant $\mu\kappa/\ell^2$. Call its inverse $p = \ell^2/(\mu\kappa)$. The equation is that of a spring with a steady force, with $\phi$ as the time:

$$ u'' + u = \frac1p , \qquad u = \frac{1 + e\cos(\phi - \varpi)}{p} . $$ {#eq:orb-kepler}

The constant $\varpi$ is the direction of the near point, and $e$ follows from the energy. Put the solution into @eq:orb-energy-u: $e^2 = 1 + 2E\ell^2/(\mu\kappa^2)$. This is the conic of @eq:orbit and @eq:ellipse-polar, with $p$ the semi-latus rectum $a(1 - e^2)$. For $E < 0$, $e < 1$ and the orbit is an ellipse with the centre of force at a focus. The solution has period $2\pi$ in $\phi$, so the orbit closes after one turn, and it has one near point (@fig:orb-ellipses a).

::: figure fig:orb-ellipses {fig=m3-05-ellipses width=1}
The same ellipse under two forces. (a) For the pull $-\kappa/r^2$ the centre of force is at a focus: in each turn there is one near point and one far point, on opposite sides of the centre. (b) For a spring, $-kr$, the centre of force is the centre of the ellipse: in each turn there are two near points and two far points.
:::

## A spring: the ellipse with the centre in the middle

For $U = \tfrac12 kr^2 = \tfrac12 k/u^2$, @eq:orb-binet reads $u'' + u = \mu k/(\ell^2u^3)$, which is not linear. But the orbit is easy to find another way. In Cartesian coordinates the two motions are separate, $\mu\ddot x = -kx$ and $\mu\ddot y = -ky$, and with the axes along the axes of the orbit, $x = X\cos\omega t$ and $y = Y\sin\omega t$, with $\omega = \sqrt{k/\mu}$. So $x^2/X^2 + y^2/Y^2 = 1$: an ellipse about the centre. In polar coordinates,

$$ \frac{1}{r^2} = \frac{\cos^2\phi}{X^2} + \frac{\sin^2\phi}{Y^2} = A + B\cos 2(\phi - \varpi) , $$ {#eq:orb-hooke}

with $A = \tfrac12(1/X^2 + 1/Y^2)$, $B = \tfrac12|1/X^2 - 1/Y^2|$, and $\varpi$ the direction of a near point. @exr:orb-hooke gets this from @eq:orb-energy-u. The $2(\phi - \varpi)$ shows two near points in each turn, $180^\circ$ apart (@fig:orb-ellipses b). From a near point to the next far point the orbit turns by $90^\circ$; for gravity it turns by $180^\circ$.

## The apsidal angle

Any bound orbit in a central force swings between its two apses $r_1$ and $r_2$. Its path is symmetric about the line from the centre to each apse, because the equations do not change when time runs backwards and $\phi$ changes sign. So the whole orbit is made of copies of one arc, from a near point to the next far point, each turned by the same angle. That angle is the **apsidal angle** $\psi$. By @eq:orb-quadrature,

$$ \psi = \int_{r_1}^{r_2}\frac{\ell\,\mathrm{d}r}{r^2\sqrt{2\mu\,(E - U(r)) - \ell^2/r^2}} . $$ {#eq:orb-psi-integral}

Gravity gives $\psi = 180^\circ$ and a spring $\psi = 90^\circ$, for every orbit. Other forces give angles that depend on the orbit. For a nearly circular orbit, @eq:orb-power-ratio gives $\psi$ at once. The radius swings in and out at the rate $\omega_r$, so it goes from its least to its largest value in the time $\pi/\omega_r$, while the angle grows by $\dot\phi\,\pi/\omega_r$:

$$ \psi = \pi\,\frac{\dot\phi}{\omega_r} = \frac{\pi}{\sqrt{n + 3}} . $$ {#eq:orb-psi-circle}

For $n = -1$ this is $127.3^\circ$, for $n = 0$ (a pull of fixed size) $103.9^\circ$, and for $n = -2.5$ $254.6^\circ$. If $2\psi$ is not a rational multiple of $360^\circ$, the near points never come back to the same place, and the orbit fills a ring between the circles $r_1$ and $r_2$: a rosette (@fig:orb-rosettes).

::: figure fig:orb-rosettes {fig=m3-05-rosettes interactive=orb-precession width=1}
Orbits of four forces $-kr^n$ that swing between $r_1 = 1$ and $r_2 = 3$ (dashed circles), from @eq:orb-binet. (a) A spring: an ellipse about the centre. (b) Gravity: an ellipse with the centre at a focus. (c) $n = -1$: $\psi = 124.3^\circ$, so each near point falls $111.4^\circ$ short of a full turn after the one before. (d) $n = -2.5$: $\psi = 259.9^\circ$, and each near point is $159.8^\circ$ past a full turn.
:::

For orbits that are not nearly circular the integral @eq:orb-psi-integral must be done in full. @fig:orb-apsidal compares the two. For orbits with $r_2 = 3r_1$ the angles differ from @eq:orb-psi-circle by a few degrees, except at $n = -2$ and $n = 1$, where they agree for every orbit.

::: figure fig:orb-apsidal {fig=m3-05-apsidal width=0.72}
The apsidal angle $\psi$ against the power $n$ of the force $-kr^n$. The curve is $180^\circ/\sqrt{n + 3}$ for nearly circular orbits, @eq:orb-psi-circle; the dots are orbits with $r_2 = 3r_1$, from @eq:orb-psi-integral. Only gravity ($180^\circ$) and the spring ($90^\circ$) give the same angle for both.
:::

## Bertrand's theorem

Which forces give closed orbits? An orbit closes when $2\psi$ is a rational multiple of $360^\circ$, so that after some number of turns the near point is back where it started. Joseph Bertrand proved in 1873 that only two forces close every bound orbit [@bertrand1873]. This is **Bertrand's theorem**: among central forces, only the pull $U = -\kappa/r$ and the spring $U = \tfrac12 kr^2$ give a closed path for every bound orbit.

The idea of the proof is in @fig:orb-apsidal. A closed orbit near a circle of any radius $r_0$ needs $\psi = \pi/\sqrt{3 + r_0U''/U'}$ to be a rational multiple of $\pi$ at every $r_0$. The angle cannot jump from one rational value to another as $r_0$ changes, so $r_0U''/U'$ must be the same at every radius, and the force is a power, $F = -kr^n$. Then wide orbits must give the same $\psi$ as narrow ones. Bertrand showed that this holds only for $n + 3 = 1$ and $n + 3 = 4$. In his words, every law of attraction allows closed orbits, but the law of nature is the only one that imposes them.

The theorem explains why the orbits of the planets close so nearly. It also turns the question around. A planet whose orbit turns slowly is pulled by something more than one inverse-square force. The next section measures that turn.

::: example ex:orb-spiral (A force from its orbit)
*Problem.* A body moves on the spiral $r = r_0e^{c\phi}$, with $c$ a constant, and the force on it points to the origin. Find the force, and the energy of the orbit.

*Solution.* Here $u = e^{-c\phi}/r_0$, so $u'' = c^2u$. The orbit equation @eq:orb-binet gives

$$ (1 + c^2)\,u = -\frac{\mu}{\ell^2}\,\frac{\mathrm{d}U}{\mathrm{d}u} , \qquad U = -\frac{\ell^2(1 + c^2)}{2\mu}\,u^2 = -\frac{\ell^2(1 + c^2)}{2\mu r^2} . $$

The force $-U'(r) = -\ell^2(1 + c^2)/(\mu r^3)$ pulls in as $1/r^3$. With $u' = -cu$, @eq:orb-energy-u gives $(c^2 + 1)u^2 = (2\mu/\ell^2)E + (1 + c^2)u^2$, so $E = 0$.

*Check.* A $1/r^3$ pull has the form of the barrier. Its $U_\mathrm{eff} = (\ell^2 - \ell^2(1 + c^2))/(2\mu r^2) = -c^2\ell^2/(2\mu r^2)$ has no minimum, so no circle is stable, as @eq:orb-power-ratio says for $n = -3$. With $E = 0$ the body spirals out to infinity one way and in to the centre the other way.
:::

::: check chk:orb-orbit-equation
1. Find the force for which $u'' + u = 0$. Describe its orbits.
2. An orbit in $U = -\kappa/r$ has $E = 0$. Find $e$, and name the orbit.
3. Find the apsidal angle of a nearly circular orbit for the force $-kr^2$. Does the orbit close?
4. A force gives $\psi = 135^\circ$ for every bound orbit. After how many turns does an orbit close? Does Bertrand's theorem allow such a force?
:::
