---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\qty{1}{au} = \const{au}$, $F_\oplus = \qty{1361}{W/m^2}$, $L_\odot = \qty{3.828e26}{W}$, $R_\odot = \qty{6.957e8}{m}$, $M_\odot = \qty{1.988e30}{kg}$, $GM_\odot = \qty{1.3271e20}{m^3/s^2}$ and $T_\mathrm{eff} = \qty{5772}{K}$ for the Sun, and $\qty{1}{yr} = \qty{3.156e7}{s}$, unless the problem gives other values.

## The solar constant

::: exercise exr:str-langley (Back to zero air mass) {level=2 kind=data}
On a clear morning on a high mountain, a radiometer turned to the Sun reads the fluxes of @fig:str-exr-langley at four air masses $X$. It gives $\qty{1067}{W/m^2}$ at $X = 1.20$, $\qty{1008}{W/m^2}$ at 1.50, $\qty{916}{W/m^2}$ at 2.00 and $\qty{758}{W/m^2}$ at 3.00. The air dims the beam by the same factor for each air mass, so $F = F_0 e^{-\tau X}$. (a) Plot $\ln F$ against $X$, or use the figure, and find $\tau$ and $F_0$. (b) What fraction of the light above the air reaches the ground when the Sun is overhead? (c) $F_0$ comes out below $\qty{1361}{W/m^2}$. Give two reasons from @sec:str-solar-constant.
:::

::: figure fig:str-exr-langley {fig=a1-07-exr-langley width=0.8}
The flux of sunlight on a mountain at four air masses, on a log scale of flux (@exr:str-langley). The dashed line is to be drawn back to zero air mass.
:::

::: exercise exr:str-pouillet (Pouillet's pyrheliometer) {level=2 kind=computation}
A pyrheliometer of the kind of Pouillet has a blackened face of area $\qty{78.5}{cm^2}$ turned square on to the Sun. The water and the box together have the heat capacity $\qty{500}{J/K}$. At noon the water warms by $\qty{4.2}{K}$ in $\qty{5.0}{min}$. (a) Find the flux of sunlight on the ground. (b) The box also loses heat to the air around it while it warms. Does this make the measured flux too high or too low? (c) By what percent was Pouillet's value of $\qty{1230}{W/m^2}$ above the air below today's?
:::

::: exercise exr:str-aperture (An aperture to a fraction of a micrometre) {level=2 kind=computation}
A radiometer has a round precision aperture of area $\qty{0.500}{cm^2}$. (a) Find its diameter, and the power of the sunlight that passes it at $F_\oplus$. (b) The flux must be known to 30 parts in a million from the area by itself. To what fraction, and to how many micrometres, must the diameter be known? (c) The electrical power is measured to $\qty{1}{\micro W}$. What fraction of the power in (a) is that?
:::

::: exercise exr:str-year (Sunlight over the year) {level=2 kind=data}
@fig:str-exr-year shows the flux of sunlight above the air at the distance of the Earth over one year. (a) Read the largest and the smallest flux and their dates. (b) The flux falls as $1/r^2$, and the distance runs from $a(1 - e)$ to $a(1 + e)$. Find the eccentricity $e$ of the Earth's orbit from your readings. (c) The mean of $1/r^2$ over one orbit is $1/(a^2\sqrt{1 - e^2})$. By how many watts per square metre does the mean flux over the year differ from the flux at $\qty{1}{au}$? Compare it with the uncertainty of the TIM.
:::

::: figure fig:str-exr-year {fig=a1-07-exr-year width=0.8}
The flux of sunlight above the air at the Earth's distance through the year, for a constant Sun, against the day of the year (@exr:str-year). The dashed line marks $\qty{1361}{W/m^2}$.
:::

::: exercise exr:str-earth-share (An hour of sunlight) {level=2 kind=estimation}
The Earth takes in $\qty{1.74e17}{W}$ of sunlight (@ex:str-luminosity). Suppose that people use about $\qty{6e20}{J}$ of energy a year, from all sources. (a) For how long must sunlight fall on the Earth to bring that much energy? (b) Name two reasons why far less than this reaches the ground and can be used.
:::

## Size, mass and temperature

::: exercise exr:str-angle-year (The Sun's angle over the year) {level=2 kind=computation}
The angular diameter of the Sun is $\qty{32.52}{′}$ at perihelion, at the distance 0.9833 au, and $\qty{31.45}{′}$ at aphelion, at 1.0167 au. (a) Find the radius of the Sun from each pair of values. Do they agree? (b) Find the eccentricity of the Earth's orbit from the two angles only, without the distances.
:::

::: exercise exr:str-surface-gravity (Gravity at the surface) {level=1 kind=computation}
(a) Find the acceleration of gravity at the surface of the Sun, and compare it with $\qty{9.81}{m/s^2}$. (b) Find the escape speed from the surface, $\sqrt{2GM_\odot/R_\odot}$. (c) What would a person of $\qty{70}{kg}$ weigh there, in newtons?
:::

::: exercise exr:str-hot-star (A hotter star) {level=2 kind=computation}
A star sends out 25 times the luminosity of the Sun from 1.7 times its radius. (a) Find its effective temperature, using $T_\mathrm{eff}$ of the Sun and ratios only. (b) At what wavelength does the curve of a black body at this temperature peak? In what part of the spectrum is that?
:::

::: exercise exr:str-black-earth (The temperature of a black Earth) {level=2 kind=derivation}
A black sphere at the distance $d$ from the Sun takes in the sunlight that falls on its disk and sends out $\sigma T^4$ from all its surface. (a) Show that $T = (F/4\sigma)^{1/4}$, where $F$ is the flux at the sphere, and find $T$ at $\qty{1}{au}$. (b) Show that also $T = T_\mathrm{eff} \sqrt{R_\odot/(2d)}$, and check it with the numbers of the Sun. (c) The Earth reflects 30 percent of the sunlight. Find its temperature then. The mean temperature at the ground is about $\qty{15}{°C}$. What could make up the difference?
:::

## What could power the Sun?

::: exercise exr:str-isochron-fit (Patterson's line) {level=2 kind=data}
Patterson's five meteorites have these lead ratios [@patterson1956]:

| Meteorite | ${}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ | ${}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}$ |
| --- | --- | --- |
| Nuevo Laredo | 50.28 | 34.86 |
| Forest City | 19.27 | 15.95 |
| Modoc | 19.48 | 15.76 |
| Henbury | 9.55 | 10.38 |
| Canyon Diablo | 9.46 | 10.34 |

(a) Fit a straight line to the five points by least squares, and find its slope. (b) With $\lambda_8 = \qty{1.55125e-10}{yr^{-1}}$, $\lambda_5 = \qty{9.8485e-10}{yr^{-1}}$ and $k = 137.88$, evaluate the right side of @eq:str-isochron for $t = 4.4$, 4.5 and 4.6 billion years, and find the age that gives your slope. (c) An error of 1 percent in the slope changes the age by how many million years?
:::

::: exercise exr:str-meteors (A Sun fed by meteors) {level=2 kind=estimation}
Before Helmholtz's contraction, some proposed that meteors falling into the Sun feed it. (a) A kilogram of matter falls from far away onto the surface of the Sun. How much energy does it give, if all its kinetic energy becomes heat? Compare it with coal. (b) How much mass must fall each second, and each year, to keep the Sun shining at $L_\odot$? Compare the yearly mass with the mass of the Moon, $\qty{7.35e22}{kg}$. (c) How much mass would have fallen over 4.57 billion years, in masses of the Sun?
:::

::: exercise exr:str-kh-stars (The Kelvin-Helmholtz time of other stars) {level=2 kind=computation}
Use @eq:str-kh and ratios to the Sun, with $t_\mathrm{KH} = \qty{3.14e7}{yr}$ for the Sun. (a) A massive star has 10 times the mass of the Sun, 5 times its radius and 5000 times its luminosity. Find its $t_\mathrm{KH}$. (b) A small star has 0.2 times the mass of the Sun, 0.2 times its radius and 0.005 times its luminosity. Find its $t_\mathrm{KH}$. (c) Which of the two could gravity feed for longer? Which stars need a fuel that lasts the most?
:::

::: exercise exr:str-condensed (A ball denser at the centre) {level=3 kind=derivation}
A ball of mass $M$ and radius $R$ has the density $\rho(r) = \rho_\mathrm{c}(1 - r/R)$, highest at the centre and zero at the edge. (a) Find its mass $m(r)$ inside the radius $r$, and show that $M = \pi \rho_\mathrm{c} R^3/3$. (b) Build the ball shell by shell as in @der:str-contraction, and show that $U = -\frac{26}{35} G M^2/R$. (c) Compare the factor with $\frac{3}{5}$ for a uniform ball. For how long could the Sun shine at $L_\odot$ by shrinking to this shape, if half of $|U|$ is radiated?
:::
