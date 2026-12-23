---
title: Exercises
---

## Drops and the capillary length

::: exercise exr:phe-bond-numbers {level=1 kind=computation}
Ethanol has $\gamma = \qty{0.022}{N/m}$ and $\rho = \qty{789}{kg/m^3}$. (a) Find its capillary length and compare it with that of water. (b) Find the Bond number of a drop of dew of radius 0.1 mm and of a raindrop of radius 2 mm. Find it also for a drop of ethanol of radius 2 mm. (c) Which of the three drops are round?
:::

::: exercise exr:phe-moon-drops {level=1 kind=estimation}
(a) Find the thickness of a wide puddle of water on wax on the Moon, where $g = \qty{1.62}{m/s^2}$. (b) In a space station in orbit, things float as if $g = 0$. What does @eq:phe-capillary-length give there, and what shape does a large blob of water take?
:::

::: exercise exr:phe-puddle {level=2 kind=data}
@fig:phe-exr-puddle shows the heights of drops of glycerol on a plastic, against their half widths. The contact angle is 90°, and the density of glycerol is $\qty{1260}{kg/m^3}$. (a) Read the height of the wide drops. (b) Find the capillary length of glycerol from the formula for a puddle in @sec:phe-capillary. (c) Find the surface tension of glycerol. (d) Is your value too large or too small? Use @fig:phe-height to say why.
:::

::: figure fig:phe-exr-puddle {fig=f1-11-exr-puddle width=0.8}
The heights of seven made-up drops of glycerol on a plastic, against their half widths, on log axes, for @exr:phe-puddle. The bars are the errors of reading, 0.05 mm.
:::

::: exercise exr:phe-tate-fit {level=2 kind=data}
A student lets 20 drops of water fall from each of five tips and weighs them together. @fig:phe-exr-tate gives the mass of 20 drops against the outer radius of the tip. (a) Fit a line through the origin to the mass of one drop against $r$, by eye or by least squares. (b) Find from its slope the surface tension that @eq:phe-tate gives. (c) Compare it with $\qty{0.0728}{N/m}$. What part of the drop of Tate's law falls?
:::

::: figure fig:phe-exr-tate {fig=f1-11-exr-tate width=0.8}
The mass of 20 made-up drops of water from tips of five outer radii, for @exr:phe-tate-fit. The bars are $\pm\qty{0.01}{g}$, the reading of the balance. The dashed line is Tate's law.
:::

::: exercise exr:phe-skater-size {level=2 kind=estimation}
Take an insect of length $\ell$ whose legs touch the water over the length $2\ell$ in all, and whose mass is $\rho \ell^{3}/50$, with $\rho = \qty{1000}{kg/m^3}$. (a) Find the largest $\ell$ for which the surface of water can carry it. (b) Write your answer as a number times the capillary length. (c) The largest pond skaters have bodies a few centimetres long. Does your estimate agree?
:::

::: exercise exr:phe-drip-time {level=1 kind=computation}
A tap drips once each second. The water hangs from a rim of radius 3 mm. (a) Find the mass of one drop by @eq:phe-tate. (b) How much water does the tap lose in a day and in a year? (c) Real drops are about 0.6 of the drop of Tate's law. Correct your answers.
:::

## How high can a mountain be?

::: exercise exr:phe-planet-x {level=1 kind=computation}
A planet has twice the radius of the Earth and the same mean density. (a) By what factor is its gravity larger? (b) Find the highest mountain of granite on it. (c) A moon has a tenth of the radius of the Earth and the same density. Find its highest mountain, and compare it with its radius.
:::

::: exercise exr:phe-peaks-fit {level=2 kind=data}
Use the heights in `planet-peaks` and the gravities of @fig:phe-peaks. (a) Find the exponent $n$ in $h \propto g^{-n}$ from the Earth and Mars alone. (b) Find it from the Earth and the Moon alone. (c) Which value agrees with @eq:phe-hmax, and why does the other pair not test the bound?
:::

::: exercise exr:phe-cone {level=2 kind=estimation}
@fig:phe-exr-cone shows a mountain as a cone of height $h$ and base radius $a$. (a) Show that the mean pressure on its base is $\rho g h/3$. (b) Find $h_\mathrm{max}$ on the Earth if the mean pressure had to stay below $\sigma_\mathrm{y}$. (c) Which pressure, under the peak or on the whole base, does the tallest mountain of the Earth agree with better?
:::

::: figure fig:phe-exr-cone {fig=f1-11-exr-cone width=0.8}
A mountain as a cone of rock of height $h$ and base radius $a$, for @exr:phe-cone. The rock under the peak carries the whole height $h$, and the rock under the foot carries little.
:::

::: exercise exr:phe-ice-round {level=2 kind=computation}
Cold ice has a yield stress of about $\qty{1e7}{Pa}$ and a density of $\qty{1000}{kg/m^3}$. (a) Find $R_\mathrm{round}$ for a body of ice by @eq:phe-round. (b) The moon Mimas of Saturn has a mean radius of about 200 km and is round. Hyperion has a mean radius of about 135 km and is not. Do these agree with (a)?
:::

::: exercise exr:phe-round-program {level=3 kind=derivation}
On a small body, gravity falls with the height. Take a column of height $h$ on a body of mass $M$ and radius $R$, so that $g(r) = GM/r^{2}$. (a) Show that the pressure at its base is $\rho g h R/(R + h)$, with $g = GM/R^{2}$. (b) Set it equal to $\sigma_\mathrm{y}$, and write $H = \sigma_\mathrm{y}/(\rho g)$. Solve for $h$. (c) Show that $h \approx H$ for $H \ll R$, and that no height is too large when $H \geq R$. (d) What does (c) say about the meaning of $R_\mathrm{round}$? Test it with Vesta.
:::

## Estimates from the atom

::: exercise exr:phe-densities {level=1 kind=computation}
Estimate the densities of lithium ($A = 7$), aluminium ($A = 27$), copper ($A = 63.5$) and lead ($A = 207$) by @eq:phe-density with $d = \qty{0.25}{nm}$. The measured values are 534, 2700, 8960 and 11340 kg/m³. (a) Find each estimate as a part of the measured value. (b) The estimates miss by less than a factor of two, but $A$ changes by a factor of 30. What does this say about the sizes of atoms?
:::

::: exercise exr:phe-pair-curve {level=2 kind=data}
@fig:phe-exr-pair gives the energy of a pair of atoms against their distance. (a) Read the depth $E_\mathrm{b}$ and the distance $d$ at the bottom. (b) Estimate $B$ by @eq:phe-bulk. (c) Near the bottom the curve is close to the parabola $\frac{1}{2}k(r - d)^{2} - E_\mathrm{b}$. Read $k$ from the figure, and estimate $B \approx k/d$. (d) Compare (b) and (c). Which is nearer the stiffness, and why?
:::

::: figure fig:phe-exr-pair {fig=f1-11-exr-pair width=0.8}
The energy of a made-up pair of atoms against their distance, for @exr:phe-pair-curve. The dashed curve is a parabola that fits the bottom.
:::
