---
title: Orbits that turn
---

No real orbit is a pure Kepler ellipse. The Earth is not a sphere, the planets pull on each other, and gravity itself is not exactly an inverse square. Each of these adds a small force to the main pull, and by Bertrand's theorem the orbit then no longer closes. The ellipse stays nearly the same, but it turns slowly in its plane, and its near point moves round the centre. This section finds the rate of that turn, and uses it on a satellite and on Mercury.

## A small extra force

Let the potential energy be the Kepler term plus a small term that falls off as $1/r^3$:

$$ U = -\frac{\kappa}{r} - \frac{\beta}{r^3} , $$ {#eq:orb-extra}

with $\beta$ small. For $\beta > 0$ the extra force pulls inward, and the total pull falls off faster than $1/r^2$. In the orbit equation @eq:orb-binet, $\mathrm{d}U/\mathrm{d}u = -\kappa - 3\beta u^2$, so

$$ u'' + u = \frac1p + \frac{3\mu\beta}{\ell^2}\,u^2 , \qquad p = \frac{\ell^2}{\mu\kappa} . $$ {#eq:orb-extra-binet}

Without the last term the orbit is the ellipse @eq:orb-kepler, $u$ swinging about $1/p$. Write $u = 1/p + w$ and keep the first power of the small quantities $\beta$ and $w$ in the last term: $u^2 \approx 1/p^2 + 2w/p$. Then

$$ w'' + \left(1 - \frac{6\mu\beta}{\ell^2p}\right)w = \text{constant} . $$

The swing of $w$ has the angular frequency $\nu = \sqrt{1 - 6\mu\beta/(\ell^2p)} \approx 1 - 3\beta/(\kappa p^2)$ in $\phi$, using $\ell^2 = \mu\kappa p$. So the near points come back after the angle $2\pi/\nu$, a little more than a full turn. In each orbit the near point moves forward by

$$ \Delta\varpi = \frac{2\pi}{\nu} - 2\pi = \frac{6\pi\beta}{\kappa p^2} = \frac{6\pi\beta}{\kappa a^2(1 - e^2)^2} . $$ {#eq:orb-turn}

The term left out, $w^2$, adds swings at twice the frequency, but no steady turn at the first power of $\beta$, so @eq:orb-turn holds for any eccentricity. For a nearly circular orbit it agrees with @eq:orb-psi-circle: @exr:orb-extra-circle checks it.

The sign is worth remembering. An extra pull that grows faster towards the centre makes the total force fall off faster than $1/r^2$, as for $n < -2$ in @fig:orb-apsidal. Then $\psi > 180^\circ$ and the near point moves forward, in the direction of the motion. An extra pull that grows outward makes it fall off more slowly, and the near point moves back.

The moving version of @fig:orb-rosettes follows the orbit of @eq:orb-extra-binet step by step, in units with $\ell = \mu = \kappa = 1$, so that $p = 1$. You set $\beta$ and the eccentricity, and it marks the near points of eight orbits. At $\beta = 0.01$ and $e = 0.3$ the near point moves $11.70^\circ$ in each orbit, against $10.80^\circ$ from @eq:orb-turn. The gap is of the second order in $\beta$, which @eq:orb-turn leaves out. A negative $\beta$ turns the near point back.

## A satellite over the equator

The Earth bulges at the equator, and the bulge adds to the pull on a satellite. Over the equator the potential energy of a satellite of mass $m$ is, to the first order in the flattening,

$$ U = -\frac{GM_\mathrm{E}m}{r} - \frac{GM_\mathrm{E}m\,J_2R_\mathrm{E}^2}{2r^3} , $$ {#eq:orb-j2-potential}

with $R_\mathrm{E}$ the equatorial radius and $J_2 = 1.08263\times10^{-3}$ a number that measures the flattening [@moritz2000]. The extra term has the form of @eq:orb-extra, with $\kappa = GM_\mathrm{E}m$ and $\beta = GM_\mathrm{E}m\,J_2R_\mathrm{E}^2/2$. So the near point moves forward by

$$ \Delta\varpi = 3\pi J_2\left(\frac{R_\mathrm{E}}{p}\right)^2 $$ {#eq:orb-j2}

in each orbit. The mass of the satellite drops out.

::: example ex:orb-j2 (The turn of a satellite orbit)
*Problem.* A satellite goes round over the equator between \qty{6900}{km} and \qty{7100}{km} from the centre of the Earth. Find how far its near point moves in each orbit and in a day, with $GM_\mathrm{E} = \const{GM_E}$ and $R_\mathrm{E} = \const{R_E}$.

*Solution.* The orbit has $a = \qty{7000}{km}$ and $e = 200/14\,000 = 0.01429$, so $p = a(1 - e^2) = \qty{6998.6}{km}$. Then

$$ \Delta\varpi = 3\pi\,(1.08263\times10^{-3})\left(\frac{6378.1}{6998.6}\right)^2 = \qty{8.47e-3}{rad} = 0.486^\circ $$

in each orbit. The period is $2\pi\sqrt{a^3/GM_\mathrm{E}} = \qty{5829}{s}$, so the satellite goes round 14.82 times a day, and its near point moves forward by $7.2^\circ$ a day. In 50 days it goes once round the Earth.

*Check.* @fig:orb-j2 follows the orbit with the force of @eq:orb-j2-potential, step by step, from the orbit equation. The near points lie on a line of slope $7.23^\circ$ a day. The rest, $0.4$ percent, comes from the terms of the second order in $J_2$ and $e$ that @eq:orb-turn leaves out. For a satellite whose orbit is tilted to the equator the plane of the orbit turns too, and both rates depend on the tilt.
:::

::: figure fig:orb-j2 {fig=m3-05-j2 width=0.65}
The direction $\varpi$ of the near point of the satellite of @ex:orb-j2 over one day. The dots are the near points of an orbit computed with the flattening of the Earth; the line is @eq:orb-j2, $7.2^\circ$ a day.
:::

## Mercury's perihelion

The perihelion of Mercury, its near point to the Sun, moves forward by about 5600 arcseconds a century as seen from the Earth (@sec:mercury). Most of this is not a motion of the orbit at all. The axis of the Earth turns slowly, and the directions of the sky are measured from it. This general precession of the equinoxes moves every direction by 5025.6 arcseconds a century. The rest, about 574 arcseconds a century, is a true turn of the orbit.

Clemence added up the parts in 1947 [@clemence1947]. @fig:orb-mercury shows them, from the data set `mercury-perihelion` [@berche2024]. The pull of the planets gives 531.5 arcseconds a century, most of it from Venus, Jupiter and the Earth. The flattening of the Sun gives almost nothing. The observed turn is 5599.74 arcseconds a century, and the sum of the parts is 5557.18, so 42.56 arcseconds a century, with an uncertainty of 0.94, are left. (The parts of the table add to 5557.15; the data set notes the difference, which is far less than the uncertainty.)

::: figure fig:orb-mercury {fig=m3-05-mercury width=0.9}
The parts of the turn of Mercury's perihelion in arcseconds a century, as Clemence split them [@clemence1947; @berche2024]. The rest that the planets leave is 42.56 with an uncertainty of 0.94; the dashed line is the value of general relativity, 42.98. The general precession of the equinoxes, 5025.6 arcseconds a century, is not drawn.
:::

## The planets as rings

Now the question of @fig:orb-predict: why do the other planets move the perihelion forward? Over many orbits the pull of a planet averages out to the pull of a ring: its mass spread round its orbit. Inside a ring of mass $m_\mathrm{p}$ and radius $a_\mathrm{p}$, in its plane, the pull of the near side wins, so the ring pulls outward. To the first order in $r/a_\mathrm{p}$ the outward force is $Gm_\mathrm{p}\mu r/(2a_\mathrm{p}^3)$, a weak spring that pulls out. Its potential energy is $\delta U = -Gm_\mathrm{p}\mu r^2/(4a_\mathrm{p}^3)$. The total pull towards the Sun then falls off faster than $1/r^2$, and the near point moves forward, in the direction of the motion. That is the answer to the question. @exr:orb-ring finds the rate from @eq:orb-ratio:

$$ \Delta\varpi = \frac{3\pi}{2}\,\frac{m_\mathrm{p}}{M_\odot}\left(\frac{a}{a_\mathrm{p}}\right)^3 $$ {#eq:orb-ring}

in each orbit of Mercury, for a nearly circular orbit of radius $a$. With $a = \qty{0.3871}{au}$, 415.2 orbits a century, and Jupiter's $m_\mathrm{p}/M_\odot = 1/1047.35$ at $a_\mathrm{p} = \qty{5.203}{au}$, this gives 158.7 arcseconds a century; Clemence has 153.6.

The leading term is good for planets far from Mercury and poor for planets near it. For Venus, at $a/a_\mathrm{p} = 0.535$, it gives 151 arcseconds a century, about half of Clemence's 278. @fig:orb-ring compares it with the pull of the whole ring, computed by following Mercury for a few orbits. The whole ring gives 293 for Venus and 157 for Jupiter, within seven percent of Clemence for each planet. The rest of the difference comes from the ellipses and the tilts of the real orbits, which the rings leave out.

::: figure fig:orb-ring {fig=m3-05-ring width=0.8}
The turn of Mercury's perihelion from each planet, in arcseconds a century. Each planet is a ring of its mass round its orbit. In each group the top bar is the leading term @eq:orb-ring, the middle bar the whole ring, computed, and the bottom bar Clemence's value [@clemence1947]. The leading term fails for Venus, which is close to Mercury.
:::

## The rest

The 43 arcseconds a century that the planets leave were the first sign that Newton's law of gravity is not exact. In 1915 Einstein found that general relativity adds a small term to the orbit equation of a planet. It has the form of @eq:orb-extra-binet, with $3\mu\beta/\ell^2$ replaced by $3GM_\odot/c^2$. R2 derives it. By @eq:orb-turn the extra turn in each orbit is

$$ \Delta\varpi = \frac{6\pi GM_\odot}{c^2a(1 - e^2)} . $$ {#eq:orb-gr}

For Mercury, with $a = \qty{0.38710}{au}$ and $e = 0.20564$, this is \qty{5.02e-7}{rad} in each orbit, or 42.98 arcseconds a century. It agrees with the rest of Clemence's table, 42.56 with an uncertainty of 0.94, and with later radar ranging to a few parts in a thousand [@nobili1986; @will2014].

The perihelion of Mercury does not move only because of general relativity. More than nine tenths of its true turn comes from the pull of the other planets, by Newton's law. General relativity is the small rest, and it took a careful count of all the rest to find it.

::: check chk:orb-precession
1. An extra force pushes outward, $\beta < 0$ in @eq:orb-extra. Which way does the near point move?
2. The satellite of @ex:orb-j2 is raised to a circular orbit of radius \qty{14000}{km}. By what factor does $\Delta\varpi$ in each orbit change? By what factor does the turn in a day change?
3. Use @eq:orb-gr to find the turn of the Earth's perihelion from general relativity, in arcseconds a century, with $a = \qty{1}{au}$, $e = 0.0167$.
4. Why does the general precession of the equinoxes move the perihelion of every planet by the same amount?
:::
