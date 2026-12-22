---
title: The centrifugal force on the Earth
---

Stir a cup of tea, and its surface sinks in the middle and climbs at the wall. Something similar happens to the sea on the turning Earth, which stands higher at the equator. The ground is a rotating frame, which turns with the Earth at $\Omega = \qty{7.292e-5}{rad/s}$. The rate of the turn changes by only a few parts in $10^8$ from day to day. So the Euler force of Section 13.4 is negligible. A body at rest on the ground has $\mathbf{v}' = \mathbf{0}$, so the Coriolis force on it is zero too. Only the centrifugal force is left, and this section finds what it does. It changes the size and the direction of the free fall that we measure, it gave the Earth its flat shape, and it shapes the surface of the water in a turning bucket.

## Gravity in the frame of the Earth {#sec:effective-gravity}

Take the Earth as a sphere of radius $R$, and let $\mathbf{g}_0$ be the pull of its gravity per unit mass at the surface, toward the centre. A point at the latitude $\lambda$ is at the distance $\rho = R\cos\lambda$ from the axis. By Section 13.4, a body at rest there feels the centrifugal force $m\Omega^2\rho$, straight away from the axis. In the frame of the ground the body falls freely with the acceleration

$$ \mathbf{g} = \mathbf{g}_0 - \boldsymbol{\Omega} \times (\boldsymbol{\Omega} \times \mathbf{r}). $$ {#eq:effective-gravity}

This $\mathbf{g}$ is the free fall that we measure on the ground. A plumb line hangs along it, a scale reads $m g$, and the surface of still water is at right angles to it. No experiment with a body at rest on the ground can measure the two parts of $\mathbf{g}$ apart, because both are proportional to the mass (Section 13.2). In this book $g$ is always this sum.

@fig:effective-g-earth shows the two parts at the latitude $45^\circ$. The centrifugal part has the size $\Omega^2 R\cos\lambda$. Its part along the vertical, $\Omega^2 R\cos^2\lambda$, makes $g$ smaller. Its part along the ground, $\Omega^2 R\cos\lambda\sin\lambda$, points toward the equator and tilts $\mathbf{g}$. The tilt is small, so the angle $\delta$ between the plumb line and the line to the centre of the Earth is the ratio of the part along the ground to $g_0$:

$$ \delta = \frac{\Omega^2 R}{2 g_0}\sin 2\lambda. $$ {#eq:plumb-deviation}

::: figure fig:effective-g-earth {fig=m1-13-effective-g-earth width=0.6}
The pull of gravity $\mathbf{g}_0$ toward the centre of the Earth and the centrifugal acceleration $\Omega^2\rho$ away from the axis, at the latitude $45^\circ$. Their sum $\mathbf{g}$ is the free fall in the frame of the ground, and a plumb line hangs along it. The centrifugal arrow is drawn 50 times too long, which makes the angle $\delta$ between $\mathbf{g}$ and the line to the centre about 55 times too large.
:::

At the equator the centrifugal acceleration is largest:

$$ \Omega^2 R = \qty{0.0339}{m/s^2}, $$

which is 1/289 of $g$. There it points straight up, so it does not tilt $\mathbf{g}$. At the poles it is zero. The tilt is largest at $45^\circ$, between the two.

::: example ex:plumb-line-45 (The plumb line at the latitude 45 degrees)
A plumb line hangs at the latitude $\lambda = 45^\circ$. Take a round Earth of radius $R = \const{R_E}$ with the pull $g_0 = \const{g}$ and $\Omega = \qty{7.292e-5}{rad/s}$. Find the angle between the plumb line and the line to the centre of the Earth. How far from the centre does the line of the plumb line pass?

*Solution.* At $45^\circ$, $\sin 2\lambda = 1$, so @eq:plumb-deviation gives

$$ \delta = \frac{\Omega^2 R}{2 g_0} = \qty{1.73e-3}{rad} = \qty{0.099}{°}. $$

The plumb line starts at the surface, at the distance $R$ from the centre, so its line passes the centre at the distance

$$ d = R\,\delta = \qty{11.0}{km}. $$

The bob hangs a little toward the equator, so in the northern half of the Earth the line passes to the south of the centre.

*Check.* The angle is the ratio of a horizontal part of $\qty{0.0170}{m/s^2}$ to $g_0$. A distance of 11 km is 1.7 parts in 1000 of the radius, the same ratio as $\delta$ in radians.
:::

@fig:plumb-deviation-vs-latitude (a) plots @eq:plumb-deviation from the equator to the pole. Panel (b) compares $g$ of the round model with a model of the real Earth that is fitted to measurements. In the round model, $g = g_0 - \Omega^2 R\cos^2\lambda$ grows from $\qty{9.776}{m/s^2}$ at the equator to $g_0 = \const{g}$ at the pole. The second model is the normal gravity of the reference Earth GRS 80. It is not a measurement, but it fits the measurements of $g$ at sea level closely. It grows from $\qty{9.7803}{m/s^2}$ at the equator to $\qty{9.8322}{m/s^2}$ at the poles [@moritz2000]. The difference, $\qty{0.0519}{m/s^2}$, is larger than the $\qty{0.0339}{m/s^2}$ of the turn. The rest, $\qty{0.0180}{m/s^2}$, comes from the shape of the Earth. The Earth is not round: a point at a pole is 21.4 km nearer to the centre than a point on the equator. The centrifugal force made this shape too.

::: figure fig:plumb-deviation-vs-latitude {fig=m1-13-plumb-deviation-vs-latitude width=1.0}
(a) The angle $\delta$ between the plumb line and the line to the centre, from @eq:plumb-deviation, against the latitude. It is zero at the equator and at the pole and largest, $0.099^\circ$, at $45^\circ$. (b) The free fall $g$ at sea level against the latitude. The dashed line is the round model with $g_0 = \const{g}$. The solid line is the normal gravity of the reference Earth GRS 80, a model fitted to the measurements [@moritz2000]. The round model has the shape of the curve and 65 percent of its rise; the flat shape of the Earth gives the rest.
:::

## The flat shape of the Earth {#sec:flattening}

In the frame of the ground the sea is a liquid at rest. So its surface must be at right angles to $\mathbf{g}$ at each point, or the water would flow along it. A surface that is at right angles to $\mathbf{g}$ is a surface of constant potential energy. The centrifugal force has a potential energy too. For a body of mass $m$ it is

$$ U_\text{cf} = -\tfrac12 m\Omega^2\rho^2, $$ {#eq:centrifugal-potential}

because $-\mathrm{d}U_\text{cf}/\mathrm{d}\rho = m\Omega^2\rho$, the centrifugal force away from the axis. It is lowest far from the axis, at the equator. So the sea at the equator stands higher, farther from the centre, until the gravity of the extra height balances the lower centrifugal energy.

Huygens made the first estimate in 1690. Put all the mass of the Earth at its centre, and compare a point on the sea at a pole with a point on the sea at the equator. At the pole $\rho = 0$. At the equator the sea stands at the height $h$ above the distance of the pole from the centre. Its gravitational energy per unit mass is larger by about $g h$, and its centrifugal energy is lower by $\tfrac12\Omega^2R^2$. Both points are on one surface of constant energy, so

$$ h = \frac{\Omega^2 R^2}{2g} = \qty{11.0}{km}. $$

In this model the radius at the equator is 11.0 km longer than the radius at the poles: 1 part in 578. Newton did not put all the mass at the centre. He took an Earth of liquid of the same density all through, and its own flat shape adds to the effect. He found 1 part in 230. The measured value is between the two: the equatorial radius is 21.4 km longer than the polar radius, 1 part in 298 [@moritz2000]. @fig:flattening-models compares the three. The real Earth is denser near its centre than near its surface, so it is between Huygens's Earth with all its mass at the centre and Newton's Earth of one density.

::: figure fig:flattening-models {fig=m1-13-flattening-models width=0.6}
The difference between the equatorial and the polar radius of the Earth. Huygens's model puts all the mass at the centre and gives 11.0 km. Newton's model, a liquid of one density, gives 27.6 km. The measured value is 21.4 km [@moritz2000].
:::

The flat shape and the tilt of the plumb line are one effect. A plumb line is at right angles to the sea, and the sea is at right angles to $\mathbf{g}$. So on the real Earth the plumb line is at right angles to the surface of the sea, and the tilt of the plumb line is the angle between that surface and a sphere. On the real Earth this angle is $0.19^\circ$ at $45^\circ$. This is about two times the $0.099^\circ$ of @eq:plumb-deviation, because the flat shape also tilts the pull of gravity.

## The water in a turning bucket {#sec:bucket}

Put a [bucket]{.idx key="bucket, turning"} of water on a turntable and turn it at the steady rate $\Omega$ about its axis. After a minute the water turns with the bucket, and its surface becomes a bowl. In the frame of the bucket the water is at rest. @fig:bucket-paraboloid shows the forces on a small piece of water at the surface. The piece is at the distance $\rho$ from the axis. The forces are its weight $m g$ down, the centrifugal force $m\Omega^2\rho$ out, and the push of the water around it. The push of a liquid at rest is at right angles to its surface. So the surface is at right angles to the sum of the weight and the centrifugal force, and its slope is

$$ \frac{\mathrm{d}z}{\mathrm{d}\rho} = \frac{\Omega^2\rho}{g}. $$

Here $z$ is the height of the surface above its lowest point, on the axis. Integrate from the axis:

$$ z = \frac{\Omega^2\rho^2}{2g}. $$ {#eq:paraboloid}

The surface is a paraboloid. The potential energy gives the same result in one step: on the surface, $g z - \tfrac12\Omega^2\rho^2$ is constant. The shape does not depend on the liquid or on the depth.

::: figure fig:bucket-paraboloid {fig=m1-13-bucket-paraboloid width=0.6}
A bucket of water turns at the rate $\Omega$ about its axis. In the frame of the bucket, a small piece of water at the surface feels its weight $m g$ and the centrifugal force $m\Omega^2\rho$. The surface is at right angles to their sum, so it is the paraboloid $z = \Omega^2\rho^2/2g$. The dotted line is the level of the water at rest.
:::

::: example ex:bucket (A bucket that turns once a second)
A round bucket of radius $\rho = \qty{0.15}{m}$ turns at one turn a second, $\Omega = \qty{6.283}{rad/s}$. How much higher than the centre does the water stand at the wall? Take $g = \const{g}$.

*Solution.* By @eq:paraboloid at the wall,

$$ z = \frac{\Omega^2\rho^2}{2g} = \qty{4.53}{cm}. $$

*Check.* The volume of the water does not change. The mean height of a paraboloid over a round base is half its height at the edge. So the water at the centre falls by 2.3 cm below the level at rest, and the water at the wall rises by 2.3 cm. The rise grows as the square of the rate: at two turns a second it is four times as large.
:::

A paraboloid is the shape of a good mirror. It sends all the rays of light that are parallel to its axis to one point, the focus. A paraboloid $z = \rho^2/(4\ell)$ has its focus at the height $\ell$ above its lowest point, so by @eq:paraboloid a turning liquid makes a mirror with the focal length

$$ \ell = \frac{g}{2\Omega^2}. $$

Astronomers use it. A dish of mercury that turns once in 8.5 s has $\Omega = \qty{0.739}{rad/s}$ and the focal length $\qty{8.98}{m}$. The Large Zenith Telescope in Canada had such a mirror, 6 m across, with a focal length of 9.0 m. The mirror can only look straight up, along $\mathbf{g}$, and it cannot follow a star. It sees the strip of sky that the turn of the Earth carries over it. @fig:liquid-mirror shows the mirror and its focal length.

::: figure fig:liquid-mirror {fig=m1-13-liquid-mirror width=1.0 alt="Left: a dish of mercury 6 metres across, cut through its axis and drawn to scale. Its surface is a shallow bowl. Vertical rays of light come down, reflect from the surface and all meet at the focus F, 8.98 metres above the centre. Right: the focal length against the time of one turn, a curve that grows as the square of the time, from 0 to about 18 metres at 12 seconds. A dot marks 8.5 seconds and 8.98 metres."}
(a) A dish of mercury 6 m across that turns once in 8.5 s, cut through its axis and drawn to scale. Its edge is only 0.25 m above its centre. Rays parallel to the axis reflect from the surface and all pass through the focus $F$, \qty{8.98}{m} above the centre. (b) The focal length $\ell = g/(2\Omega^2) = gT^2/(8\pi^2)$ against the time $T$ of one turn. It grows as $T^2$.
:::

::: check chk:centrifugal-force
1. At which latitudes does a plumb line point exactly at the centre of a round Earth?
2. A bucket of radius 0.10 m turns at two turns a second. How much higher than the centre does the water stand at the wall?
3. If the Earth turned twice as fast, what would the centrifugal acceleration at the equator be?
4. A mirror of turning liquid must look straight up. Why can it not be tilted, as a glass mirror can?
:::
