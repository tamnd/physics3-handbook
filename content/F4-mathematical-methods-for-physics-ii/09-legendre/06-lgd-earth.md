---
title: The field and the shape of the Earth
---

A ship, a plane and a phone all need the field of the Earth at their own place and date. No one can measure it everywhere, so observatories and satellites measure it where they can, and a fit turns their data into coefficients of @eq:lgd-general. This section reads those coefficients: first the field, then the same kind of expansion for the pull of the Earth on a satellite.

## The coefficients of the field

Above the ground the air carries almost no current, so the field is $\mathbf{B} = -\nabla V$ with $\nabla^2 V = 0$. The International Geomagnetic Reference Field writes the potential of the sources inside the Earth as
$$ V = a\sum_{n=1}^{13}\left(\frac{a}{r}\right)^{n+1}\sum_{m=0}^{n}\left(g_n^m\cos m\varphi + h_n^m\sin m\varphi\right)S_n^m(\cos\theta) , $$ {#eq:lgd-igrf}
with the reference radius $a = \qty{6371.2}{km}$ and the Schmidt functions of @eq:lgd-schmidt [@beggan2026]. The tables call the degree $n$ where this chapter says $\ell$. Here $\theta$ is the colatitude, $90°$ less the latitude, and $\varphi$ is the longitude east. The numbers $g_n^m$ and $h_n^m$ are the **geomagnetic Gauss coefficients**, in nanotesla. A model lists them every five years, with a rate of change for the next five, since the field drifts.

The field at a place follows by differentiation. Its part to the north is $X = -B_\theta$, to the east $Y = B_\varphi$ and down $Z = -B_r$, with
$$ B_r = -\frac{\partial V}{\partial r} , \qquad B_\theta = -\frac{1}{r}\frac{\partial V}{\partial\theta} , \qquad B_\varphi = -\frac{1}{r\sin\theta}\frac{\partial V}{\partial\varphi} . $$
From these come the strength $F$ and the horizontal part $H = \sqrt{X^2 + Y^2}$. The declination $D$ is the angle of $H$ east of true north, and the inclination $I$ is the angle of the field below the horizontal.

## The dipole and its tilt

The degree $n = 1$ has three coefficients. With $S_1^0 = \cos\theta$ and $S_1^1 = \sin\theta$, its potential is
$$ V_1 = \frac{a^3}{r^2}\left(g_1^0\cos\theta + g_1^1\sin\theta\cos\varphi + h_1^1\sin\theta\sin\varphi\right) = \frac{a^3}{r^2}\,\mathbf{g}\cdot\hat{\mathbf{r}} , $$
with $\mathbf{g} = (g_1^1, h_1^1, g_1^0)$ in the axes $x$, $y$, $z$. That is the potential $\mu_0\,\mathbf{m}\cdot\hat{\mathbf{r}}/(4\pi r^2)$ of a dipole at the centre, with $\mathbf{m} = 4\pi a^3\mathbf{g}/\mu_0$. On the equator of this dipole the field is $B_0 = \lvert\mathbf{g}\rvert$, and at its poles it is $2B_0$.

::: example ex:lgd-earth-dipole (The magnet inside the Earth)
IGRF-14 gives for 2025 $g_1^0 = \qty{-29350.0}{nT}$, $g_1^1 = \qty{-1410.3}{nT}$ and $h_1^1 = \qty{4545.5}{nT}$. Find the dipole moment of the Earth, the tilt of its axis and the place where the axis comes out in the north.

*Estimate.* The first coefficient is ten times the others, so the axis is close to the axis of spin. With $B_0 \approx \qty{3e-5}{T}$ and $a^3 \approx \qty{2.6e20}{m^3}$, the moment is about $10^7 \times \qty{2.6e20}{} \times \qty{3e-5}{} \approx \qty{8e22}{A.m^2}$.

*Solution.* The size of $\mathbf{g}$ is $B_0 = \sqrt{29350.0^2 + 1410.3^2 + 4545.5^2}\ \unit{nT} = \qty{29733}{nT}$. With $4\pi/\mu_0 = \qty{1e7}{A/(T.m)}$,
$$ m = \frac{4\pi a^3 B_0}{\mu_0} = 10^7 \times (\qty{6.3712e6}{m})^3 \times \qty{2.9733e-5}{T} = \qty{7.69e22}{A.m^2} . $$
The moment points along $\mathbf{g}$, mostly toward $-z$, so the magnet inside the Earth has its south pole in the north. The axis meets the northern hemisphere along $-\mathbf{g}$, at the angle $\theta_0$ from the axis of spin with $\cos\theta_0 = -g_1^0/B_0 = 0.98711$, so the tilt is $\theta_0 = \qty{9.21}{°}$. Its longitude is the angle of $(-g_1^1, -h_1^1) = (1410.3, -4545.5)$, which is \qty{-72.76}{°}. The north geomagnetic pole lies at \qty{80.79}{°} N, \qty{72.76}{°} W, between Canada and Greenland.

*Check.* The field at the poles of this dipole is $2B_0 = \qty{59.5}{\mu T}$, the largest value in panel (b) of @fig:lgd-opening.
:::

The geomagnetic pole is the pole of the best dipole, not the place where a compass needle stands upright. That place, the dip pole, is where $H = 0$ in the whole model. It lay near \qty{85.7}{°} N, \qty{138.8}{°} E in 2025, \qty{13}{°} from the geomagnetic pole, pushed there by the higher degrees. The dipole changes too (@fig:lgd-dipole-history). From 1900 to 2025 its field $B_0$ fell from \qty{32176}{nT} to \qty{29733}{nT}, by \qty{7.6}{\%}. Its tilt grew to \qty{11.54}{°} in 1955 and has shrunk since, to \qty{9.21}{°}.

::: figure fig:lgd-dipole-history {fig=f4-09-dipole-history width=1}
The dipole of the Earth from the 26 models of IGRF-14, 1900 to 2025, one dot every five years. (a) The field $B_0$ on its equator, from \qty{32176}{nT} to \qty{29733}{nT}. (b) The tilt of its axis from the axis of spin, highest in 1955 at \qty{11.54}{°}.
:::

## How much each degree adds

The degrees can be compared by power. The mean of $B^2$ over the sphere $r = a$ splits into one term for each degree, since the harmonics are orthogonal. With the Schmidt scale the term of degree $n$ is
$$ R_n = (n + 1)\sum_{m=0}^{n}\left[\left(g_n^m\right)^2 + \left(h_n^m\right)^2\right] . $$ {#eq:lgd-lowes}
For 2025 the dipole gives $R_1 = \qty{1.768e9}{nT^2}$, \qty{92.9}{\%} of the whole. The quadrupole gives $R_2 = \qty{8.53e7}{nT^2}$, and $R_{13}$ is only \qty{127.5}{nT^2}. On a log scale the power falls along a nearly straight line (@fig:lgd-lowes).

The fall comes from distance, as in @sec:lgd-multipoles. The sources lie in the liquid core, below the radius $c = \qty{3485}{km}$. By @eq:lgd-igrf each coefficient grows by $(a/c)^{n+2}$ as one goes down to $r = c$, so $R_n$ grows by $(a/c)^{2n+4}$. At the top of the core all the degrees from 2 to 13 carry about the same power, between $4.5 \times 10^9$ and $1.6 \times 10^{10}$ in $\unit{nT^2}$. The \qty{2900}{km} of mantle filter the fine patterns out, as half the radius filtered the band $\ell = 9$ in @sec:lgd-spheres. Above degree 13 the field of magnetized rocks in the crust takes over at the ground, and the model stops there.

::: figure fig:lgd-lowes {fig=f4-09-lowes width=1}
The power of the field of the Earth in each degree $n$, from @eq:lgd-lowes, on a log scale. (a) At the ground, $r = a$, for 2025 (dots), from \qty{1.768e9}{nT^2} for the dipole to \qty{127.5}{nT^2} for $n = 13$. (b) The same numbers times $(a/c)^{2n+4}$, at the top of the core, $r = \qty{3485}{km}$. From $n = 2$ on they lie within a factor of 4 of each other.
:::

The truncation shows on a map (@fig:lgd-degrees). The field to degree 2 already has a weak patch, at \qty{11}{°} S, \qty{53}{°} W over Brazil; the whole model puts it at \qty{26}{°} S, \qty{60}{°} W. Yet degree 2 misses the whole model by \qty{5.1}{\mu T} as a root mean square. To degree 4 the miss is \qty{1.1}{\mu T}, and to degree 8 it is \qty{91}{nT}. In Hanoi the dipole gives \qty{31.5}{\mu T}, degree 2 gives \qty{40.6}{\mu T}, and the whole model \qty{45.8}{\mu T}.

::: figure fig:lgd-degrees {fig=f4-09-degrees width=1 interactive=lgd-igrf}
The field of the Earth in 2025 from the coefficients up to degree 2, on the map of @fig:lgd-opening. (a) Its strength, in grey steps of \qty{5}{\mu T}, with the lines 30, 40, 50 and \qty{60}{\mu T}. (b) Its miss against the whole model to degree 13, with the lines $-10$, $-5$, $5$ and \qty{10}{\mu T} (accent where the model is stronger). The dot is Hanoi. In the moving figure, you set the largest degree from 1 to 13 and watch the miss shrink.
:::

## The bulge and the orbit

Gravity outside the Earth obeys the same Laplace equation, and geodesy expands it the same way. The Earth spins, so it bulges at the equator: its flattening is $1/298.26$ [@petit2010]. The bulge has an axis of symmetry, so its main term is zonal, a $P_2$:
$$ U = -\frac{GM}{r}\left[1 - J_2\left(\frac{R}{r}\right)^2 P_2(\cos\theta) - \dots\right] , \qquad J_2 = \qty{1.0826e-3}{} , $$ {#eq:lgd-j2}
with $GM = \qty{3.986004e14}{m^3/s^2}$ and $R = \qty{6378.137}{km}$. This number is the **zonal coefficient $J_2$**. It is positive because the extra mass lies round the equator, where $P_2(\cos\theta) = -\tfrac{1}{2}$.

A satellite on a tilted orbit passes over the bulge, which pulls it toward the plane of the equator. The pull makes a torque on the orbit, and the orbit turns like a gyroscope: its plane precesses round the axis of the Earth. Averaged over one turn, @eq:lgd-j2 gives the rate at which the node, the point where the satellite crosses the equator going north, moves round:
$$ \dot\Omega = -\frac{3}{2}\,n\,J_2\left(\frac{R}{a}\right)^2\cos i , \qquad n = \sqrt{\frac{GM}{a^3}} , $$ {#eq:lgd-precession}
for a circular orbit of radius $a$ and inclination $i$. Here $n$ is the angular speed of the satellite and $a$ the radius of its orbit, not the degree and the reference radius of @eq:lgd-igrf. An orbit that goes east, with $i < 90°$, turns west. A polar orbit does not turn, and an orbit past the poles, $i > 90°$, turns east (@fig:lgd-precession).

::: example ex:lgd-sun-sync (An orbit that keeps the Sun)
A weather satellite flies \qty{800}{km} above the equator on a circular orbit. Its plane should turn east by \qty{360}{°} a year, so that it passes over each place at the same local time. Find the inclination.

*Estimate.* The plane must turn east, so the orbit must be past the poles, $i > 90°$. The rate needed, about \qty{1}{°} a day, is small, so $i$ should be close to \qty{90}{°}.

*Solution.* The radius is $a = \qty{7178.1}{km}$, so $n = \sqrt{GM/a^3} = \qty{1.0381e-3}{rad/s}$ and the period is \qty{100.9}{min}. With these numbers
$$ \frac{3}{2}\,n\,J_2\left(\frac{R}{a}\right)^2 = \qty{1.3310e-6}{rad/s} = \qty{6.589}{°/d} . $$
The year of the seasons has \qty{365.2422}{d}, so the rate needed is $\dot\Omega = \qty{0.98565}{°/d}$. Then $\cos i = -0.98565/6.589 = -0.14959$, and $i = \qty{98.60}{°}$.

*Check.* The space station, \qty{420}{km} up at \qty{51.64}{°}, has $\dot\Omega = \qty{-4.95}{°/d}$ by @eq:lgd-precession. The plane of its orbit does turn west by about \qty{5}{°} a day.
:::

::: figure fig:lgd-precession {fig=f4-09-precession width=1}
The turn of an orbit plane by the bulge of the Earth. (a) A tilted orbit round the flattened Earth, with the flattening drawn 40 times too large. The bulge pulls the orbit toward the equator, and the node $\Omega$ moves round the axis. (b) The rate $\dot\Omega$ from @eq:lgd-precession against the inclination $i$, for circular orbits \qty{800}{km} up (accent) and \qty{400}{km} up (dashed). The thin line is \qty{0.98565}{°/d}, the rate that keeps the Sun; the \qty{800}{km} orbit meets it at \qty{98.60}{°} (dot).
:::

::: check chk:lgd-earth
1. Why does the IGRF potential start at $n = 1$ and not at $n = 0$?
2. In 1900, $g_1^0 = \qty{-31543}{nT}$. Was the dipole stronger or weaker than in 2025, if the other two coefficients changed little?
3. At which inclination does the plane of a circular orbit not turn at all?
:::
