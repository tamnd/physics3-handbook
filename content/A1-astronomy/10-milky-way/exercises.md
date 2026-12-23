---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $R_0 = \qty{8.2}{kpc}$ and $v_0 = \qty{230}{km/s}$ for the Sun, $R_V = 3.1$, $M_V = +0.6$ for the RR Lyrae stars, $\qty{1}{pc} = \qty{3.086e16}{m} = \qty{206265}{au}$, $\qty{1}{au} = \const{au}$, $M_\odot = \qty{1.988e30}{kg}$ and $\qty{1}{yr} = \qty{3.156e7}{s}$, unless the problem gives other values. At a distance of $d$ parsecs, an angle of 1 arcsecond spans $d$ astronomical units.

## The band of light

::: exercise exr:mwy-gauge-depth (How far Herschel looked) {level=1 kind=computation}
The field of Herschel's reflector was a circle 15 arcminutes across. Take a model in which the stars that he could see fill space evenly, at $n = 0.1$ stars in each cubic parsec. (a) Find the solid angle of the field in steradians. (b) By @eq:mwy-star-count, how far does the layer reach in a field of 1 star, of 8 stars and of 588 stars? (c) Through the dust of the plane, we see about $\qty{1}{kpc}$ in visible light. Compare this with your answer for the richest field.
:::

::: exercise exr:mwy-kapteyn-scale (The scales of Kapteyn's disk) {level=2 kind=computation}
In the model of Kapteyn, the density of stars falls to a hundredth of the density near the Sun at $\qty{8.5}{kpc}$ along the plane and at $\qty{1.7}{kpc}$ toward the poles [@kapteyn1922]. (a) Suppose that the density falls as $e^{-r/h}$ in each direction. Find the length $h$ along the plane and toward the poles. (b) Compare them with the disk of today, whose stars thin out by a factor of $e$ every $\qty{2.6}{kpc}$ along the plane and mostly lie within $\qty{300}{pc}$ of it. (c) Toward the poles the dust takes little light. Which of Kapteyn's two lengths do you expect to be closer to the truth, and why?
:::

## Dust

::: exercise exr:mwy-b68 (A cloud that hides the stars) {level=2 kind=estimation}
The dark cloud Barnard 68 has a radius of about $\qty{12500}{au}$. It lies $\qty{125}{pc}$ away and holds about 2 solar masses [@eso2001b68]. (a) How large does it look on the sky, in arcseconds and arcminutes? Compare this with @fig:mwy-barnard68. (b) Treat it as a uniform sphere. Find its mean density in $\mathrm{kg/m^3}$. (c) Most of the mass is molecular hydrogen, with $\qty{3.35e-27}{kg}$ per molecule. How many molecules does each cubic metre hold? Compare this with the air at the ground, about $\qty{2.5e25}{m^{-3}}$. (d) Air far denser than this lets starlight through. What in the cloud hides the stars, and why does its size matter?
:::

::: exercise exr:mwy-extinction-inverse (Taking the dust away) {level=2 kind=computation}
A star in the plane of the galaxy seems to lie at $d' = \qty{4.0}{kpc}$, when its distance is found from @eq:mwy-modulus-extinction with the dust term left out. The dust takes $1.0\ \mathrm{mag/kpc}$ along this line of sight. (a) Show that the true distance $d$ in kiloparsecs obeys $d \times 10^{d/5} = 4.0$. (b) Find $d$ by trying values. (c) How many magnitudes does the dust take?
:::

::: exercise exr:mwy-reddening (A reddened B star) {level=2 kind=computation}
The spectrum of a star in the plane shows a type with $M_V = -4.0$ and $(B-V)_0 = -0.30$. We see $V = 12.0$ and $B - V = +0.70$. (a) Find $E(B-V)$ and $A_V$ by @eq:mwy-colour-excess and @eq:mwy-rv. (b) Find the distance with the dust, and the distance that you would find without it. (c) In the $K$ band the dust takes about a ninth of $A_V$. By what factor would the $K$ band distance be wrong if you left out the dust there?
:::

::: exercise exr:mwy-trumpler-sizes (Trumpler's test) {level=2 kind=data}
@fig:mwy-exr-trumpler shows 40 model clusters, all about $\qty{4}{pc}$ across. For each, the distance $d'$ comes from the distance modulus with the dust left out, and the diameter $D' = \theta d'$ from that distance and the angle $\theta$. (a) Read $D'$ near $d' = \qty{4}{kpc}$. (b) The angle does not change with the dust. Show that $d'/d = D'/D$, and find the true distance $d$ of a cluster with $d' = \qty{4}{kpc}$. (c) Find $A_V$ for that cluster, and the extinction in magnitudes per kiloparsec. (d) Trumpler saw the same rise in his clusters. Why can it not be a true property of the clusters?
:::

::: figure fig:mwy-exr-trumpler {fig=a1-10-exr-trumpler width=0.8}
Trumpler's test with 40 model clusters, each about $\qty{4}{pc}$ across, behind a uniform layer of dust. The diameter $D'$ comes from the angle and the distance $d'$ found with the dust left out (@exr:mwy-trumpler-sizes).
:::

## Where is the centre?

::: exercise exr:mwy-rr-lyrae (A cluster behind the dust) {level=2 kind=computation}
A globular cluster lies in the direction of the centre of the galaxy, $5°$ from the plane. Its RR Lyrae stars have a mean magnitude $V = 17.1$, and its colour excess is $E(B-V) = 0.50$. (a) Find $A_V$ and the distance of the cluster. (b) Find the distance that Shapley would have found without a dust term. (c) Is the cluster nearer to the Sun or to the centre?
:::

## The galaxy turns

::: exercise exr:mwy-hi-edges (Three points of the rotation curve) {level=2 kind=data}
@fig:mwy-exr-hi shows model spectra of the 21 cm line toward three galactic longitudes in the first quadrant. (a) Read the highest velocity $v_\mathrm{t}$ of each spectrum, where the line drops to half of its last peak. (b) Find the radius of each tangent point. (c) Find $v_\mathrm{c}$ at each radius by @eq:mwy-tangent. Does the curve rise, fall or stay flat between them?
:::

::: figure fig:mwy-exr-hi {fig=a1-10-exr-hi width=0.8}
Model spectra of the 21 cm line toward $l = \qty{20}{°}$, $\qty{45}{°}$ and $\qty{60}{°}$, from gas that fills the disk evenly and turns on a model rotation curve. The intensity is in arbitrary units (@exr:mwy-hi-edges).
:::

::: exercise exr:mwy-sgr-motion (The drift of Sgr A*) {level=2 kind=data}
@fig:mwy-exr-sgr-motion shows simulated positions of Sgr A* against far quasars over 18 years, along the plane of the galaxy ($\Delta l$) and across it ($\Delta b$). (a) Find the slope of each set of points in milliarcseconds a year. (b) At $\qty{8.15}{kpc}$, turn each slope into a speed by @eq:dst-tangential. (c) The Sun moves out of the plane at about $\qty{7.3}{km/s}$ [@schoenrich2010]. What does your answer to (b) say about the motion of Sgr A* itself across the plane?
:::

::: figure fig:mwy-exr-sgr-motion {fig=a1-10-exr-sgr-motion width=0.8}
Simulated positions of Sgr A* against far quasars, made with the drift that Reid and Brunthaler measured [@reid2020], with errors of the size of real measures. Top: along the plane. Bottom: across it, on a scale 20 times finer (@exr:mwy-sgr-motion).
:::

::: exercise exr:mwy-solid-wheel (A galaxy that turns like a wheel) {level=3 kind=derivation}
Suppose that the disk turned like a solid wheel, with $v_\mathrm{c}(R) = \Omega R$ for one angular speed $\Omega$. (a) Show from @eq:mwy-radial-velocity that the gas has $v_\mathrm{r} = 0$ along every line of sight. (b) Explain this without the formula: how do the distances between the clouds change in a wheel? (c) What would the 21 cm spectrum look like toward any longitude? What would @eq:mwy-tangent give, and what could the line no longer tell us?
:::

## Dark matter

::: exercise exr:mwy-disk-halo (A disk needs a halo) {level=2 kind=data}
@fig:mwy-exr-halo shows the speed that the stars of the disk would give on their own, for a model disk of $5 \times 10^{10}\,M_\odot$ with the scale length $\qty{2.6}{kpc}$, beside the measured curve. (a) Read off the largest speed of the disk on its own, and the radius where it peaks. (b) At $\qty{20}{kpc}$, read the speed of the disk and the measured speed. (c) Speeds from separate masses add in squares, as in @fig:mwy-ngc3198. Find the speed that a halo must add at $\qty{20}{kpc}$. (d) Find the mass of the halo inside $\qty{20}{kpc}$ by @eq:mwy-mass, and compare it with the mass of the disk.
:::

::: figure fig:mwy-exr-halo {fig=a1-10-exr-halo width=0.8}
The measured rotation curve of the Milky Way (dots) [@eilers2019], and the speed that a disk of $5 \times 10^{10}\,M_\odot$ of stars with the scale length $\qty{2.6}{kpc}$ would give on its own (curve). For @exr:mwy-disk-halo.
:::

::: exercise exr:mwy-mass-radii (The mass in shells) {level=1 kind=computation}
The rotation curve of Gaia and APOGEE gives $\qty{217}{km/s}$ at $\qty{15.2}{kpc}$ and $\qty{200}{km/s}$ at $\qty{20.3}{kpc}$ [@eilers2019]. (a) Find the mass inside each radius by @eq:mwy-mass. (b) With the answer of @ex:mwy-mass-sun, find the mass in the shell from 8.2 to $\qty{15.2}{kpc}$ and in the shell from 15.2 to $\qty{20.3}{kpc}$. (c) Few stars lie beyond $\qty{15}{kpc}$. What does the mass of the outer shell tell you?
:::

::: exercise exr:mwy-ddo154 (A small galaxy) {level=2 kind=data}
@fig:mwy-exr-ddo154 shows the rotation curve of the small galaxy DDO 154, with the speed that its gas and stars would give on their own [@lelli2016]. (a) Read off both speeds at the last point, $\qty{5.9}{kpc}$ from the centre. (b) Find the mass inside that radius from each speed, by @eq:mwy-mass. (c) What share of the mass is ordinary matter? Compare it with NGC 3198. (d) Which gives more of the speed in DDO 154, the gas or the stars?
:::

::: figure fig:mwy-exr-ddo154 {fig=a1-10-exr-ddo154 width=0.8}
The rotation curve of the small galaxy DDO 154 (dots) and the speed that its gas and stars give together (curve) [@lelli2016]. The grid helps to read the speeds. For @exr:mwy-ddo154.
:::

::: exercise exr:mwy-halo-edge (Where does the halo end?) {level=2 kind=estimation}
Suppose the rotation curve stays flat at $\qty{200}{km/s}$ out to the radius $r_\mathrm{h}$ where the halo ends. (a) Find the mass inside $r_\mathrm{h}$ for $r_\mathrm{h} = \qty{200}{kpc}$. (b) The whole galaxy has about $1.3 \times 10^{12}\,M_\odot$ [@blandhawthorn2016]. How far would the flat curve have to reach to hold that mass? (c) Beyond the halo, how would the speed fall with the radius?
:::

::: exercise exr:mwy-density-curve (From density to curve) {level=3 kind=derivation}
A round halo has the density $\rho(r) = \rho_0 (r_0/r)^n$, with $\rho_0$ and $r_0$ constants. (a) Find the mass $M(r)$ inside the radius $r$, for $n < 3$. (b) Find the circular speed by @eq:circular-speed, and show that $v \propto r^{1-n/2}$. (c) Which $n$ gives a flat curve, and which gives the speed of a solid wheel? (d) What does $n = 3$ do to the mass, and why can a halo not keep that density at all radii?
:::

## The centre of the galaxy

::: exercise exr:mwy-s38 (A second star weighs Sgr A*) {level=2 kind=data}
@fig:mwy-exr-s38 shows the orbit of the star S38 on the sky, with its period and semi-major axis [@gillessen2017]. (a) Turn the semi-major axis into astronomical units at $\qty{8.3}{kpc}$. (b) Find the mass of Sgr A* by @eq:mwy-kepler-solar. (c) Compare it with the mass from S2 in @ex:mwy-sgr-mass. Why does the agreement matter?
:::

::: figure fig:mwy-exr-s38 {fig=a1-10-exr-s38 width=0.8}
The orbit of the star S38 on the sky, north up and east to the left, from its fitted elements [@gillessen2017]. The tilt is only 9 degrees from face-on, so Sgr A* sits nearly at the focus of the ellipse. The dots mark the star at the start of every second year from 2004. For @exr:mwy-s38.
:::

::: exercise exr:mwy-s2-speed (The speed of S2) {level=2 kind=data}
@fig:mwy-exr-s2-speed shows the speed of S2 over one orbit, from the elements of its orbit. Take $a = \qty{1040}{au}$, $e = 0.884$ and $M = 4.36 \times 10^6\,M_\odot$. (a) Find the distance of S2 from Sgr A* at pericentre, $a(1-e)$, and at apocentre, $a(1+e)$. (b) The angular momentum stays the same, so at the two ends of the orbit $v_\mathrm{p} r_\mathrm{p} = v_\mathrm{a} r_\mathrm{a}$. Find the ratio of the speeds. (c) Find the speed at pericentre from $v^2 = GM(2/r - 1/a)$, and compare it with the figure. (d) What fraction of the speed of light is it?
:::

::: figure fig:mwy-exr-s2-speed {fig=a1-10-exr-s2-speed width=0.8}
The speed of S2 over one orbit, from the apocentre of 2010 to that of 2026, for $a = \qty{1040}{au}$, $e = 0.884$ and a period of 16.0 years. The speed peaks at the pericentre of 2018, and it stays above $\qty{3000}{km/s}$ for only 1.5 of the 16 years. For @exr:mwy-s2-speed.
:::

::: exercise exr:mwy-redshift (The redshift of gravity) {level=2 kind=computation}
Take the pericentre of @exr:mwy-s2-speed: S2 is $\qty{121}{au}$ from a mass of $4.36 \times 10^6\,M_\odot$, and it moves at $\qty{7770}{km/s}$. (a) Light that climbs out of the pull of a mass is shifted to the red by the speed $GM/(rc)$. Find it. (b) A moving clock runs slow, which adds the shift $v^2/(2c)$. Find it. (c) Compare the sum with the $\qty{200}{km/s}$ that the GRAVITY group measured [@gravity2018]. (d) Would the same effects show on the Earth's orbit around the Sun?
:::

::: exercise exr:mwy-ring (The ring of Sgr A*) {level=1 kind=computation}
The ring of Sgr A* is $51.8$ millionths of an arcsecond across [@eht2022], and its distance is $\qty{8.28}{kpc}$ [@gravity2021]. (a) Turn the angle into a size in astronomical units. (b) The ring is 5.2 times the Schwarzschild radius across. Find $R_\mathrm{S}$ and, by @eq:die-schwarzschild-radius, the mass. (c) Compare it with the mass from the orbits of the stars, $4.30 \times 10^6\,M_\odot$ [@gravity2022].
:::
