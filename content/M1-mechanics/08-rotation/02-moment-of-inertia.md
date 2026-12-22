---
title: The moment of inertia
---

Switch off a fan, and it goes on turning for some seconds. Friction and the air take energy from it all this time, so it had energy to give, although its centre of mass was at rest. The energy is in the pieces of the fan. Each piece moves on its circle, and each piece has the kinetic energy $\tfrac12 mv^2$ of @def:kinetic-energy. In this section we add these energies. The sum gives a new quantity, the moment of inertia, which tells how hard it is to change the turn of a body.

## The kinetic energy of a turning body

Cut a rigid body into small pieces of mass $m_1$, $m_2$, $m_3$ and so on, as in @fig:i-sum-of-masses. The piece $i$ is at the distance $r_i$ from the axis. All pieces turn with the same angular velocity $\omega$, so @eq:v-omega-r gives the speed $v_i = r_i\omega$ of each piece. The pieces far from the axis move fast, and the pieces near the axis move slowly.

::: figure fig:i-sum-of-masses {fig=m1-08-i-sum-of-masses width=0.7}
A rigid body seen along its axis O, cut into small pieces. The piece $m_i$ moves on a circle of radius $r_i$ with the speed $v_i = r_i\omega$.
:::

The kinetic energy of the body is the sum of the kinetic energies of its pieces:
$$ K = \sum_i \tfrac12 m_i v_i^2 = \sum_i \tfrac12 m_i r_i^2\omega^2 = \tfrac12\Big(\sum_i m_i r_i^2\Big)\omega^2 . $$
The angular velocity is the same for all pieces, so it comes out of the sum. The sum that stays depends only on the masses and on their distances from the axis.

::: definition def:moment-of-inertia (Moment of inertia)
The **moment of inertia** of a body about an axis is the sum of the mass of each piece times the square of its distance from the axis:
$$ I = \sum_i m_i r_i^2 . $$ {#eq:moment-of-inertia}
Its unit is $\mathrm{kg\,m^2}$.
:::

With @def:moment-of-inertia, the kinetic energy of a body that turns about a fixed axis is
$$ K = \tfrac12 I\omega^2 . $$ {#eq:rotational-kinetic-energy}
We call it the **rotational kinetic energy**. It is not a new kind of energy. It is the sum of the energies $\tfrac12 mv^2$ of the pieces, written with the angular velocity in place of the speeds. Compare @eq:rotational-kinetic-energy with $K = \tfrac12 mv^2$. The angular velocity $\omega$ takes the place of $v$, and $I$ takes the place of $m$. Mass tells how much energy a body has at a given speed. In the same way, the moment of inertia tells how much energy it has at a given rate of turn.

The mass is not enough to find the moment of inertia: you must also know where the mass is. A piece at twice the distance from the axis moves twice as fast. So it has four times the energy, and it adds four times as much to $I$. @fig:ring-vs-disc-energy compares a thin ring and a flat disc with the same mass and the same radius. In the ring, all the mass is on the rim, so $I = MR^2$. In the disc, much of the mass is near the axis, and below we find $I = \tfrac12 MR^2$. At the same $\omega$, the ring has twice the kinetic energy of the disc.

::: figure fig:ring-vs-disc-energy {fig=m1-08-ring-vs-disc-energy width=0.85}
A thin ring and a disc of the same mass $M$ and radius $R$ turn at the same angular velocity. All points of the ring move at the speed $\omega R$; the points of the disc move slower toward the centre. The bars compare their rotational kinetic energies.
:::

::: example ex:bicycle-rim (The energy of a bicycle wheel)
A bicycle stands upside down, and its front wheel turns freely. The rim and the tyre have the mass $M = \qty{0.90}{kg}$ at the radius $R = \qty{0.33}{m}$. The hub and the spokes are light, and we ignore them. A point of the tyre moves at $v = \qty{10}{m/s}$. Find the rotational kinetic energy of the wheel.

*Solution.* Treat the rim and the tyre as a thin ring: all the mass is at the distance $R = \qty{0.33}{m}$ from the axle.

The moment of inertia is $I = MR^2 = \qty{0.90}{kg} \times (\qty{0.33}{m})^2 = \qty{0.098}{kg m^2}$. The angular velocity is $\omega = v/R = \qty{10}{m/s}/\qty{0.33}{m} = \qty{30.3}{rad/s}$, about 290 turns per minute. Then
$$ K = \tfrac12 I\omega^2 = \tfrac12 \times \qty{0.098}{kg m^2} \times (\qty{30.3}{rad/s})^2 = \qty{45}{J} . $$

*Check.* For a thin ring, $\tfrac12 I\omega^2 = \tfrac12 MR^2\omega^2 = \tfrac12 Mv^2$, because each piece moves at the same speed $v$. So $K = \tfrac12 \times \qty{0.90}{kg} \times (\qty{10}{m/s})^2 = \qty{45}{J}$, the same result. The light spokes add a little to $I$, but less than the same mass on the rim would add, because their mass is spread from the axle to the rim.
:::

## From a sum to an integral

A real body is not a set of points. Its mass is spread over its volume. Cut it into pieces of mass $\mathrm{d}m$, each at the distance $r$ from the axis, and let the pieces become small. The sum of @eq:moment-of-inertia becomes an integral over the body:
$$ I = \int r^2\,\mathrm{d}m . $$ {#eq:moment-of-inertia-integral}
To find the integral, we choose pieces in which all the mass is at the same distance from the axis, or nearly so. For a uniform body, the mass of a piece is the density times its length, area or volume. The symmetry of the body then tells us how to cut it.

**A thin rod about its centre.** A [uniform rod]{.idx key="moment of inertia!of a thin rod"} has the mass $M$ and the length $L$, and the axis passes through its centre at right angles to the rod. Put the $x$ axis along the rod, with $x = 0$ at the centre, as in @fig:i-rod-strips. A piece of length $\mathrm{d}x$ has the mass $\mathrm{d}m = (M/L)\,\mathrm{d}x$, and it is at the distance $|x|$ from the axis. So
$$ I = \int_{-L/2}^{L/2} x^2\,\frac{M}{L}\,\mathrm{d}x = \frac{M}{L}\left[\frac{x^3}{3}\right]_{-L/2}^{L/2} = \frac{1}{12}ML^2 . $$ {#eq:i-rod-centre}

::: figure fig:i-rod-strips {fig=m1-08-i-rod-strips width=0.8}
A thin rod of length $L$ with its axis through the centre. The piece of length $\mathrm{d}x$ at the distance $x$ from the axis has the mass $(M/L)\,\mathrm{d}x$.
:::

**A thin ring about its axis.** All the mass of a [thin ring]{.idx key="moment of inertia!of a thin ring"} of radius $R$ is at the distance $R$ from its axis. So $I = \int R^2\,\mathrm{d}m = R^2\int\mathrm{d}m = MR^2$. The same holds for a thin pipe about its axis: the length along the axis does not change the distances.

::: example ex:disc-inertia (The moment of inertia of a disc)
Find the moment of inertia of a [uniform disc]{.idx key="moment of inertia!of a disc"} of mass $M$ and radius $R$ about the axis through its centre at right angles to the disc.

*Solution.* Cut the disc into thin rings, as in @fig:i-disc-rings. All the mass of the ring of radius $r$ and width $\mathrm{d}r$ is at the distance $r$ from the axis.

The mass per unit area is $\sigma = M/(\pi R^2)$. The ring has the area $2\pi r\,\mathrm{d}r$, so its mass is $\mathrm{d}m = \sigma\,2\pi r\,\mathrm{d}r$. Then
$$ I = \int_0^R r^2\,\sigma\,2\pi r\,\mathrm{d}r = 2\pi\sigma\,\frac{R^4}{4} = \frac{M}{\pi R^2}\,\frac{\pi R^4}{2} = \frac12 MR^2 . $$ {#eq:i-disc}

*Check.* The result is less than $MR^2$, the value of a ring of the same mass and radius, because most of the mass of the disc is nearer to the axis than $R$. A solid cylinder is a stack of discs, so it has the same $I = \tfrac12 MR^2$ about its axis, for any length.
:::

::: figure fig:i-disc-rings {fig=m1-08-i-disc-rings width=0.55}
A disc of radius $R$ cut into thin rings. All the mass of the ring of radius $r$ and width $\mathrm{d}r$ is at the distance $r$ from the axis.
:::

**A thin spherical shell about a diameter.** A [thin shell]{.idx key="moment of inertia!of a spherical shell"} of mass $M$ and radius $R$ has its centre at the origin, as in @fig:i-sphere-shells (a). A piece $\mathrm{d}m$ at the point $(x, y, z)$ is at the distance $\sqrt{x^2 + y^2}$ from the $z$ axis, so $I_z = \int(x^2 + y^2)\,\mathrm{d}m$. In the same way, $I_x = \int(y^2 + z^2)\,\mathrm{d}m$ and $I_y = \int(x^2 + z^2)\,\mathrm{d}m$. The shell looks the same about each axis, so the three are equal. Add them:
$$ 3I = \int 2(x^2 + y^2 + z^2)\,\mathrm{d}m = 2R^2\int\mathrm{d}m = 2MR^2 , $$
because each piece of the shell is at the distance $R$ from the centre. So $I = \tfrac23 MR^2$ for a thin shell about any diameter.

::: figure fig:i-sphere-shells {fig=m1-08-i-sphere-shells width=0.85}
(a) A thin spherical shell of radius $R$. A piece of the shell is at the distance $\rho = \sqrt{x^2 + y^2}$ from the $z$ axis. (b) A solid ball cut into thin shells; the shell of radius $r$ has the thickness $\mathrm{d}r$.
:::

::: derivation der:ball-inertia (The moment of inertia of a solid ball)
A [uniform ball]{.idx key="moment of inertia!of a solid ball"} has the mass $M$, the radius $R$ and the density $\rho_m = M/(\tfrac43\pi R^3)$. Cut it into thin shells, as in @fig:i-sphere-shells (b). The shell of radius $r$ and thickness $\mathrm{d}r$ has the mass $\mathrm{d}m = \rho_m\,4\pi r^2\,\mathrm{d}r$. By the result for a thin shell, it adds $\tfrac23 r^2\,\mathrm{d}m$ to the moment of inertia about a diameter. So
$$ I = \int_0^R \tfrac23 r^2\,\rho_m\,4\pi r^2\,\mathrm{d}r = \frac{8\pi\rho_m}{3}\,\frac{R^5}{5} . $$
Put in $\rho_m$:
$$ I = \frac{8\pi}{15}\,\frac{3M}{4\pi R^3}\,R^5 = \frac25 MR^2 . $$ {#eq:i-ball}
:::

::: lean der:ball-inertia
Lean checks this result with an integral over the ball in three dimensions, not with the shells. The ball is the set of points at a distance of at most $R$ from the centre, and its density is $M/V$, where $V$ is its volume. For $R > 0$, Lean shows that $(M/V)\int (x^2 + y^2)\,\mathrm{d}V = \tfrac25MR^2$ for the axis $z$. The proof uses the symmetry of the ball: the integrals of $x^2$, $y^2$ and $z^2$ are equal, and their sum is the integral of $r^2$, which is $\tfrac35R^2V$. Lean computes this last integral with a theorem of Mathlib for the integral of a function of the distance from the centre.
:::

The ball has a smaller $I$ than the shell of the same mass and radius, because much of its mass is near the centre. @fig:i-table-shapes collects the results of this section, with some results of the next section and of the problems. In each case $I$ is the mass times the square of a length times a pure number. The number tells how the mass is spread about the axis.

::: figure fig:i-table-shapes {fig=m1-08-i-table-shapes width=1.0}
The moments of inertia of ten uniform bodies of mass $M$ about the axes shown.
:::

## The radius of gyration

Sometimes you want one length that tells how far from the axis the mass of a body is. Imagine that all the mass is moved into one thin ring, and choose the radius of the ring so that $I$ stays the same.

::: definition def:radius-of-gyration (Radius of gyration)
The **radius of gyration** $k$ of a body of mass $M$ about an axis is the radius of a thin ring with the same mass and the same moment of inertia:
$$ I = Mk^2 , \qquad k = \sqrt{I/M} . $$ {#eq:radius-of-gyration}
:::

For a disc, $k = \sqrt{1/2}\,R = 0.71R$. A ring of radius $0.71R$ with the mass of the disc has the same $I$ as the disc, as @fig:radius-of-gyration (a) shows. For a ball, $k = \sqrt{2/5}\,R = 0.63R$. The ratio $k/R$ compares bodies of different sizes: the smaller it is, the nearer to the axis is the mass.

::: figure fig:radius-of-gyration {fig=m1-08-radius-of-gyration width=0.9}
(a) A disc of radius $R$ and a thin ring of radius $k = 0.71R$ with the same mass and the same moment of inertia. (b) The ratio $k/R$ for five bodies. The Earth has the lowest value, because its mass is concentrated toward its centre.
:::

The [Earth]{.idx key="moment of inertia!of the Earth"} is a good test. If it had the same density everywhere, its moment of inertia about its axis would be $0.4MR^2$. But the iron core is much denser than the rock of the mantle. The model PREM of the inner Earth [@dziewonski1981] gives the density at each depth. The integral of @der:ball-inertia with this density gives $I = 0.331MR^2$, or $k = 0.575R$. Astronomers find nearly the same value from the flattening of the Earth and the slow precession of its axis, a subject of Chapter 9. So the moment of inertia tells us about the inside of the Earth, where no one can go.

::: check chk:moment-of-inertia
1. Two small balls of $\qty{0.50}{kg}$ each sit at the ends of a light rod $\qty{0.60}{m}$ long. Find $I$ about an axis through the centre of the rod at right angles to it.
2. A disc of $\qty{2.0}{kg}$ and radius $\qty{0.10}{m}$ turns at $\qty{100}{rad/s}$. What is its rotational kinetic energy?
3. A ring and a disc have the same mass and radius, and turn at the same angular velocity. Which has more kinetic energy, and by what factor?
4. Find $I$ and the radius of gyration of a uniform ball of $\qty{5.0}{kg}$ and radius $\qty{0.10}{m}$ about a diameter.
5. A hollow ball and a solid ball have the same mass and the same radius. Which has the larger moment of inertia about a diameter, and why?
:::
