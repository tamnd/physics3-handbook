---
title: The Earth as a top
---

The axis of the Earth turns round the pole of the ecliptic once in about 25 800 years, as A1 found from the stars (@fig:sky-pole-path), and M1 found the torque that this needs, \qty{1.8e22}{N m}. Both started from the measured rate. This section goes the other way. It finds the rate from the shape of the Earth and the orbits of the Sun and the Moon, and then a nod of the axis with a period of 18.6 years. The data of the IERS show both, and how well the theory of today fits them.

## The pull on the bulge

The Earth is a flat symmetric top, with $C > A$ for its moments about the axis and across it (@sec:rgd-free-top). The Sun and the Moon pull harder on the near side of its bulge than on the far side (@fig:gyr-bulge). A body of mass $M$ at the distance $r$, in a direction at the angle $\chi$ from the axis, has the potential energy

$$ U = \mathrm{const} + \frac{3GM}{2r^3}\,(C - A)\cos^2\chi $$

with the Earth, to the first order in the size of the Earth over $r$ [@goldstein2002classical]. The energy is lowest for $\chi = 90^\circ$, with the body over the equator, so the pull tries to turn the bulge toward the body.

The Sun and the Moon go round far faster than the axis moves, so the axis feels only the mean over an orbit. For an orbit in the ecliptic, the mean of $\cos^2\chi$ over a turn is $\tfrac12\sin^2\varepsilon$, where $\varepsilon$ is the tilt of the axis from the pole of the ecliptic. So

$$ \langle U\rangle = \mathrm{const} - \frac{3GM}{4r^3}\,(C - A)\cos^2\varepsilon . $$ {#eq:gyr-earth-potential}

The Earth is then a top with the tilt $\theta = \varepsilon$ in this potential. Its spin is fast, with $p_\psi = C\omega$, so its axis takes the slow rate of @eq:gyr-fast-top. For a top in a potential $U(\theta)$ this rate is $\dot\phi = -U'(\theta)/(p_\psi\sin\theta)$, which gives $mgl/(I_3\omega_3)$ for the weight. Here $U'(\varepsilon) = (3GM/2r^3)(C - A)\sin\varepsilon\cos\varepsilon$, and

$$ \dot\phi = -\Omega , \qquad \Omega = \frac{3GM}{2r^3\omega}\,H\cos\varepsilon , \qquad H = \frac{C - A}{C} . $$ {#eq:gyr-earth-rate}

The sign is the new thing. The weight pulls the top down, away from the vertical, and the top goes round with its spin. The Sun and the Moon pull the axis toward the pole of the ecliptic, and the axis goes round against the spin, the westward slide of the equinoxes of A1.

::: figure fig:gyr-bulge {fig=m3-08-bulge width=1}
The pull on the bulge of the Earth, not to scale. (a) The Moon pulls harder on the near half of the bulge, with the force $F_1$, than on the far half, with $F_2$, so the pull has a torque that tries to turn the equator into the plane of the orbit. The torque $\tau$ points out of the page, at right angles to $\mathbf{L}$ along the axis. (b) The sky round the pole $K$ of the ecliptic, seen from the north. The pole $P$ of the Earth goes round $K$ at $\varepsilon = 23.44^\circ$ in about 25 700 years, clockwise, against the spin. The pole $K_\mathrm{M}$ of the orbit of the Moon is $5.145^\circ$ from $K$ and goes round it once in 18.6 years, and $P$ nods on a small ellipse round its mean place, here much enlarged.
:::

For a body in a circle, $GM/r^3$ is the square of its rate round the Earth. For the Sun this is $n_\odot^2$, with $n_\odot$ the rate of the Sun. For the Moon, $GM/r^3$ has its mass, with $n_\mathrm{m}^2 = G(M_\oplus + M_\mathrm{m})/r^3$, so $GM_\mathrm{m}/r^3 = n_\mathrm{m}^2\,\mu/(1 + \mu)$ with $\mu = M_\mathrm{m}/M_\oplus$. Thus only periods and ratios enter, all known well.

::: example ex:gyr-earth-rate (The precession of the Earth from its shape)
*Problem.* Find the precession of the Earth in seconds of arc a year. Use $H = \num{3.273795e-3}$, $\omega = \qty{7.292115e-5}{rad/s}$ [@petit2010], $\varepsilon = 23.4393^\circ$, the year of \qty{365.256}{d} and the month of \qty{27.3217}{d} round the stars, and $\mu = 0.0123000$. Find the shares of the Sun and the Moon, and the period of one turn.

*Estimate.* @eq:gyr-earth-rate gives roughly $n_\odot^2H/\omega$. For the Sun $n_\odot = 2\pi/\mathrm{yr} = \qty{2.0e-7}{rad/s}$, and $n_\odot^2H/\omega \approx \qty{1.8e-12}{rad/s}$, or about \qty{6e-5}{rad/yr}, some ten seconds of arc a year. The Moon goes round 13.4 times as fast, so the square of its rate is 178 times that of the Sun, but $\mu$ is about $1/81$. Its share should be about twice that of the Sun.

*Solution.* For the Sun, $n_\odot = \qty{1.9910e-7}{rad/s}$, and
$$ \Omega_\odot = \frac{3n_\odot^2}{2\omega}H\cos\varepsilon = \qty{2.449e-12}{rad/s} = \qty{15.94}{″/yr} . $$
For the Moon, $n_\mathrm{m} = \qty{2.6617e-6}{rad/s}$, and $n_\mathrm{m}^2\mu/(1 + \mu)$ is 2.172 times $n_\odot^2$, so $\Omega_\mathrm{m} = \qty{34.62}{″/yr}$. The sum is $\Omega = \qty{50.56}{″/yr}$, and a full turn of $\qty{1296000}{″}$ takes 25 630 years. The orbits are not quite circles in the ecliptic. The eccentricity of the orbit of the Moon, 0.055, raises the mean of $1/r^3$ by $0.45\%$. Its tilt of $5.145^\circ$ to the ecliptic lowers the mean pull by the factor $1 - \tfrac32\sin^2 i = 0.988$. With these, $\Omega_\mathrm{m} = \qty{34.36}{″/yr}$, $\Omega_\odot = \qty{15.95}{″/yr}$, and
$$ \Omega = \qty{50.31}{″/yr} , $$
a turn in 25 760 years. The Moon gives $68\%$ of it.

*Check.* The model of the IAU has the equator turn on the fixed ecliptic of 2000 at $\qty{5038.48}{″}$ a century, or \qty{50.385}{″/yr} [@capitaine2003]. Ours is low by $0.15\%$. The rate of A1, \qty{50.288}{″/yr}, is lower still, because the ecliptic itself moves under the pull of the planets. That shifts the equinoxes by $\qty{0.10}{″/yr}$ the other way, and @eq:gyr-earth-rate leaves it out.
:::

How good is this test? Not as good as it looks. The dynamical flattening $H$ cannot be found from the shape of the Earth alone, since it needs $C$ and not only $C - A$. The value of the IERS was fitted to the measured precession, so the example shows that the theory and its numbers agree, not that it predicts the rate. What it does give is the inside of the Earth. The field of gravity of satellites gives $J_2 = (C - A)/(M_\oplus R_\mathrm{e}^2) = \num{1.0826e-3}$, with $R_\mathrm{e}$ the radius at the equator, [@petit2010], and $J_2/H = C/(M_\oplus R_\mathrm{e}^2) = 0.3307$. A ball of one density has $0.4$, so the Earth is denser toward its centre. Long before satellites, the pull of gravity measured with pendulums gave nearly the same $J_2$, so the precession told this before the seismic waves showed the core.

## The nod of 18.6 years

The orbit of the Moon is tilted by $i = 5.145^\circ$ to the ecliptic. The Sun pulls on that orbit too, and its node goes round the ecliptic backward, once in 18.6 years. The Moon pulls the axis of the Earth toward the pole of its own orbit, and that pole goes round the pole of the ecliptic on a small circle of radius $i$ (@fig:gyr-bulge). So the pull of the Moon changes its direction with a period of 18.6 years, and the axis nods with that period.

Take the pole of the orbit of the Moon $i$ off the pole of the ecliptic, at the angle $N$ along the ecliptic, with $N$ turning at the rate $-\nu$, $\nu = 2\pi/(\qty{18.61}{yr})$. To the first order in $i$, the pull of the Moon adds to the mean precession the two rates

$$ \dot\varepsilon = -\Omega_\mathrm{m}\,i\cos N , \qquad \dot\phi = -2\Omega_\mathrm{m}\,i\cot 2\varepsilon\,\sin N , $$

as @exr:gyr-moon-nod works out. Since $N$ turns at the rate $-\nu$, both integrate to swings of the period 18.6 years:

$$ \Delta\varepsilon = \frac{\Omega_\mathrm{m}\sin i}{\nu} , \qquad \Delta\phi = 2\Delta\varepsilon\cot2\varepsilon . $$ {#eq:gyr-earth-nod}

With $\Omega_\mathrm{m} = \qty{34.36}{″/yr}$ and $\nu = \qty{0.3376}{rad/yr}$ the tilt swings by $\Delta\varepsilon = \qty{9.13}{″}$ each way, and the turn round the pole by $\Delta\phi = \qty{17.09}{″}$. This is the nutation that Bradley announced in 1748, after watching the stars for a whole turn of the node of the Moon [@bradley1748]. The model of the IAU has $\qty{9.205}{″}$ and $\qty{17.206}{″}$ for the largest term of its series [@petit2010]. Ours are low by $0.9\%$ and $0.7\%$, the share that the higher terms and the shape of the Moon's orbit leave.

Unlike the precession, the nod is a test. Its size needs the same $H$ as the precession and no new number, so once $H$ is fitted to the precession, the nod is predicted. On the sky the pole lies at the angle $\varepsilon$ from the pole of the ecliptic, so a turn by $\Delta\phi$ moves it by $\Delta\phi\sin\varepsilon$. In 18.6 years it draws a small ellipse round its mean place, with the half axes $\Delta\varepsilon = \qty{9.13}{″}$ toward the pole of the ecliptic and $\Delta\phi\sin\varepsilon = \qty{6.80}{″}$ along its path.

## What the IERS sees

The IAU model gives the place of the celestial pole as two angles $X$ and $Y$, its offsets toward the equinox and at right angles to it, from the tables of Chapter 5 of the IERS Conventions [@petit2010] (data set `iau-precession`). The precession makes $X$ grow by $\qty{2004.19}{″}$ a century, which is $\qty{5038.48}{″}$ times $\sin\varepsilon$. On top of it the largest nod adds $\qty{-6.844}{″}\sin\Omega_\mathrm{n}$ to $X$ and $\qty{9.205}{″}\cos\Omega_\mathrm{n}$ to $Y$, where $\Omega_\mathrm{n}$ is the longitude of the node of the Moon. These are the two half axes of the ellipse, $6.80$ and $9.13$ in our numbers. The series has more than a thousand further terms. The next largest have periods of half a year, \qty{0.52}{″} in $X$ and \qty{0.57}{″} in $Y$, and of half a month, \qty{0.10}{″}. The pull of the Sun on the bulge vanishes when the Sun crosses the equator and is largest at the solstices, so it beats twice a year, and the pull of the Moon twice a month. The means of @eq:gyr-earth-potential smooth these beats away.

Radio telescopes across the world watch quasars billions of light years away, and from the timing of their signals the IERS finds where the pole really is. Its series gives this for every day since 1984. It gives the difference from the model, $\mathrm{d}X$ and $\mathrm{d}Y$ [@iers-eop20c04] (data set `iers-eop`). @fig:gyr-nod shows the model and the difference.

::: figure fig:gyr-nod {fig=m3-08-nod width=1}
The nod of the Earth's axis. (a) The offsets $X$ and $Y$ of the celestial pole in the IAU model, every 5 days from 2000 to 2018.6, with the steady growth of $X$ by the precession taken out, in seconds of arc. The solid line sums the main terms of the Sun and the Moon; the dashed ellipse is the term of 18.6 years alone, $\qty{9.2}{″}$ in $Y$ and $\qty{6.8}{″}$ in $X$. The pole goes round it clockwise, and the term of half a year adds the small loops. Dots mark 2000, 2005, 2010 and 2015. (b) The measured difference of the pole from the model, $\mathrm{d}X$ and $\mathrm{d}Y$ of the IERS from 2000 to 2026, in milliseconds of arc. It stays within 1.3 milliseconds of arc, about a five-thousandth of the ellipse.
:::

Since 2000 the measured pole has kept within 1.3 milliseconds of arc of the model, with a root mean square of 0.23 milliseconds of arc in $\mathrm{d}X$ and 0.19 milliseconds of arc in $\mathrm{d}Y$. A millisecond of arc is the width of a coin seen from 4000 kilometres. The difference that is left has a clear part. It is a circle of about 0.14 milliseconds of arc, gone round backward once in about 437 days. This is the free core nutation [@petit2010], a free wobble of the liquid core inside the mantle, as the Chandler wobble of @sec:rgd-free-top is a free wobble of the whole Earth. Its size changes with time and cannot be predicted, so the IAU model leaves it out, and the IERS measures it.

::: check chk:gyr-earth
1. Why does the Earth's axis go round against the spin, while a top on a table goes round with its spin?
2. The Sun is about 390 times as far away as the Moon, but the share of the Moon in the precession is only about twice that of the Sun. Why?
3. If the orbit of the Moon lay in the ecliptic, what would be left of the nod of 18.6 years?
:::
