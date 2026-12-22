---
title: g on the real Earth
---

Carry a good pendulum clock from the equator to the far north, keep it at the same temperature, and it runs fast. Nothing in the clock has changed. What has changed is $g$. Chapters 1 to 10 used one value, $g = \const{g}$, at every place. But a gravimeter, or a careful phone pendulum, shows that $g$ falls with the height. It is about \qty{0.05}{m/s^2} larger at the poles than at the equator, because the Earth turns and is not round. And it changes a little near a dense rock or a cave. How large is each effect?

## g falls with the height

Outside a spherical Earth of radius $R$, the field at the height $h$ above the surface is, by @eq:field-point-mass,
$$ g(h) = \frac{GM}{(R + h)^2} = g_\text{s}\,\frac{R^2}{(R + h)^2} , $$ {#eq:g-height}
where $g_\text{s} = GM/R^2$ is the field at the surface. For $h \ll R$, the first two terms of the binomial series give
$$ g(h) \approx g_\text{s}\left(1 - \frac{2h}{R}\right) . $$ {#eq:g-height-linear}
So $g$ falls by $2g_\text{s}/R = \qty{3.08e-6}{m/s^2}$ for each metre of height. That is about 0.03 percent for each kilometre. Geodesists use the value \qty{3.086e-6}{m/s^2} per metre [@moritz2000], close to $2g_\text{s}/R$.

::: example ex:g-at-iss (The field at the height of the ISS)
The International Space Station moves at about $h = \qty{4.20e5}{m}$ above the ground. Find the field there, with $g_\text{s} = \const{g}$ and $R = \const{R_E_mean}$.

*Solution.* By @eq:g-height,
$$ g = g_\text{s}\,\frac{R^2}{(R + h)^2} = \qty{8.63}{m/s^2} , $$
that is 0.880 of the field at the ground.

*Check.* The straight line @eq:g-height-linear gives $g_\text{s}(1 - 2h/R) = \qty{8.52}{m/s^2}$, a little low, because $h/R = 0.066$ is not small enough for one term of the series. The astronauts float in the station, but not because there is no gravity: 88 percent of their weight still acts on them. They float because they and the station fall together (@mis:no-gravity-in-orbit).
:::

@fig:g-vs-height shows the field from the ground out to the distance of the satellites of the navigation systems and beyond.

::: figure fig:g-vs-height {fig=m1-11-g-vs-height width=0.85}
The field $g = g_\text{s}R^2/(R + h)^2$ against the height $h$ above the ground. The dashed line is the straight line $g_\text{s}(1 - 2h/R)$, good near the ground. The dots mark the International Space Station at \qty{420}{km}, where $g$ is 0.88 of $g_\text{s}$, the navigation satellites at about \qty{20200}{km}, and the geostationary orbit at \qty{35786}{km}.
:::

## The rotation and the shape of the Earth

Stand still on the ground, and you still go around the axis of the Earth. The Earth turns once in a [sidereal day]{.idx} with the angular speed $\omega = \qty{7.292115e-5}{rad/s}$. A body at rest on the ground at the latitude $\lambda$ moves on a circle of radius $R\cos\lambda$ about the axis. It has an acceleration $\omega^2 R\cos\lambda$ toward the axis, and a part of the pull of gravity must give it. What is left is the force that a spring scale reads and the acceleration of free fall that a pendulum measures relative to the ground. So the measured $g$ is the field of gravity minus the centripetal acceleration of the place, as vectors. At the equator the two are on one line, and $g$ is smaller by
$$ \omega^2 R_\text{eq} = \qty{0.0339}{m/s^2} , $$
with $R_\text{eq} = \const[4]{R_E}$. At the poles the circle has zero radius, and the rotation changes nothing. Between them the centripetal acceleration points to the axis, not to the centre, so the measured $g$ does not point exactly to the centre of the Earth. On a round Earth that turns, a plumb line would hang off the line to the centre by up to about $0.1^\circ$. @fig:plumb-line-tilt shows this angle. Chapter 13 treats the same effect in a frame that turns with the Earth.

::: figure fig:plumb-line-tilt {fig=m1-11-plumb-line-tilt width=1.0 alt="(a) A cross-section of the Earth with its axis, and a point P at the latitude 45 degrees. At P an arrow g 0, the field of gravity, points to the centre O. A short arrow points from P to the axis: the centripetal acceleration, drawn 100 times too long. The measured g, the field minus the centripetal acceleration, points a little away from O, and its line meets the axis below O. (b) A graph of the angle between the measured g and the line to the centre against the latitude: zero at the equator and at the poles, and largest, 0.099 degrees, at 45 degrees."}
The direction of the measured $g$ on a round Earth that turns. (a) At the latitude $45^\circ$, the field of gravity $\mathbf{g}_0$ points to the centre O. The measured $\mathbf{g}$ is $\mathbf{g}_0$ minus the centripetal acceleration $\omega^2 R\cos\lambda$, which is drawn 100 times too long. A plumb line along $\mathbf{g}$ meets the axis below O. (b) The angle $\delta$ between $\mathbf{g}$ and the line to the centre is zero at the equator and at the poles, and largest, $0.099^\circ$, near $45^\circ$.
:::

The rotation also gave the Earth its shape. Over millions of years the rock flowed, slowly, like a thick fluid, and the Earth took the shape of a flattened ball. Its radius at the equator is \qty{6378.137}{km} and at the poles \qty{6356.752}{km}, \qty{21}{km} less [@moritz2000]. At the poles you stand closer to the centre, and $g$ is larger. The surface of the sea follows a surface of constant potential of gravity and rotation together, and this flattened shape is close to it.

Geodesists put the two effects together in the [normal gravity]{.idx} of the [Geodetic Reference System 1980]{.idx}, the field of a flattened Earth that turns [@moritz2000]. At sea level and at the latitude $\lambda$, a short form of it is
$$ g(\lambda) = \qty{9.780327}{m/s^2} \left(1 + 0.0053024\sin^2\lambda - 0.0000058\sin^2 2\lambda\right) , $$ {#eq:normal-gravity}
to about \qty{1e-6}{m/s^2}. At the height $h$, subtract $\qty{3.086e-6}{m/s^2} \times h$, with $h$ in metres. Chapter 1 used this formula for the lab of free fall.

::: example ex:g-equator-poles (g at the equator, at 45 degrees and at the poles)
Find $g$ at sea level at the equator, at the latitude of $45^\circ$ and at the poles, from @eq:normal-gravity.

*Solution.* At the equator $\sin\lambda = 0$, so $g = \qty{9.780}{m/s^2}$. At $45^\circ$, $\sin^2\lambda = 0.5$ and $\sin^2 2\lambda = 1$, so
$$ g_{45} = 9.780327 \times (1 + 0.0026512 - 0.0000058)\ \mathrm{m/s^2} = \qty{9.806}{m/s^2} . $$
At the poles $\sin^2\lambda = 1$ and $\sin 2\lambda = 0$, so $g = 9.780327 \times 1.0053024\ \mathrm{m/s^2} = \qty{9.832}{m/s^2}$.

*Check.* From the equator to the poles $g$ grows by \qty{0.052}{m/s^2}, about 0.5 percent. The rotation by itself gives \qty{0.034}{m/s^2} of that, two thirds. The rest, \qty{0.018}{m/s^2}, comes from the flattened shape. A pendulum clock that keeps time at the equator gains about 0.26 percent of a day, about 230 seconds, at the poles. @exr:pendulum-clock asks the same question for two cities.
:::

@fig:g-vs-latitude draws @eq:normal-gravity and the part of it that comes from the rotation.

::: figure fig:g-vs-latitude {fig=m1-11-g-vs-latitude width=0.85}
The normal gravity $g$ at sea level against the latitude $\lambda$, from the formula of the Geodetic Reference System 1980 [@moritz2000]. It grows from \qty{9.780}{m/s^2} at the equator to \qty{9.832}{m/s^2} at the poles. The dashed curve is the value at the poles minus the part of the centripetal acceleration along the vertical, $\omega^2R_\text{eq}\cos^2\lambda$. The gap between the two curves is the effect of the flattened shape.
:::

## Local masses and gravimetry

A smooth Earth would have exactly the normal gravity as its field. The real Earth has mountains, dense ores, salt domes, caves and the water under the ground. Each of them adds its own small field to the normal one. The difference between the measured $g$ and the normal $g$ at the same place and height is a [gravity anomaly]{.idx}. Instruments that measure $g$, called [gravimeters]{.idx}, find these anomalies. Geologists use them to look for ore, oil and caves, and to see how the water under the ground changes.

How large is such a field? A buried ball is the simplest case. Take a ball of rock whose density is larger than the rock around it by $\Delta\rho$. By the shell theorem the extra mass $\Delta M = \tfrac43\pi r_0^3\Delta\rho$ of a ball of radius $r_0$ pulls as a point mass at its centre, at the depth $d$. At a point on the ground at the distance $x$ along the ground from the point above the centre, the vertical part of its field is
$$ \Delta g(x) = \frac{G\,\Delta M\,d}{(x^2 + d^2)^{3/2}} . $$ {#eq:buried-ball}
It is largest right above the ball, $\Delta g = G\,\Delta M/d^2$, and falls to half of that at $x = 0.766d$. So the width of the bump tells the depth of the ball.

::: example ex:buried-ball (The anomaly of a buried ore body)
A ball of ore of radius $r_0 = \qty{100}{m}$ has a density larger than the rock around it by $\Delta\rho = \qty{1000}{kg/m^3}$. Its centre is at the depth $d = \qty{200}{m}$. Find the largest anomaly on the ground, with $G = \const[3]{G}$.

*Solution.* The extra mass is
$$ \Delta M = \tfrac43\pi r_0^3\,\Delta\rho = \qty{4.19e9}{kg} . $$
Right above the centre, @eq:buried-ball gives
$$ \Delta g = G\,\Delta M/d^2 = \qty{6.99e-6}{m/s^2} . $$

*Check.* This is 0.7 parts in a million of $g$. Going \qty{2}{m} up a hill changes $g$ by about as much, so a survey must know the height of each point to a few centimetres. @fig:gravity-anomaly shows the anomaly along a line on the ground.
:::

::: figure fig:gravity-anomaly {fig=m1-11-gravity-anomaly width=0.85}
(a) The gravity anomaly $\Delta g$ along a line on the ground above a buried ball of ore, from @eq:buried-ball, for the ball of @ex:buried-ball. (b) The ball, of radius \qty{100}{m}, with its centre \qty{200}{m} below the ground. The bump has its peak of \qty{7.0e-6}{m/s^2} right above the ball, and half of it at \qty{153}{m} to each side.
:::

## The standard value

Because $g$ changes from place to place, a standard needs one fixed number. The standard acceleration of free fall is
$$ g_\text{n} = \const{g_n} , $$
exactly, by agreement. It is close to the normal gravity at sea level at $45^\circ$, \qty{9.806}{m/s^2}, but it is not a measurement at any place. It defines units such as the [kilogram-force]{.idx} and the "g" in which pilots and engineers give accelerations. For a falling body or a weight, this book uses $\const{g}$, or the local value when the place is known.

::: check chk:g-on-the-earth
1. By how much does $g$ change when you go up \qty{100}{m} in a tall building?
2. Why does the rotation of the Earth change $g$ at the equator but not at the poles?
3. A person stands on a bathroom scale at the equator and then at the North Pole. Which reading is larger, and by about how many percent?
4. A survey above a cave filled with air finds an anomaly. Is $\Delta g$ positive or negative?
:::
