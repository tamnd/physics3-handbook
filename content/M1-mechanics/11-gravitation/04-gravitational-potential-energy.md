---
title: Gravitational potential energy
---

Throw a stone straight up, and it comes back. Throw it faster, and it goes higher before it comes back. With the potential energy $mgy$ of Chapter 6 this has no end: at any speed the stone would return. But $mgy$ holds only near the ground, where the field is uniform. Far away the field falls as $1/r^2$, and each further metre costs less energy than the one before. So there may be a speed at which the stone never returns. To find it we need the potential energy for the full law of gravitation, and we get it from the work of the force.

## The work of gravity

Put a body of mass $M$ at the origin: a point mass, or a ball whose density depends only on the distance from its centre (@sec:shell-theorem). A small body of mass $m$ at the position $\mathbf{r}$, outside the ball, feels the force of @eq:gravitation,
$$ \mathbf{F} = -\frac{GMm}{r^2}\,\hat{\mathbf{r}} . $$
The body moves from a point A at the distance $r_A$ to a point B at the distance $r_B$, along any path. Cut the path into small steps $\mathrm{d}\mathbf{r}$. Only the part of a step along $\hat{\mathbf{r}}$ changes $r$, and $\hat{\mathbf{r}}\cdot\mathrm{d}\mathbf{r} = \mathrm{d}r$. So on each step the force does the [[work]]
$$ \mathbf{F}\cdot\mathrm{d}\mathbf{r} = -\frac{GMm}{r^2}\,\mathrm{d}r . $$
A step across the radius, on a sphere about the centre, does no work. @fig:work-integral-steps shows a path cut into such steps. The work from A to B is
$$ W_{A\to B} = -\int_{r_A}^{r_B} \frac{GMm}{r^2}\,\mathrm{d}r = GMm\left(\frac{1}{r_B} - \frac{1}{r_A}\right) . $$ {#eq:work-gravitation}
Nothing of the path is left in this result, only the distances of its end points. So gravity is a [[conservative-force|conservative force]], and it has a potential energy.

::: figure fig:work-integral-steps {fig=m1-11-work-integral-steps width=0.6}
A path from A to B near a mass $M$, replaced by small steps along the radius and across it. On a step across the radius the force is at right angles to the step and does no work. The steps along the radius add up to the change of $r$ from $r_A$ to $r_B$, whatever the path.
:::

::: derivation der:gravitational-potential-energy (The potential energy of gravity)
By the definition of Chapter 6, the change of the potential energy is the negative of the work of the force: $U(r_B) - U(r_A) = -W_{A\to B}$. With @eq:work-gravitation,
$$ U(r_B) - U(r_A) = -\frac{GMm}{r_B} + \frac{GMm}{r_A} . $$
Only the change of $U$ has a meaning, so we can choose where $U$ is zero. The force goes to zero far away, so take $U = 0$ at $r_B \to \infty$. Then $-GMm/r_B \to 0$, and with $r_A = r$,
$$ U(r) = -\frac{GMm}{r} . $$ {#eq:gravitational-potential-energy}
Check: $F_r = -\mathrm{d}U/\mathrm{d}r = -GMm/r^2$, the radial part of the force.
:::

::: lean der:gravitational-potential-energy
Lean checks @der:gravitational-potential-energy for all $G$, $M$ and $m$, with $U(r) = -GMm/r$ and the radial force $F_r(s) = -GMm/s^2$. For $r_A > 0$ and $r_B > 0$, it shows that $U(r_B) - U(r_A) = -\int_{r_A}^{r_B} F_r\,\mathrm{d}s$, the negative of the work of the force, and that $U(r) \to 0$ as $r \to \infty$. It also shows the check: for $r > 0$, $-\mathrm{d}U/\mathrm{d}r = -GMm/r^2$.
:::

This is the **gravitational potential energy** of the pair. It belongs to the two bodies together, not to the small body. It is negative at every finite distance, because the zero is at infinity and the force pulls in: a body far away loses potential energy as it falls in. This book puts the zero of $U$ at infinity for the law of gravitation, and at a stated height for $mgy$ near the ground.

In @fig:u-of-r the curve of $U(r)$ rises toward zero, steeply near the planet and slowly far away. Its slope at each $r$ is the size of the force, $GMm/r^2$.

::: figure fig:u-of-r {fig=m1-11-u-of-r width=0.85}
The potential energy $U = -GMm/r$ of a body of mass $m$ and the Earth, against the distance $r$ from the centre, for $r \ge R_\oplus$. The straight line is the tangent at the surface. Its slope is $mg_\text{s}$, so along it $U$ grows as $mg_\text{s}h$ with the height $h$. Near the ground the line and the curve agree; at $h = R_\oplus$ the line gives twice the true change.
:::

## Near the ground: mgh

Lift the body from the surface, $r = R$, to the height $h$, so $r = R + h$. By @eq:gravitational-potential-energy the potential energy grows by
$$ \Delta U = \frac{GMm}{R} - \frac{GMm}{R + h} = \frac{GMm}{R^2}\,\frac{h}{1 + h/R} . $$
The field at the surface is $g_\text{s} = GM/R^2$. For $h \ll R$, expand $1/(1 + h/R)$ as a geometric series:
$$ \Delta U = m g_\text{s} h \left(1 - \frac{h}{R} + \frac{h^2}{R^2} - \cdots\right) . $$ {#eq:mgh-series}
You know the first term: $mg_\text{s}h$ is the potential energy of Chapter 6. The next term tells how good it is: the relative error of $mgh$ is about $h/R$. For a hill of \qty{1}{km} that is 0.016 percent. At the height of the International Space Station it is several percent.

::: example ex:lift-to-iss (The energy to lift a body to the ISS)
Find the change of the potential energy when a body of $m = \qty{1.00}{kg}$ goes from the ground to the height $h = \qty{4.20e5}{m}$ of the International Space Station. Use $M = \qty{5.972e24}{kg}$ and $R = \const{R_E_mean}$, and compare with $mg_\text{s}h$.

*Solution.* From @eq:gravitational-potential-energy,
$$ \Delta U = \frac{GMm\,h}{R\,(R + h)} = \qty{3.87e6}{J} . $$
The field at the surface is $g_\text{s} = GM/R^2 = \qty{9.82}{m/s^2}$, and the formula of Chapter 6 gives $m g_\text{s} h = \qty{4.12e6}{J}$.

*Check.* The ratio of the two results is $m g_\text{s} h/\Delta U = (R + h)/R = 1 + h/R = 1.066$, so the error of $mgh$ is about $h/R$, as @eq:mgh-series says. The rounded results give $4.12/3.87 = 1.06$. The formula $mgh$ is too large here because the field above the ground is weaker than $g_\text{s}$. To put the body on an orbit at this height takes more energy again, for its speed; Chapter 12 finds it.
:::

## The gravitational potential

Like the force, the potential energy of @eq:gravitational-potential-energy is proportional to the mass $m$ of the small body. Divide by $m$, and what is left depends only on the place.

::: definition def:gravitational-potential (Gravitational potential)
The **gravitational potential** at a point is the potential energy of a small test body at that point, divided by the mass of the test body:
$$ \Phi(\mathbf{r}) = \frac{U}{m} , $$
with $\Phi = 0$ far from all masses. Its unit is $\mathrm{J/kg}$, which is the same as $\mathrm{m^2/s^2}$.
:::

For a point mass or a spherical body of mass $M$, outside it,
$$ \Phi(r) = -\frac{GM}{r} . $$ {#eq:potential-point-mass}
At the surface of the Earth, $\Phi = -GM_\oplus/R_\oplus = \qty{-6.26e7}{J/kg}$. The potential of many masses is the sum of their potentials. That sum is easier than the sum of fields of @eq:gravitation-sum, because the potentials are numbers, not vectors.

If you know the potential, you also know the field. Along a line the field is the negative of the slope of $\Phi$: $g_r = -\mathrm{d}\Phi/\mathrm{d}r = -GM/r^2$ for @eq:potential-point-mass. In three dimensions the field is the negative of the gradient,
$$ \mathbf{g} = -\nabla\Phi = -\left(\frac{\partial\Phi}{\partial x}, \frac{\partial\Phi}{\partial y}, \frac{\partial\Phi}{\partial z}\right) . $$ {#eq:field-from-potential}
This is the rule of a conservative field in math3:N2, Chapter 12. The surfaces of constant $\Phi$ are the equipotential surfaces. The field is at right angles to them and points toward lower $\Phi$. For one ball they are spheres about its centre. The surface of a calm sea is an equipotential surface, of gravity and of the rotation of the Earth together, as @sec:g-on-the-earth explains.

Inside a ball the potential is not $-GM/r$. For a uniform ball of radius $R$, integrate the field $g = GMr/R^3$ of @eq:field-uniform-ball from $r$ out to the surface, and match the value $-GM/R$ there:
$$ \Phi(r) = -\frac{GM}{2R^3}\left(3R^2 - r^2\right), \qquad r \le R . $$ {#eq:potential-uniform-ball}
At the centre $\Phi = -\tfrac32\,GM/R$. A ball dropped into the tunnel of @fig:tunnel-through-earth loses the potential energy $m\,GM/(2R)$ on its way to the centre. So it reaches the centre with $\tfrac12 v^2 = GM/(2R)$, that is $v = \sqrt{GM/R} = \sqrt{g_\text{s}R}$, about \qty{7.9}{km/s}. This is the largest speed of the oscillation of @sec:shell-theorem, found now from the energy.

## The escape speed

Now back to the stone that is thrown up. It moves near a planet of mass $M$, which we take as fixed, with no force on it except the pull of the planet. Its mechanical energy is constant:
$$ E = \tfrac12 m v^2 - \frac{GMm}{r} . $$ {#eq:energy-gravity}
@fig:potential-well-earth draws the potential energy as a well, with three values of $E$. The kinetic energy is never negative, so the body can only be where $U(r) \le E$. If $E < 0$, the line of $E$ meets the curve of $U$ at $r = GMm/(-E)$, and the body can never go beyond this distance. It is bound to the planet. If $E \ge 0$, the line lies above the curve at every $r$, and nothing stops the body from going out for ever.

::: figure fig:potential-well-earth {fig=m1-11-potential-well-earth width=0.85}
The potential well of the Earth: $U(r) = -GMm/r$ outside the surface. A body with the energy $E_1 < 0$ can go out only to the distance where its line meets the curve; it is bound. A body with $E = 0$ reaches infinity with zero speed. A body with $E_2 > 0$ reaches infinity with the kinetic energy $E_2$. At each $r$ the kinetic energy is the gap between the line of $E$ and the curve.
:::

::: derivation der:escape-speed (The escape speed)
A body at the distance $r$ from the centre has the speed $v$. Its energy @eq:energy-gravity is not negative exactly when
$$ \tfrac12 m v^2 \ge \frac{GMm}{r}, \qquad \text{that is} \qquad v^2 \ge \frac{2GM}{r} . $$
So the body escapes when its speed is at least
$$ v_\text{esc} = \sqrt{\frac{2GM}{r}} . $$ {#eq:escape-speed}
:::

This least speed is the **escape speed** from the distance $r$. It does not depend on the mass of the body, nor on the direction of the velocity, because the energy has neither. A body thrown up at $v_\text{esc}$ and a body thrown sideways at $v_\text{esc}$ both escape, if the sideways path does not hit the ground. Their paths differ, as @fig:escape-directions shows for three directions. Straight up, the body moves out on a straight line. Chapter 12 shows that the body thrown sideways moves on a parabola, and that a body with less energy moves on an ellipse. The escape speed is $\sqrt2$ times the speed of a circular orbit at the same $r$, which was $\sqrt{g_\text{s}R_\oplus}$ close above the ground in @sec:law-of-gravitation.

::: figure fig:escape-directions {fig=m1-11-escape-directions width=1.0 alt="(a) A planet as a disc of radius R, and three paths that start at the top of it with the escape speed: one straight up, one at 45 degrees from the vertical and one sideways. The path straight up is a straight line; the other two curve to the right and away from the planet. None comes back. (b) A graph of the speed, in units of the escape speed at the ground, against the distance from the centre, from R to 3 R. The speeds on the three paths lie on one curve, the square root of R over r, which falls to 0.577 at 3 R."}
Three bodies leave the top of a planet with the escape speed: straight up, at $45^\circ$ from the vertical, and sideways. (a) Their paths are different, but none comes back. (b) The energy does not depend on the direction, so at each distance $r$ the three bodies have the same speed, $v_\text{esc}\sqrt{R/r}$. At each distance the three markers lie on top of each other.
:::

::: example ex:escape-earth-moon (The escape speed from the Earth and from the Moon)
Find the escape speed from the surface of the Earth, with $M = \qty{5.972e24}{kg}$ and $R = \const{R_E_mean}$, and from the surface of the Moon, with $M_\text{M} = \qty{7.35e22}{kg}$ and $R_\text{M} = \qty{1.737e6}{m}$.

*Solution.* For the Earth, @eq:escape-speed gives
$$ v_\text{esc} = \sqrt{\frac{2GM}{R}} = \qty{11.2}{km/s} . $$
For the Moon,
$$ v_\text{M} = \sqrt{\frac{2GM_\text{M}}{R_\text{M}}} = \qty{2.38}{km/s} . $$

*Check.* The circular speed at the surface of the Earth was \qty{7.9}{km/s}, and $\sqrt2 \times 7.9 = 11.2$. The escape speed from the Moon is less than a quarter of that from the Earth. That is one reason why a lander could leave the Moon with a small rocket. A real rocket needs more than $v_\text{esc}$, because it climbs through the air and its engines burn for minutes, not in an instant.
:::

@fig:escape-speed-bodies gives the escape speeds of the planets and of the Moon. They range from about \qty{1}{km/s} for Pluto to about \qty{60}{km/s} for Jupiter.

::: figure fig:escape-speed-bodies {fig=m1-11-escape-speed-bodies width=0.85}
The escape speed from the surface of the planets, the Moon and Pluto, on a log scale, from the planetary fact sheet of NASA [@williams2026]. Each value is $\sqrt{2GM/R}$ for the mass of the body and its radius at the equator. The Earth needs \qty{11.2}{km/s}, the Moon \qty{2.4}{km/s} and Jupiter \qty{59.5}{km/s}.
:::

::: check chk:gravitational-potential-energy
1. A body starts at rest far from the Earth and falls to the surface of the Earth. With what speed does it arrive, if there is no air?
2. The potential energy of a satellite is negative. Does this mean that its kinetic energy is negative too?
3. Show that $\Phi$ of @eq:potential-uniform-ball gives the field $g = GMr/R^3$ inside the ball.
4. Planet X has the same density as the Earth and twice its radius. How does its escape speed compare with that of the Earth?
:::
