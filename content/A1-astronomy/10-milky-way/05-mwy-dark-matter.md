---
title: Dark matter
---

A planet tells us the mass of the Sun from its year and the size of its orbit. In the same way, the Sun tells us the mass of the galaxy inside its orbit. The rotation curve of @sec:mwy-rotation gives the speed at every radius out to 25 kpc. So it weighs the galaxy in shells, from the centre outward. What do we find when we compare that mass with the stars and gas that we see?

## Weighing a galaxy

For a body on a circle, the pull of gravity supplies the acceleration $v^2/R$ toward the centre. M1 found the speed on such an orbit, $v_\mathrm{c} = \sqrt{GM/R}$ (@eq:circular-speed). Solve it for the mass:
$$ M(R) = \frac{v_\mathrm{c}^2 R}{G} . $$ {#eq:mwy-mass}
Here $M(R)$ is the mass inside the radius $R$. Newton showed that a round shell of mass pulls a body inside it with no net force. So the mass outside the orbit does not count, and only the mass inside it does.

The galaxy is not round, and a flat disk pulls a little more strongly than a ball of the same mass. For the disk of the Milky Way, @eq:mwy-mass is wrong by less than about a fifth. That is good enough to compare masses that differ by factors of two or more.

::: example ex:mwy-mass-sun (The mass inside the orbit of the Sun)
The Sun goes around at $v_0 = \qty{230}{km/s}$ at $R_0 = \qty{8.2}{kpc} = \qty{2.53e20}{m}$. Find the mass inside its orbit.

By @eq:mwy-mass,
$$ M = \frac{(\qty{2.30e5}{m/s})^2 \times \qty{2.53e20}{m}}{\qty{6.674e-11}{N.m^2/kg^2}} = \qty{2.0e41}{kg} = 1.0 \times 10^{11}\,M_\odot . $$
The mass inside the orbit of the Sun is about a hundred billion suns.
:::

All the stars of the galaxy, inside and outside the orbit of the Sun, add up to about $5 \times 10^{10}$ solar masses [@blandhawthorn2016]. Inside the orbit, then, the stars and the gas give perhaps half of the mass that the Sun feels. That gap is small enough to hide in the errors, but the gap farther out is not.

## A curve that stays flat

@fig:mwy-mass-curve(a) shows the rotation curve again, with the speed that a point mass would give. If all the mass sat at the centre, the speed would fall as $1/\sqrt{R}$ by @eq:circular-speed, but it does not. Panel (b) turns each point of the curve into the mass inside its radius by @eq:mwy-mass.

::: figure fig:mwy-mass-curve {fig=a1-10-mass-curve width=1}
(a) The rotation curve of the Milky Way, from the red giants of Gaia and APOGEE (black) [@eilers2019] and from the 21 cm line (grey) [@mccluregriffiths2016]. The dashed curve is the speed around a point mass that gives $\qty{230}{km/s}$ at the Sun (open circle). (b) The mass inside each radius, by @eq:mwy-mass. It grows nearly in proportion to $R$, to $2.3 \times 10^{11}\,M_\odot$ at $\qty{25}{kpc}$, 4.5 times the mass of all the stars (grey line). The outer points scatter, within their errors.
:::

If the speed stays the same at every radius, @eq:mwy-mass gives
$$ M(R) = \frac{v^2}{G}\,R \propto R . $$ {#eq:mwy-flat-mass}
The mass inside a flat curve grows in proportion to the radius, so twice the radius holds twice the mass. Yet the light of the disk falls off fast, by a factor $e$ every $\qty{2.6}{kpc}$ [@blandhawthorn2016], and at $\qty{25}{kpc}$ almost no stars are left. The mass goes on growing where the light has ended.

::: example ex:mwy-mass-50 (The mass inside 50 kpc)
Suppose the rotation curve stays flat at $\qty{230}{km/s}$ out to $\qty{50}{kpc}$. Find the mass inside that radius, and compare it with the stars.

By @eq:mwy-flat-mass the mass grows in proportion to $R$, so it is $50/8.2 = 6.1$ times the mass inside the orbit of the Sun:
$$ M = 6.1 \times 1.0 \times 10^{11}\,M_\odot = 6.1 \times 10^{11}\,M_\odot . $$
That is twelve times the mass of all the stars. The curve falls a little, to about $\qty{200}{km/s}$ at $\qty{25}{kpc}$, so the true mass is somewhat less. But it is still many times the mass of the stars.
:::

The Milky Way is weighed in a third way, by the orbits of the small galaxies and globular clusters that circle it far out. These give about $1.3 \times 10^{12}$ solar masses for the whole galaxy [@blandhawthorn2016]. That is 26 times the mass of its stars.

## Other galaxies

Other spiral galaxies show the same, and they are easier to measure, since we see them from outside. In 1970 Vera Rubin and Kent Ford measured the speeds of 67 clouds of glowing gas in the Andromeda galaxy, M31. The speed reached $\qty{270}{km/s}$ and did not fall at the outer edge of their data [@rubin1970]. Five years later Morton Roberts and Robert Whitehurst followed its hydrogen gas with the 21 cm line. They found that the speed stayed nearly the same from 20 to $\qty{30}{kpc}$, beyond most of the light [@roberts1975]. In 1980 Rubin, Ford and Norbert Thonnard measured 21 more spirals, and none of their curves fell at large radius [@rubin1980].

The SPARC survey collects such curves for 175 galaxies, with the infrared light of their stars from the Spitzer telescope [@lelli2016]. @fig:mwy-sparc shows seven of them. The large and the small, they all rise near the centre and then stay flat.

::: figure fig:mwy-sparc {fig=a1-10-sparc width=1}
The rotation curves of seven galaxies from SPARC, from the small DDO 154 to the giant UGC 2885 [@lelli2016]. Each rises near the centre and then stays nearly flat, out past most of the light. NGC 3198, in colour, is the galaxy of @fig:mwy-ngc3198.
:::

SPARC also gives, for each radius, the speed that the stars and the gas would give on their own. The gas is measured by its 21 cm line. The stars are weighed from their light, with about half a solar mass for each solar luminosity in the infrared [@lelli2016]. The two add in squares, since by @eq:mwy-mass the square of the speed grows with the mass:
$$ v_\mathrm{bar}^2 = v_\mathrm{gas}^2 + v_\mathrm{stars}^2 . $$
Here "bar" stands for baryons, the protons and neutrons of ordinary matter. @fig:mwy-ngc3198 shows the result for the galaxy NGC 3198.

::: figure fig:mwy-ngc3198 {fig=a1-10-ngc3198 width=1 interactive=mwy-halo}
The galaxy NGC 3198 [@lelli2016]. The black dots are the measured speeds. The curves give the speed that the stars, the gas and the two together would give, and the coloured dots the speed that a dark halo must add. At the last point, $\qty{44}{kpc}$ out, the gas and the stars give $\qty{65}{km/s}$ of the $\qty{149}{km/s}$. In the moving figure you set the speed and the core of the halo, and fit the measured points yourself.
:::

At $\qty{10}{kpc}$ the stars and gas of NGC 3198 give $\qty{94}{km/s}$ of the measured $\qty{152}{km/s}$. At its last point, $\qty{44}{kpc}$ from the centre, they give $\qty{65}{km/s}$ of $\qty{149}{km/s}$. By @eq:mwy-mass the mass goes as $v^2$, so the ordinary matter is $(65/149)^2 = 0.19$ of the mass there. In all seven galaxies the ratio $v_\mathrm{bar}/v$ at the last point lies between 0.36 and 0.57 [@lelli2016]. So ordinary matter gives from an eighth to a third of the mass.

## Mass that does not shine

The missing mass is called **dark matter**: matter that pulls but sends out no light that we can detect. Kapteyn already used the name in 1922, for mass that the star counts miss [@kapteyn1922]. In 1933 Fritz Zwicky found a far larger amount. The galaxies of the Coma cluster move fast. To hold them, the cluster needs at least 400 times the mass of its light [@zwicky1933]. The rotation curves made the case galaxy by galaxy. Each spiral sits inside a round dark halo that reaches far beyond its stars.

The flat curve also gives the density of the halo near the Sun. Take a round halo that makes the curve flat by itself. By @eq:mwy-flat-mass a shell of radius $r$ and thickness $\mathrm{d}r$ holds the mass $\mathrm{d}M = (v^2/G)\,\mathrm{d}r$. Its volume is $4\pi r^2\,\mathrm{d}r$, so the density is
$$ \rho(r) = \frac{v^2}{4\pi G r^2} . $$ {#eq:mwy-halo-density}

::: example ex:mwy-halo-density (Dark matter near the Sun)
Find the density of the halo at $r = R_0$, for $v = \qty{230}{km/s}$.

By @eq:mwy-halo-density,
$$ \rho = \frac{(\qty{2.30e5}{m/s})^2}{4\pi \times \qty{6.674e-11}{N.m^2/kg^2} \times (\qty{2.53e20}{m})^2} = \qty{9.9e-22}{kg/m^3} . $$
In astronomers' units that is $0.015$ solar masses in each cubic parsec. It is the mass of about one proton in every two cubic centimetres. The stars and gas also give part of the speed, so the true density is somewhat lower.
:::

@fig:mwy-halo-density compares the halo with the disk. Near the Sun the stars of the disk are denser, but only in a thin layer. The halo fills a sphere, and its density falls only as $1/r^2$. So far out it outweighs the disk, and over the whole galaxy it holds most of the mass.

::: figure fig:mwy-halo-density {fig=a1-10-halo-density width=0.8}
On log scales, the density of a halo that keeps the curve flat at $\qty{230}{km/s}$, by @eq:mwy-halo-density, and a model of the stars in the plane of the disk. Near the Sun the stars are the denser, but they lie in a thin layer. The disk falls off fast, and beyond about $\qty{13}{kpc}$ the halo is the denser.
:::

What the dark matter is, nobody yet knows. It is not dust or gas, which would glow in the infrared, in radio or in X-rays. Its pull is all we measure, and its nature is one of the open questions of physics.

::: check chk:mwy-dark-matter
1. Why does the mass outside the orbit of the Sun not change its speed?
2. Find the mass inside $\qty{16.4}{kpc}$ for a flat curve at $\qty{230}{km/s}$, from the answer of @ex:mwy-mass-sun.
3. A galaxy has $v = \qty{200}{km/s}$ at its last point, and its stars and gas give $\qty{100}{km/s}$ there. What share of the mass inside that radius is ordinary matter?
4. By @eq:mwy-halo-density, how much denser is the halo at $\qty{4.1}{kpc}$ than at $\qty{8.2}{kpc}$?
:::
