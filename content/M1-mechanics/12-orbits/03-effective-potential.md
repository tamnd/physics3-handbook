---
title: The effective potential
---

For decades comet Halley falls toward the Sun, faster and faster. It does not hit the Sun. It swings around, climbs out again, and far away it turns back for the next fall. We want to know what turns it at both ends. In the plane of the orbit it has two coordinates, $r$ and $\theta$, and the angular momentum fixes how fast $\theta$ changes at each $r$. That leaves one coordinate, $r$, and one equation for it. With the energy we turn this equation into a motion in one dimension, in a potential that you can draw. From the drawing you read off where the body turns, whether it stays or escapes, and which orbits are circles.

## The energy of the orbit {#sec:orbit-energy}

::: derivation der:orbit-energy-conservation (The energy of the Kepler problem is constant)
Take the kinetic energy plus the potential energy $-GMm/r$ of Chapter 11:
$$ E = \frac12 m v^2 - \frac{GMm}{r}. $$ {#eq:orbit-energy}
Differentiate it with respect to time. Since $v^2 = \mathbf{v} \cdot \mathbf{v}$ and $r^2 = \mathbf{r} \cdot \mathbf{r}$, we have $\mathrm{d}(v^2)/\mathrm{d}t = 2\,\mathbf{v} \cdot \dot{\mathbf{v}}$ and $\dot r = \mathbf{r} \cdot \mathbf{v}/r$. So
$$ \frac{\mathrm{d}E}{\mathrm{d}t} = m\,\mathbf{v} \cdot \dot{\mathbf{v}} + \frac{GMm}{r^2}\,\dot r = m\,\mathbf{v} \cdot \dot{\mathbf{v}} + \frac{GMm}{r^3}\,\mathbf{r} \cdot \mathbf{v}. $$
By @eq:kepler-force, $m\dot{\mathbf{v}} = -(GMm/r^3)\,\mathbf{r}$, and the two terms cancel. So $\mathrm{d}E/\mathrm{d}t = 0$ and $E$ is constant.
:::

Now split the kinetic energy into its radial and transverse parts with @eq:polar-velocity: $v^2 = \dot r^2 + r^2\dot\theta^2$. The transverse part comes from the angular momentum, since $r\dot\theta = L/(mr)$ by @eq:l-polar.

::: derivation der:effective-potential (The radial energy equation)
Put $v^2 = \dot r^2 + r^2\dot\theta^2$ and $r^2\dot\theta^2 = L^2/(m^2r^2)$ into @eq:orbit-energy:
$$ E = \frac12 m\dot r^2 + \frac{L^2}{2mr^2} - \frac{GMm}{r}. $$ {#eq:radial-energy}
The angle $\theta$ has gone. The constants $E$ and $L$ remain, and the only variable is $r$.
:::

@eq:radial-energy has the form of the energy of a particle on a line, $\tfrac12 m\dot r^2 + U_\text{eff}(r)$, with the potential energy
$$ U_\text{eff}(r) = \frac{L^2}{2mr^2} - \frac{GMm}{r}. $$ {#eq:effective-potential}
This is the **effective potential** of the orbit. Its second term is the potential energy of gravity, which pulls the body in. Its first term is the kinetic energy of the motion around the centre, written as a function of $r$ with $L$ fixed. As $r \to 0$ it grows like $1/r^2$, faster than the second term falls like $-1/r$. So $U_\text{eff}$ rises above every energy $E$, and a body with $L \ne 0$ cannot reach the centre. This is what saves the comet from the Sun. We call the first term the barrier of angular momentum. @fig:effective-potential draws the two terms and their sum.

::: figure fig:effective-potential {fig=m1-12-effective-potential width=0.85 interactive=effective-potential alt="A graph of energy against distance r. A solid curve, the effective potential, falls steeply from the top, reaches a minimum at r0 and rises slowly toward zero. Two dashed curves show its parts: a positive one that grows near r = 0 and a negative one. Four horizontal lines show energies: a positive one that meets the curve once, the zero line that meets it once, a negative one that meets it twice at r_p and r_a, and the line through the minimum."}
The effective potential $U_\text{eff}$ (solid) is the sum of the barrier $L^2/(2mr^2)$ and the pull $-GMm/r$ (dashed). Four levels of energy give four kinds of orbit. For $E > 0$ and $E = 0$ the body has one turning point and goes out to infinity. For $E_\text{min} < E < 0$ it moves between the turning points $r_p$ and $r_a$. For $E = E_\text{min}$ it stays at $r_0$, on a circle. On the web page you drag the energy line and set $L$; the turning points move, and a second panel draws the orbit.
:::

::: lean der:effective-potential
Lean checks @eq:radial-energy per unit mass: with $h = L/m$ and $\mu = G(M + m)$, the energy $E = \tfrac12 v^2 - \mu/r$ of @der:orbit-energy-conservation equals $\tfrac12\dot r^2 + h^2/(2r^2) - \mu/r$ at each instant of the motion. It assumes, as the model of Lean does throughout, that the motion is in a plane and that the body is never at the centre. The statements @der:bound-orbit and @der:circular-orbit below are checked in the same model, and the circular speed of @der:circular-speed is shown equal to the circular speed $\sqrt{GM/R}$ of Physlib (ClassicalMechanics.VisViva).
:::

## Turning points and the kinds of orbit {#sec:turning-points}

Read @eq:radial-energy as $\tfrac12 m\dot r^2 = E - U_\text{eff}(r)$. The left side is never negative, so the body can only be where $U_\text{eff}(r) \le E$. Where $U_\text{eff}(r) = E$, the radial speed $\dot r$ is zero, and $r$ stops growing or shrinking: these are the turning points. The body does not stop there. It still moves around the centre with the transverse speed $L/(mr)$. Multiply $U_\text{eff}(r) = E$ by $r^2$ to get a quadratic for the turning points:
$$ E r^2 + GMm\,r - \frac{L^2}{2m} = 0. $$ {#eq:turning-points}
Before you solve it, look at the drawing. It already tells you the kinds of motion.

- $E > 0$. The energy line cuts $U_\text{eff}$ once. The body comes in from far away, turns at the least distance and goes out again. It is not bound.
- $E = 0$. The same, but the body reaches infinity with zero speed. This is the border between bound and unbound.
- $E_\text{min} < E < 0$. The line cuts $U_\text{eff}$ twice, at $r_p$ and $r_a$. The body swings between them for all time. It is bound.
- $E = E_\text{min}$. The line touches the bottom of the well. Then $r$ stays at $r_0$, and the orbit is a circle.

::: derivation der:bound-orbit (An orbit with negative energy is bound)
In @eq:radial-energy the first two terms are never negative, so $E \ge -GMm/r$. If $E < 0$, divide by $-E > 0$ and rearrange:
$$ r \le \frac{GMm}{-E}. $$ {#eq:bound-orbit}
A body with negative energy never goes farther from the centre than this distance.
:::

An orbit with $L \ne 0$ never reaches the bound in @eq:bound-orbit, because the barrier term adds to the energy. A body with $L = 0$ does: if it falls straight down from rest at $r$, it has $E = -GMm/r$. @fig:radial-motion shows a [bound orbit]{.idx key="orbit!bound"} as a motion in $r$: it swings between $r_p$ and $r_a$ once in each turn around the centre, fast near $r_p$ and slowly near $r_a$.

::: figure fig:radial-motion {fig=m1-12-radial-motion width=0.9 alt="Two panels. Left: a graph of r against t, a wave that stays between two dashed lines r_p and r_a; its dips are sharp and its tops are broad. Right: an ellipse between two dashed circles centred on the attracting body, touching the inner circle at one point and the outer circle at the opposite point."}
A bound orbit with $e = 0.5$. (a) The distance $r$ against the time $t$ over two periods $T$. It swings between the turning points $r_p$ and $r_a$, with sharp dips at $r_p$, where the body is fast, and broad tops at $r_a$. (b) The same orbit in the plane. It stays in the ring between the circles of radius $r_p$ and $r_a$, and touches each circle once in each turn.
:::

::: example ex:turning-points (The turning points of a satellite)
A satellite is at $r = 8000\ \mathrm{km}$ from the centre of the Earth, with the speed $v = 7.4\ \mathrm{km/s}$ at $10^\circ$ above the horizontal. Find the least and the largest distances of its orbit, and its heights above the ground. Use $GM_\oplus = \const{GM_E}$ and $R_\oplus = \const[4]{R_E}$.

Work per unit mass. The energy per unit mass is
$$ \frac{E}{m} = \frac{v^2}{2} - \frac{GM_\oplus}{r}, $$
which is $2.7380 \times 10^7\ \mathrm{J/kg} - 4.9825 \times 10^7\ \mathrm{J/kg} = -2.2445 \times 10^7\ \mathrm{J/kg}$. It is negative, so the orbit is bound. Only the horizontal part of the velocity gives angular momentum: $L/m = r v\cos 10^\circ = 8.0 \times 10^6\ \mathrm{m} \times 7287.6\ \mathrm{m/s} = 5.8301 \times 10^{10}\ \mathrm{m^2/s}$.

Divide @eq:turning-points by $m$ and solve the quadratic:
$$ r = \frac{-GM_\oplus \pm \sqrt{(GM_\oplus)^2 + 2(E/m)(L/m)^2}}{2E/m}. $$
Under the root the two terms nearly cancel, so keep five figures in $E/m$ and $L/m$. The square root is $7.938 \times 10^{13}\ \mathrm{m^3/s^2}$, and the two roots are $r_p = 7111\ \mathrm{km}$ and $r_a = 10\,648\ \mathrm{km}$. That is $733\ \mathrm{km}$ and $4270\ \mathrm{km}$ above the ground. The satellite never comes below 733 km, where the air is thin, so the drag on it is small.

As a check, @eq:bound-orbit gives $r \le GM_\oplus/(-E/m) = 17\,759\ \mathrm{km}$, which is $r_p + r_a$, as it must be: the sum of the roots of the quadratic is $-GMm/E$.
:::

## Circular orbits and their stability {#sec:circular-orbits}

At the bottom of the well, $r$ does not change. Set $\mathrm{d}U_\text{eff}/\mathrm{d}r = 0$:
$$ -\frac{L^2}{mr^3} + \frac{GMm}{r^2} = 0, \qquad r_0 = \frac{L^2}{GMm^2}. $$ {#eq:circular-radius}
For each $L$ there is one circular orbit. You can also find it from the forces, as in @fig:circular. On a circle of radius $R$ with the angular speed $\omega = \dot\theta$, @eq:polar-acceleration gives the acceleration $-R\omega^2\,\hat{\mathbf{r}}$, toward the centre.

::: figure fig:circular {fig=m1-12-circular width=0.55 alt="A circle around a central dot. A body on the circle has an arrow F pointing to the centre and an arrow v_c along the circle. The radius r0 is marked from the centre to the body."}
The free-body diagram of a body of mass $m$ on a circular orbit of radius $r_0$ around the centre with $GM$. The only force is gravity, of size $GMm/r_0^2$, toward the centre. The velocity $v_c$ is along the tangent.
:::

::: derivation der:circular-orbit (The circular orbit)
On a circle of radius $R$, Newton's second law along $\hat{\mathbf{r}}$, with @eq:kepler-force, reads $-mR\omega^2 = -GMm/R^2$. The mass $m$ cancels:
$$ \omega^2 R^3 = GM. $$ {#eq:circular-omega}
The period is $T = 2\pi/\omega$, so $\omega^2 = 4\pi^2/T^2$ and
$$ T^2 = \frac{4\pi^2 R^3}{GM}. $$ {#eq:circular-period}
This is @eq:kepler-third-circular, now derived from the model.
:::

::: derivation der:circular-speed (The circular speed)
The speed on the circle is $v_c = \omega R$. With @eq:circular-omega, $v_c^2 = \omega^2R^2 = GM/R$:
$$ v_c = \sqrt{\frac{GM}{R}}. $$ {#eq:circular-speed}
:::

At the surface of the Earth the circular speed is $\sqrt{GM_\oplus/R_\oplus} = 7.905\ \mathrm{km/s}$, the first cosmic speed. At 300 km above the ground it is 7.726 km/s, and the period is 90.5 min. The energy of a circular orbit is $E_\text{min} = U_\text{eff}(r_0) = \tfrac12 m v_c^2 - GMm/r_0 = -GMm/(2r_0)$: the kinetic energy is half the size of the potential energy.

Is the circle stable? Give the body a small radial kick. Its energy line now lies a little above the bottom of the well in @fig:effective-potential. So $r$ swings about $r_0$, like a ball in a bowl. The circle is stable. How fast $r$ swings follows from the curvature of the bottom. Differentiate $U_\text{eff}$ twice and use $L^2 = GMm^2r_0$:
$$ U_\text{eff}''(r_0) = \frac{3L^2}{mr_0^4} - \frac{2GMm}{r_0^3} = \frac{GMm}{r_0^3}. $$
A mass $m$ in a well of curvature $U''$ oscillates with the angular frequency $\kappa$, where $\kappa^2 = U''/m$ (Chapter 6), so $\kappa^2 = GM/r_0^3 = \omega^2$. So $r$ swings in and out once in exactly the time of one turn. The body is nearest the centre once in each turn, at the same angle each time, and the slightly disturbed orbit closes on itself. That is a first hint of the ellipse. For a force that falls a little faster or a little slower than $1/r^2$, the two periods differ a little, and the point of nearest approach moves around a little in each turn. Section 12.4 shows such an orbit in @fig:precession.

@fig:ueff-family shows how the well depends on $L$. With more angular momentum, the barrier pushes the minimum out to a larger $r_0$ and makes it shallower. With $L = 0$ there is no barrier and no well: the body falls into the centre.

::: figure fig:ueff-family {fig=m1-12-ueff-family width=0.75 alt="A graph of the effective potential against r for four values of L. For L = 0 the curve falls without limit toward r = 0. For the other three it has a minimum and then rises steeply near r = 0; the larger L, the farther out and the higher the minimum."}
The effective potential for four values of $L$, in units with $GMm = 1$ and $m = 1$. For $L = 0$ there is only the pull, and nothing stops a fall. For $L = 0.7$, 1 and 1.3 the barrier makes a well, whose minimum moves out to $r_0 = L^2$ and rises to $-1/(2L^2)$ as $L$ grows.
:::

::: check chk:effective-potential
1. A body has $U_\text{eff}(r) = E$ at $r = 2R$ and at $r = 6R$. Is it bound? What are $r_p$ and $r_a$? What is the semi-major axis?
2. Find the circular speed and the period of a satellite 1000 km above the Earth.
3. Show that on a circular orbit the kinetic energy is $-\tfrac12$ times the potential energy, and the total energy is $\tfrac12$ times the potential energy.
4. A body has $E < 0$ and $L = 0$. Describe its motion. Where does @eq:bound-orbit become an equality?
:::
