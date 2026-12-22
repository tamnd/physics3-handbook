---
title: Weighing the Sun and the planets
---

An orbit is a balance. Its size and its period give the mass that holds the orbiting body in it, through the third law with masses, @eq:kepler-third-law. M1 uses it to weigh the Sun with the Earth and Jupiter with its moons, in kilograms (M1, @sec:weighing). This section asks what an astronomer needs for that, and the answer comes in two steps. Angles and times give the masses of the planets as fractions of the mass of the Sun. Only the astronomical unit in metres and the constant $G$ turn the fractions into kilograms.

## Masses in units of the Sun

A moon can weigh its planet against the Sun, through @eq:kepler-third-law applied twice. The planet goes around the Sun with $a_\mathrm{p}$ and $T_\mathrm{p}$, and the moon goes around the planet with $a$ and $T$.

::: derivation der:kep-mass-ratio (The mass of a planet from its moon)
Take the moon much lighter than the planet, and the planet much lighter than the Sun. Then @eq:kepler-third-law gives $GM_\odot = 4\pi^2a_\mathrm{p}^3/T_\mathrm{p}^2$ for the planet and $GM = 4\pi^2a^3/T^2$ for the moon. Divide the second by the first, and the constants $G$ and $4\pi^2$ cancel:
$$ \frac{M}{M_\odot} = \left(\frac{a}{a_\mathrm{p}}\right)^3 \left(\frac{T_\mathrm{p}}{T}\right)^2 . $$ {#eq:kep-mass-ratio}
The Earth itself has $a_\mathrm{p} = \qty{1}{au}$ and $T_\mathrm{p} = \qty{1}{yr}$. So with $a$ in astronomical units and $T$ in years, the planet drops out of @eq:kep-mass-ratio. Then $M/M_\odot = a^3/T^2$ with only the numbers of the moon, as in M1, @ex:binary-masses.
:::

Every factor in @eq:kep-mass-ratio comes from a telescope and a clock. The period of the moon is timed. The ratio $a/a_\mathrm{p}$ is the greatest angle between the moon and its planet as it would be seen from the Sun. From the Earth the angle is corrected with the distances in astronomical units, which Copernicus and Kepler already had. No length in metres enters.

::: example ex:kep-jupiter-ratio (Jupiter weighed against the Sun)
Callisto, the outer large moon of Jupiter, goes around it with $a = \qty{1.8827e6}{km}$ in $T = \qty{16.689}{d}$ (M1, @sec:weighing). In astronomical units and years these are $a = \qty{0.012585}{au}$ and $T = \qty{0.045691}{yr}$. Seen from the Sun, $a$ spans $\qty{499}{″}$. Find the mass of Jupiter as a fraction of the mass of the Sun.

By @eq:kep-mass-ratio with $a$ in au and $T$ in years,
$$ \frac{M_\mathrm{J}}{M_\odot} = \frac{0.012585^3}{0.045691^2} = 9.548 \times 10^{-4} = \frac{1}{1047} . $$
Jupiter is a thousandth of the Sun. The spacecraft that flew past Jupiter give $1/1047.6$ for the planet without its moons [@jplplanphys2026]. Callisto also weighs the three moons inside its orbit, which add 2 parts in ten thousand (M1, @fig:jupiter-moons).
:::

Newton made this calculation in the Principia, from the elongations of the moons measured by James Pound and others [@newton1999]. The third edition of 1726 gives Jupiter, Saturn and the Earth as $1/1067$, $1/3021$ and $1/169\,282$ of the mass of the Sun (@fig:kep-masses). Jupiter is 2 percent off and Saturn 16 percent, from the small angles. The Earth is the odd one: Newton's Earth has twice the true mass, which is $1/332\,946$ of the Sun.

## The Earth needs the astronomical unit

Why is the Earth the odd one? For the Earth the moon is our Moon, and the ratio $a/a_\mathrm{p}$ is the distance of the Moon in astronomical units. The distance of the Moon was known well from its parallax: 60.3 radii of the Earth. By @eq:kep-solar-parallax, the radius of the Earth in astronomical units is the solar parallax. So $a/a_\mathrm{p} = 60.3\,\pi_\odot$, and by @eq:kep-mass-ratio the mass of the Earth goes as the cube of the solar parallax. Newton saw this and took the parallax as $\qty{10.5}{″}$. If it is larger or smaller, he wrote, the mass of the Earth must be changed as the cube of the ratio [@newton1999]. The true parallax is $\qty{8.794}{″}$. The cube of $10.5/8.794$ is 1.7, so the parallax made his Earth 1.7 times too heavy. It was the largest error in his table of masses, and the transits of Venus of the next century were needed to remove it.

::: figure fig:kep-masses {fig=a1-03-masses width=1}
Masses as fractions of the mass of the Sun, on a logarithmic scale. Newton's values of 1726 are open circles [@newton1999], and the values of today are dots [@jplplanphys2026; @jplsatphys2026; @prsa2016]. The value for Pluto includes Charon. Newton had no value for Pluto.
:::

## From fractions to kilograms

To put the masses in kilograms, solve @eq:kepler-third-law for the masses, with $a$ in metres:
$$ M + m = \frac{4\pi^2a^3}{GT^2} . $$ {#eq:kep-mass}
Two numbers enter that the angles do not give: the astronomical unit in metres, from the previous section, and $G = \qty{6.674e-11}{N.m^2/kg^2}$ from the laboratory [@mohr2025]. The Earth, with $a = \qty{1.496e11}{m}$ and $T = \qty{3.156e7}{s}$, gives $M_\odot = \qty{1.988e30}{kg}$. The fractions then give every planet. Jupiter has $\qty{1.898e27}{kg}$, 318 times the mass of the Earth.

The orbits fix only the products $GM$, and these are known far better than the masses. The product $GM_\odot = \qty{1.3271244e20}{m^3/s^2}$ [@prsa2016] is fixed to about one part in $10^{10}$ by the tracking of spacecraft. The constant $G$ is known to 2 parts in $10^5$ only. Every mass in the Solar System in kilograms is therefore uncertain by 2 parts in $10^5$ (M1, @sec:weighing). For this reason the ephemerides of JPL Horizons list $GM$ for each body, not $M$.

::: example ex:kep-pluto-mass (Pluto weighed by Charon)
Charon goes around Pluto with $a = \qty{19600}{km}$ in $T = \qty{6.387}{d}$ [@jplsatelem2026]. Find the mass of Pluto and Charon together, in kilograms and as a fraction of the mass of the Sun.

With $a = \qty{1.960e7}{m}$ and $T = \qty{5.518e5}{s}$, @eq:kep-mass gives
$$ M + m = \frac{4\pi^2 \times (\qty{1.960e7}{m})^3}{\qty{6.674e-11}{N.m^2/kg^2} \times (\qty{5.518e5}{s})^2} = \qty{1.46e22}{kg} . $$
That is $7.34 \times 10^{-9}$ of the mass of the Sun, 0.0024 of the mass of the Earth, and a fifth of the mass of the Moon.
:::

Before 1978 the mass of Pluto could only be guessed, from its brightness and from its supposed pull on Uranus and Neptune. The guesses ranged from several masses of the Earth down to a small part of one. In 1978 James Christy found Charon as a bump on the image of Pluto in photographs taken at the US Naval Observatory [@christy1978]. The orbit of Charon weighed the pair at once, and Pluto turned out lighter than the Moon. Charon is not light against Pluto: its mass is 12 percent of Pluto's [@jplsatphys2026]. The two go around a barycentre between them, outside Pluto (M1, @chk:orbit-third-law). For such a pair @eq:kep-mass gives only the sum, and the split needs the motion of each body about the barycentre.

Mercury and Venus have no moons, so how were they weighed? They were weighed by their small pulls on the other planets and on comets. Their masses stayed uncertain until spacecraft passed them: Mariner 2 passed Venus in 1962 and Mariner 10 passed Mercury in 1974.

::: check chk:kep-weighing
1. A moon goes around its planet at $a = \qty{0.02}{au}$ in $T = \qty{0.05}{yr}$. What fraction of the mass of the Sun is the planet?
2. Why can the third law weigh the Sun with the Earth, but not the Earth with the Sun?
3. Newton's solar parallax was 19 percent too large. Why did this make his Earth too heavy against the Sun, and not his Jupiter?
4. Why is $GM_\odot$ known to about 10 digits and $M_\odot$ to 5 only?
:::
