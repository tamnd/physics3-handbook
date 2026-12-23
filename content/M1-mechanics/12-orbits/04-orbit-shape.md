---
title: The shape of the orbit
---

Draw two circles around one centre, and let a path swing between them, once in each turn. An egg shape can do it. So can an ellipse, and so can an oval that nobody has named. The effective potential gives you the two circles, but not the shape of the path between them. For the shape we want $r$ as a function of the angle $\theta$, not of the time. A change of variable turns the radial equation into the equation of an oscillator, which you already know how to solve. The solution is a conic with the centre of force at a focus. That is Kepler's first law.

## The Binet equation {#sec:binet}

Two steps simplify the radial equation of @eq:polar-newton. First, use $\theta$ in place of $t$ as the variable, with the chain rule $\mathrm{d}/\mathrm{d}t = \dot\theta\,\mathrm{d}/\mathrm{d}\theta$ and $\dot\theta = L/(mr^2)$. Second, use $u = 1/r$ in place of $r$. The second step looks strange, but it makes the force of gravity, $-GMm u^2$, cancel against the $u^2$ that the chain rule brings in.

::: derivation der:binet-equation (The Binet equation) {lean="none: physics3-lean does not state the Binet equation; the orbit is tied through der:kepler-first-law"}
With $r = 1/u$ and $\dot\theta = Lu^2/m$, the radial speed is
$$ \dot r = -\frac{1}{u^2}\,\frac{\mathrm{d}u}{\mathrm{d}\theta}\,\dot\theta = -\frac{L}{m}\,\frac{\mathrm{d}u}{\mathrm{d}\theta}. $$
Differentiate once more with respect to time:
$$ \ddot r = -\frac{L}{m}\,\frac{\mathrm{d}^2u}{\mathrm{d}\theta^2}\,\dot\theta = -\frac{L^2u^2}{m^2}\,\frac{\mathrm{d}^2u}{\mathrm{d}\theta^2}. $$
The centripetal term is $r\dot\theta^2 = L^2u^3/m^2$. Put both into the radial equation $m(\ddot r - r\dot\theta^2) = F(r)$ of @eq:polar-newton, with $F = -GMm u^2$ for gravity:
$$ -\frac{L^2u^2}{m}\left( \frac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u \right) = -GMm\,u^2. $$
Divide by $-L^2u^2/m$:
$$ \frac{\mathrm{d}^2u}{\mathrm{d}\theta^2} + u = \frac{GMm^2}{L^2}. $$ {#eq:binet}
:::

@eq:binet is the **Binet equation** for gravity. It is linear, and its right side is a constant. It is the equation of a mass on a spring with a constant force added, as in Chapter 4, with $\theta$ in place of the time and with the angular frequency 1. The constant force shifts the centre of the oscillation from $u = 0$ to $u = GMm^2/L^2$. For another central force $F(r)$, the same steps give $u'' + u = -m F(1/u)/(L^2u^2)$. Only for the inverse square law is the right side a constant. @fig:binet-substitution shows the solution in the variable $u$ and in the plane.

::: figure fig:binet-substitution {fig=m1-12-binet-substitution width=0.9 alt="Two panels. Left: a graph of u against theta from 0 to 2 pi, a cosine wave about a dashed line at 1/p, highest at theta = 0 and 2 pi and lowest at pi. Right: the matching ellipse with its focus at the origin, the closest point on the right at theta = 0 and the farthest on the left at theta = pi."}
The orbit in the variable $u = 1/r$. (a) $u$ against $\theta$ for $e = 0.5$: a cosine of period $2\pi$ about the mean value $1/p$, the solution of $u'' + u = 1/p$. (b) The same orbit in the plane. Where $u$ is largest, $r$ is least: the periapsis is at $\theta = 0$ and the apoapsis at $\theta = \pi$.
:::

## The orbit is a conic {#sec:conic}

::: derivation der:kepler-first-law (The orbit equation)
Write $1/p = GMm^2/L^2$. The general solution of $u'' + u = 1/p$ is a particular solution, the constant $1/p$, plus the general solution of $u'' + u = 0$, which is $C\cos(\theta - \varpi)$ with two constants $C$ and $\varpi$ (math3:N4, Chapter 2). Choose the sign of $C$ so that $C \ge 0$, and write $C = e/p$. Then $u = (1 + e\cos(\theta - \varpi))/p$, or
$$ r\left( 1 + e\cos(\theta - \varpi) \right) = p, \qquad p = \frac{L^2}{GMm^2}. $$ {#eq:orbit}
:::

Compare @eq:orbit with @eq:ellipse-polar. They are the same curve, with the angle measured from the direction $\varpi$. For $e < 1$ the orbit is an ellipse with the centre of force at a focus, with the [semi-latus rectum]{.idx} $p$ and the eccentricity $e$. The periapsis is in the direction $\theta = \varpi$, where the cosine is 1. So the bound orbits of the Kepler problem are ellipses with the Sun at one focus. That is Kepler's first law, @law:kepler-first, now derived from Newton's second law and the law of gravitation.

Of the three constants, $p$ comes only from the angular momentum. The other two, $e$ and $\varpi$, come from the starting conditions: $e$ fixes the shape, and $\varpi$ turns the orbit in its plane.

::: lean der:kepler-first-law
Lean checks @eq:orbit per unit mass, in the form $r(1 + e\cos(\theta - \varpi)) = h^2/\mu$ with $h = L/m$ and $\mu = G(M + m)$. It does not go through the Binet equation. It takes $e$ and $\varpi$ as the size and the direction of the eccentricity vector of @der:eccentricity-vector, and derives the equation from the constancy of that vector, the route of the next derivation. The motion is assumed to be in a plane, and the body is never at the centre.
:::

A second route leads to the orbit with no differential equation at all. The bound orbit closes, so the periapsis always lies in the same direction. That suggests one more conserved vector, which points at the periapsis.

::: derivation der:eccentricity-vector (The eccentricity vector is constant)
Define the vector
$$ \mathbf{e} = \frac{\mathbf{v} \times \mathbf{L}}{GMm} - \hat{\mathbf{r}}. $$ {#eq:eccentricity-vector}
$\mathbf{L}$ is constant, so $\mathrm{d}(\mathbf{v} \times \mathbf{L})/\mathrm{d}t = \dot{\mathbf{v}} \times \mathbf{L}$. With @eq:kepler-force and $\mathbf{L} = m\,\mathbf{r} \times \mathbf{v}$,
$$ \dot{\mathbf{v}} \times \mathbf{L} = -\frac{GMm}{r^3}\,\mathbf{r} \times (\mathbf{r} \times \mathbf{v}) = -\frac{GMm}{r^3}\left( (\mathbf{r} \cdot \mathbf{v})\,\mathbf{r} - r^2\,\mathbf{v} \right) = GMm\left( \frac{\mathbf{v}}{r} - \frac{\dot r\,\mathbf{r}}{r^2} \right). $$
The bracket on the right is the derivative of $\hat{\mathbf{r}} = \mathbf{r}/r$. So $\mathrm{d}(\mathbf{v} \times \mathbf{L})/\mathrm{d}t = GMm\,\mathrm{d}\hat{\mathbf{r}}/\mathrm{d}t$, and $\mathrm{d}\mathbf{e}/\mathrm{d}t = \mathbf{0}$.
:::

Other books use the vector $GMm^2\,\mathbf{e}$ and call it the [Laplace-Runge-Lenz vector]{.idx}. It lies in the plane of the orbit. Now take the dot product of $\mathbf{r}$ with @eq:eccentricity-vector. On the left, $\mathbf{r} \cdot \mathbf{e} = re\cos(\theta - \varpi)$, where $\varpi$ is the direction of $\mathbf{e}$. On the right, $\mathbf{r} \cdot (\mathbf{v} \times \mathbf{L}) = (\mathbf{r} \times \mathbf{v}) \cdot \mathbf{L} = L^2/m$, and $\mathbf{r} \cdot \hat{\mathbf{r}} = r$. So $re\cos(\theta - \varpi) = L^2/(GMm^2) - r$, which is @eq:orbit again. The size of $\mathbf{e}$ is the eccentricity, and its direction is the direction of the periapsis. A force that is not exactly $1/r^2$ leaves $\mathbf{L}$ constant but makes $\mathbf{e}$ turn slowly: the orbit [precesses]{.idx key="precession!of an orbit"}, as in @fig:precession.

::: figure fig:precession {fig=m1-12-precession width=1 alt="Two panels. Left: the path of a body around the Sun S over 12 orbits. Each loop is close to an ellipse, but each one is turned a little from the one before, so the path makes a rosette, and the dots of the 13 perihelia lie on an arc that turns through 112 degrees. Right: the angle of the perihelion against the number of the orbit. The dots from the simulation lie on a straight line from 0 to 112 degrees, the line of the exact orbit, which gives 9.35 degrees in each orbit."}
An orbit that does not close. The force is the inverse-square force plus a small extra force that falls off as $1/r^3$. The orbit has $e = 0.5$, and the extra force is 5 percent of the main force at the distance $L^2/(GMm^2)$ (the program sims/M1/precession). (a) Twelve orbits: each loop is close to an ellipse, but the perihelion turns, and the 13 perihelia lie on an arc of $112^\circ$. (b) The angle of the perihelion against the number $n$ of the orbit. The dots from the simulation lie on the exact line, which rises by $360^\circ(1/0.974\,68 - 1) = 9.35^\circ$ in each orbit.
:::

## Ellipses, parabolas and hyperbolas {#sec:conic-kinds}

@eq:orbit allows any $e \ge 0$. For $e < 1$ the denominator $1 + e\cos(\theta - \varpi)$ is positive for every angle, and the curve closes. For $e \ge 1$ it is zero at the angles where $\cos(\theta - \varpi) = -1/e$, and $r$ goes to infinity there. Each solution of the Kepler problem is a **conic orbit**: a circle ($e = 0$), an ellipse ($0 < e < 1$), a parabola ($e = 1$) or a branch of a hyperbola ($e > 1$), always with the centre of force at a focus. @fig:conic-family draws one of each kind with the same $p$, and so with the same angular momentum.

::: figure fig:conic-family {fig=m1-12-conic-family width=0.85 interactive=conic-family alt="Five curves around one dot, the focus: a circle, two ellipses that reach farther and farther to the left, an open parabola, and a more open hyperbola branch. All of them pass through the two points straight above and below the focus, at the distance p."}
Orbits $r = p/(1 + e\cos\theta)$ with the same $p$ and the focus $F$: the circle $e = 0$, the ellipses $e = 0.5$ and $e = 0.8$, the parabola $e = 1$ and the hyperbola $e = 1.5$. All pass through the two points at the distance $p$ above and below $F$. On the web page you set $e$ with a slider and watch the orbit change through the four kinds.
:::

Cut a cone with a plane, as in @fig:conic-sections, and you get these four curves. The Greeks studied them as such cuts, and this is where the name conic comes from. Apollonius wrote a book on them around 200 BCE. Eighteen centuries later they turned out to be the orbits of the planets and comets.

::: figure fig:conic-sections {fig=m1-12-conic-sections width=1.0 alt="Four drawings of the same double cone, two cones joined tip to tip. In each a plane cuts the cone. A flat plane gives a circle, a tilted plane gives an ellipse, a plane as steep as the side of the cone gives a parabola, and an upright plane gives a hyperbola with one part on the upper cone and one on the lower cone."}
The four conics as cuts of a double cone by a plane. (a) A plane at right angles to the axis gives a circle. (b) A plane tilted less than the side of the cone gives an ellipse. (c) A plane parallel to a side gives a parabola. (d) A steeper plane cuts both halves of the cone and gives the two branches of a hyperbola.
:::

Which of the four does a body follow? By Section 12.3 the energy decides whether it is bound. So $e$ must depend on $E$.

::: derivation der:eccentricity-energy (The eccentricity from the energy and the angular momentum)
At the periapsis, $r_p = p/(1 + e)$ and the velocity is at right angles to the radius, so $\dot r = 0$ and $E = U_\text{eff}(r_p)$. With $L^2/m = GMm\,p$ from @eq:orbit,
$$ E = \frac{L^2}{2mr_p^2} - \frac{GMm}{r_p} = \frac{GMm}{2p}\left( (1 + e)^2 - 2(1 + e) \right) = \frac{GMm}{2p}\left( e^2 - 1 \right). $$
Solve for $e^2$ and put back $p = L^2/(GMm^2)$:
$$ e^2 = 1 + \frac{2EL^2}{G^2M^2m^3}. $$ {#eq:eccentricity-energy}
:::

So $e < 1$ when $E < 0$, $e = 1$ when $E = 0$, and $e > 1$ when $E > 0$, as @fig:e-from-energy shows. The bound orbits of Section 12.3 are the ellipses, and the [unbound]{.idx key="orbit!unbound"} ones are the parabolas and the hyperbolas. The least energy for a given $L$ is $E_\text{min} = -G^2M^2m^3/(2L^2)$, where $e = 0$: the circle of @eq:circular-radius.

::: figure fig:e-from-energy {fig=m1-12-e-from-energy width=0.6 alt="A graph of the eccentricity against the energy. It starts at zero at the least energy, rises to one at zero energy and goes on rising above one. Below one the orbits are ellipses, at one a parabola, above one hyperbolas."}
The eccentricity against the energy for one value of the angular momentum, $e = \sqrt{1 + E/\lvert E_\text{min}\rvert}$. The circle is at $E = E_\text{min}$. The ellipses fill $E_\text{min} < E < 0$, the parabola is at $E = 0$, and the hyperbolas have $E > 0$.
:::

Comets show the whole range. [Comet Halley]{.idx key="comet!Halley"} has $e = 0.968$: it comes in to $q = 0.575\ \mathrm{au}$ from the Sun, inside the orbit of Venus, and goes out to $Q = 35.3\ \mathrm{au}$, beyond Neptune [@sbdb2026]. @fig:halley draws its orbit to scale. The object 1I/'Oumuamua, found in 2017, had $e = 1.20$: it came from outside the Solar System, passed the Sun once on a hyperbola, and left.

::: figure fig:halley {fig=m1-12-halley width=0.85 alt="A long, thin ellipse that reaches from a little inside the orbit of the Earth, on the right, to beyond the orbit of Neptune, on the left. Circles for the orbits of the Earth, Mars, Jupiter, Saturn, Uranus and Neptune are centred on the Sun near the right end of the ellipse."}
The orbit of comet 1P/Halley, $e = 0.968$, from the elements of the JPL Small-Body Database [@sbdb2026], with the orbits of the planets from the Earth to Neptune for scale. The perihelion distance is $q = 0.575\ \mathrm{au}$ and the aphelion distance $Q = 35.3\ \mathrm{au}$. The orbit of Halley is tilted by $162^\circ$ to the plane of the Earth's orbit, so the drawing shows the sizes, not the true crossings.
:::

## Launching an orbit {#sec:launch}

Newton imagined a cannon on a high mountain that shoots sideways, harder and harder, until the ball no longer comes down. Now you can compute each shot. Put a body at the distance $r_0$ from the centre and launch it at right angles to the radius with the speed $k v_c$. Here $v_c = \sqrt{GM/r_0}$ is the circular speed of @eq:circular-speed, and the number $k$ says how much faster or slower than circular the launch is. The angular momentum is $L = m r_0 k v_c$, so $p = L^2/(GMm^2) = k^2r_0$. The energy is $E = \tfrac12 m k^2 v_c^2 - GMm/r_0 = (GMm/r_0)(k^2/2 - 1)$. Then @eq:eccentricity-energy gives $e^2 = 1 + (k^2 - 2)k^2 = (k^2 - 1)^2$, and so
$$ e = \lvert k^2 - 1 \rvert, \qquad a = \frac{p}{1 - e^2} = \frac{r_0}{2 - k^2}. $$ {#eq:launch-orbit}
For $k < 1$ the launch point is the apoapsis, and the body falls inside the circle. For $k = 1$ the orbit is the circle. For $1 < k < \sqrt2$ the launch point is the periapsis, and the ellipse reaches out on the far side. At $k = \sqrt2$, that is at the launch speed $\sqrt2\,v_c$, the energy is zero and the orbit is a parabola: this is the escape speed of Chapter 11. @fig:launch-family draws five launches.

::: figure fig:launch-family {fig=m1-12-launch-family width=0.75 interactive=orbit-launch alt="Five orbits that all pass through one launch point above a central dot, where the velocity is horizontal. The slowest launch gives a small ellipse that dips close to the centre, the circular speed gives a circle, faster launches give larger ellipses that reach far below the centre, and a dashed open curve shows the parabola of escape at the square root of two times the circular speed."}
Orbits launched sideways at the distance $r_0$ from the centre with the speed $k v_c$, for $k = 0.7$, 0.85, 1, 1.15 and 1.25. The thick curve is the circle, $k = 1$. The dashed curve is the parabola $k = \sqrt2$, the least speed of escape. On the web page a slider sets $k$ from 0.5 to 1.5, and readouts give $e = \lvert k^2 - 1\rvert$, $a = r_0/(2 - k^2)$ and the period $T$.
:::

::: example ex:launch-orbit (A satellite launched too fast)
The upper stage of a rocket puts a satellite at 300 km above the ground, moving horizontally at 8.5 km/s. Find the eccentricity of the orbit, the height of its apoapsis and its period. Use $GM_\oplus = \const{GM_E}$ and $R_\oplus = \const[5]{R_E}$.

The launch distance is $r_0 = 6678.1\ \mathrm{km}$, and the circular speed there is $v_c = \sqrt{GM_\oplus/r_0} = 7.7258\ \mathrm{km/s}$. So $k = 8.5/7.7258 = 1.1002$ and $k^2 = 1.2105$. By @eq:launch-orbit, $e = k^2 - 1 = 0.2105$ and $a = r_0/(2 - k^2) = 6678.1\ \mathrm{km}/0.789\,53 = 8458\ \mathrm{km}$. The launch point is the periapsis. The apoapsis is at $r_a = a(1 + e) = 10\,238\ \mathrm{km}$, which is 3860 km above the ground. With $a$ in place of $r$ in @law:kepler-third-circular, the period is $T = 2\pi\sqrt{a^3/GM_\oplus} = 7741\ \mathrm{s} = 129.0\ \mathrm{min}$, against 90.5 min for the circle at 300 km. So ten percent too much speed raises the far side of the orbit by more than 3500 km.
:::

::: check chk:orbit-shape
1. Show by substitution that $u = (1 + e\cos\theta)/p$ solves @eq:binet.
2. An orbit has $p = 9100\ \mathrm{km}$ and $e = 0.3$ around the Earth. Find $r_p$, $r_a$ and $a$.
3. A body is launched sideways with $k = 0.9$. Find $e$, and the least distance of the orbit in units of $r_0$. Does it hit the Earth if $r_0$ is 300 km above the ground?
4. Which kind of conic does a body follow if its speed at some point is exactly $\sqrt{2GM/r}$? Why does the direction of the velocity not matter?
:::
