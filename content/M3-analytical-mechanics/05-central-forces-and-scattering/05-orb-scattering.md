---
title: The angle of a deflection
---

So far the body has stayed near the centre. Now it comes in from far away, passes the centre once and goes off to far away again. Its energy is positive and its orbit is open. The question is no longer the shape of a closed orbit but the angle through which the body is turned. This section finds that angle for any central force, and works it out for a hard sphere and for the push between two charges.

## Impact parameter and scattering angle

Far from the centre the force is negligible, and the body moves on a straight line at the speed $v_\infty$. Two numbers fix its path. The [[impact-parameter]] $b$ is the distance from the centre to the line along which the body comes in. The [[scattering-angle]] $\Theta$ is the angle between the direction in which it comes in and the direction in which it leaves (@fig:orb-deflection a). M1 used both for two hard discs (@sec:collisions-in-2d). Here they describe the relative motion of two bodies, so $\Theta$ is the angle in the [[centre-of-mass-frame]], the angle that M1 wrote $\theta'$.

The two numbers fix the two constants of the motion. Far away $U = 0$, so

$$ E = \tfrac12\mu v_\infty^2 , \qquad \ell = \mu v_\infty b . $$ {#eq:orb-far-constants}

The angular momentum is the momentum $\mu v_\infty$ times the distance of its line from the centre. A body that comes in along a line through the centre has $\ell = 0$ and moves on that line.

::: figure fig:orb-deflection {fig=m3-05-deflection width=1}
(a) A body comes in at the impact parameter $b$, turns at the nearest distance $r_\mathrm{min}$ and leaves at the scattering angle $\Theta$. The path is symmetric about the line through the centre and the near point. From far away to the near point the radius turns by $\phi_0$, and $\Theta = 180^\circ - 2\phi_0$. (b) Paths that bounce off a hard sphere of radius $a$. The angle of incidence equals the angle of reflection, so $b = a\cos(\Theta/2)$.
:::

## The integral for the angle

The angle turned by the radius is the quadrature @eq:orb-quadrature. Put the constants @eq:orb-far-constants into it. The root becomes $(2/\mu)(E - U_\mathrm{eff}) = v_\infty^2\,(1 - b^2/r^2 - U/E)$, and $\ell/\mu = v_\infty b$, so the speed $v_\infty$ cancels. From far away to the near point the radius turns by

$$ \phi_0 = \int_{r_\mathrm{min}}^\infty\frac{b\,\mathrm{d}r}{r^2\sqrt{1 - b^2/r^2 - U(r)/E}} , \qquad \Theta = \pi - 2\phi_0 . $$ {#eq:orb-deflection}

The nearest distance $r_\mathrm{min}$ is the turning point, where the root is zero:

$$ 1 - \frac{b^2}{r_\mathrm{min}^2} - \frac{U(r_\mathrm{min})}{E} = 0 . $$ {#eq:orb-rmin}

The second half of the path is the first half run backwards in time and reflected in the line through the near point. So the radius turns by $\phi_0$ again on the way out, by $2\phi_0$ in all, and the body leaves at $\pi - 2\phi_0$ from the direction it came in.

Three things follow from @eq:orb-deflection before any integral is done. The angle depends on $b$ and on $E$, never on the mass: the mass comes in only through $E$. It depends on the force only through the ratio $U/E$. So a force twice as strong turns a body of twice the energy through the same angle. And a body with no force at all has $U = 0$ and $\phi_0 = \arcsin 1 = \pi/2$, so $\Theta = 0$, as it should.

For a pull, $U < 0$, the radius can turn by more than $\pi/2$, and $\Theta$ comes out negative. The body then leaves on the other side of the centre. A counter sees only the size of the angle, so it counts $|\Theta|$.

## A hard sphere

The simplest target is a hard sphere of radius $a$: $U = 0$ for $r > a$, and no body can get inside. A body with $b > a$ misses and goes straight on. A body with $b < a$ bounces at $r_\mathrm{min} = a$. Outside the sphere $U = 0$, and with $x = b/r$ the integral @eq:orb-deflection is

$$ \phi_0 = \int_0^{b/a}\frac{\mathrm{d}x}{\sqrt{1 - x^2}} = \arcsin\frac{b}{a} , \qquad b = a\cos\frac{\Theta}{2} . $$ {#eq:orb-hard-sphere}

This is the law of the hard discs of M1 (@eq:hard-disc-angle), now for any $b$ in three dimensions. A head-on body, $b = 0$, comes straight back. A body that grazes the sphere, $b \to a$, is hardly turned. In between, the angle of incidence equals the angle of reflection at the point of contact (@fig:orb-deflection b).

## The push between two charges

Two charges $q_1$ and $q_2$ of the same sign push each other with the potential energy $U = k/r$, where $k = q_1q_2/(4\pi\varepsilon_0) > 0$. The ratio $U/E$ in @eq:orb-deflection is $d/r$, with

$$ d = \frac{k}{E} , $$ {#eq:orb-d}

the distance at which a body sent straight at the centre stops and turns back. Put $u = 1/r$. The root is $\sqrt{1 - du - b^2u^2}$, and completing the square turns the integral into an arcsine (@exr:orb-coulomb-integral). The result is

$$ \tan\frac{\Theta}{2} = \frac{d}{2b} , \qquad b = \frac{k}{2E}\cot\frac{\Theta}{2} . $$ {#eq:orb-coulomb-angle}

A body sent at the impact parameter $b = d/2$ is turned through $90^\circ$. A body with $b \gg d$ is turned through the small angle $d/b$. For a pull, $k < 0$, the same formula holds with $|k|$, and the body swings round the centre to the other side.

The nearest distance comes from @eq:orb-rmin, a quadratic in $r_\mathrm{min}$: $r_\mathrm{min}^2 - d\,r_\mathrm{min} - b^2 = 0$. With @eq:orb-coulomb-angle its root is

$$ r_\mathrm{min} = \frac{d}{2}\left(1 + \frac{1}{\sin(\Theta/2)}\right) . $$ {#eq:orb-rmin-coulomb}

A body turned straight back, $\Theta = 180^\circ$, comes to $d$. A body turned through $90^\circ$ comes to $(1 + \sqrt2)\,d/2 = 1.21\,d$. The path is a hyperbola, a [[conic-orbit]] with the centre at the outer focus (@exr:orb-hyperbola).

::: example ex:orb-closest (How close does an alpha particle come to gold?)
*Problem.* An alpha particle of kinetic energy \qty{7.7}{MeV} comes at a gold nucleus at rest. The masses are \qty{4.0026}{u} and \qty{196.97}{u}, the charges $2e$ and $79e$, and $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$. Find $d$, the impact parameter for $90^\circ$, and how close the alpha comes then.

*Solution.* The energy in @eq:orb-deflection is the energy of the relative motion, $E = \tfrac12\mu v_\infty^2$. The alpha has $\tfrac12 m_1v_\infty^2 = \qty{7.7}{MeV}$, so $E = (\mu/m_1)(\qty{7.7}{MeV}) = (m_2/M)(\qty{7.7}{MeV}) = 0.98008 \times \qty{7.7}{MeV} = \qty{7.547}{MeV}$. Then

$$ d = \frac{2\times79\times\qty{1.440}{MeV.fm}}{\qty{7.547}{MeV}} = \qty{30.15}{fm} . $$

The alpha is turned through $90^\circ$ at $b = d/2 = \qty{15.07}{fm}$, and it comes to $r_\mathrm{min} = 1.207\,d = \qty{36.4}{fm}$ from the centre of the nucleus.

*Check.* A nucleus held fixed would give $d = \qty{29.55}{fm}$, two percent less, since then all of the \qty{7.7}{MeV} would be in the relative motion. Measured nuclear sizes put the radius of gold near \qty{7}{fm}. Even the alpha sent straight back stays four radii away, so the force on it is the push between two point charges for every $b$.
:::

::: figure fig:orb-coulomb {fig=m3-05-coulomb interactive=orb-rutherford width=0.8}
Paths of \qty{7.7}{MeV} alpha particles past a gold nucleus, in the frame of the centre of mass, from @eq:orb-coulomb-angle. The impact parameters are 5, 10, 15, 25, 40 and 70 fm. The path at \qty{15}{fm} is turned through about $90^\circ$; the dashed circle has the radius $d = \qty{30.15}{fm}$.
:::

In the moving version of @fig:orb-coulomb you set the impact parameter and the energy of the alpha. The path, the angle $\Theta$ and the nearest distance follow. A counter beside it collects the angles of a beam of 2000 alphas spread at random over a disc of radius \qty{100}{fm}. Most of them pass far out and are turned by less than $30^\circ$. Halve the energy and every angle grows, as $d$ doubles.

::: check chk:orb-scattering
1. Why does the speed $v_\infty$ drop out of @eq:orb-deflection, while the energy $E$ stays in it?
2. Small pellets bounce off a fixed steel ball of radius \qty{2.0}{cm}. At what impact parameter is a pellet turned through $60^\circ$?
3. An alpha particle of \qty{7.7}{MeV} passes gold at $b = \qty{60}{fm}$. Use @ex:orb-closest to find $\Theta$ and $r_\mathrm{min}$.
4. A proton and an alpha particle have the same kinetic energy and the same impact parameter on gold. Which is turned more, and by what factor is $d$ larger for it?
:::
