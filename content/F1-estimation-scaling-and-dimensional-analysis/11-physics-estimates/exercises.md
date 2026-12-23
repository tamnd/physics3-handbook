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
Use the heights in `planet-peaks` and the gravities of @fig:phe-peaks. (a) Find the exponent $n$ in $h \propto g^{-n}$ from the Earth and Mars only. (b) Find it from the Earth and the Moon only. (c) Which value agrees with @eq:phe-hmax, and why does the other pair not test the bound?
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

## Estimates of energy

::: exercise exr:phe-chocolate {level=1 kind=estimation}
The label of a bar of chocolate gives 2200 kJ for 100 g. A climber of 70 kg eats the bar. Muscles turn about a quarter of the energy of food into work. (a) How high can the climber go on the energy of the bar? (b) How many bars does a climb of Everest from its base camp at 5400 m need, for the work against gravity only?
:::

::: exercise exr:phe-phone {level=1 kind=computation}
The battery of a phone stores $\qty{15}{W.h}$ and has a mass of 45 g. (a) Find its energy in joules and for each kilogram. (b) Compare it with the AA cell and with petrol on @fig:phe-ladder. (c) By @eq:phe-chem-rule, how many electronvolts does each group of 10 u of the battery give?
:::

::: exercise exr:phe-stairs {level=2 kind=estimation}
@fig:phe-exr-stairs shows a person of 60 kg who runs up a stair of 20 steps, each 17 cm high, in 6 s. (a) Find the power of the work against gravity. (b) Compare it with @fig:phe-power at 6 s. Give two reasons why the two can differ. (c) Find the power of the food that the run uses.
:::

::: figure fig:phe-exr-stairs {fig=f1-11-exr-stairs width=1}
A person runs up a stair of 20 steps, each 17 cm high, in 6 s, for @exr:phe-stairs.
:::

::: exercise exr:phe-brakes {level=2 kind=estimation}
A car of 1500 kg at 100 km/h stops with its brakes. Each of its four wheels has a brake disc of steel of 6 kg, with the heat capacity $\qty{450}{J/(kg.K)}$. (a) Find the rise of the temperature of the discs, if they keep all the energy. (b) A car stops ten times in a short time on a hill road. What does (a) say about the brakes?
:::

::: exercise exr:phe-sun-mass {level=2 kind=computation}
The Sun gives the power $L_\odot = \qty{3.83e26}{W}$. (a) By $E = mc^{2}$, find the mass that it loses each second as light. (b) Find the mass that it loses in 10 billion years, as a part of its mass. (c) Compare this with the mass that the reactions lose when a tenth of the Sun burns. Use 0.71 % from @sec:phe-energy.
:::

::: exercise exr:phe-kelvin {level=3 kind=derivation}
Kelvin took the energy of gravity as the fuel of the Sun. (a) Build a uniform ball of density $\rho$ shell by shell. A shell of radius $r$ and thickness $\mathrm{d}r$ comes from far away onto a ball of mass $\frac{4}{3}\pi\rho r^{3}$. Show that the energy freed by the whole ball is $\frac{3}{5}GM^{2}/R$. (b) Find the life of the Sun at its present power with this energy. (c) Kelvin found tens of millions of years. Geologists of his time asked for hundreds of millions. Who was right, and why could Kelvin not know it?
:::

## Lab: weighing drops

::: exercise exr:phe-eye-drops {level=1 kind=data}
Use your mass of one drop of water from @lab:phe-drop-mass, or the 37.6 mg of the simulated readings. (a) A bottle of eye drops holds 10 mL of a liquid like water. How many drops does it give from your tip? (b) The tip of the bottle has half the radius of yours. How many drops does it give? (c) Why does a bottle of eye drops have a narrow tip?
:::

::: exercise exr:phe-alcohol {level=2 kind=data}
A student uses the tip of the simulated readings of @lab:phe-drop-mass, which give 37.6 mg for one drop of water. The student then lets three runs of 100 drops of rubbing alcohol fall. @fig:phe-exr-liquids shows the mass of one drop of the three liquids. (a) Find the mass of one drop of the alcohol and its standard error. (b) Find the surface tension of the alcohol by the drop weight method. (c) Tables give $\qty{0.023}{N/m}$. Does your value agree? (d) The alcohol has a density of $\qty{786}{kg/m^3}$. Why does Tate's law not need it?
:::

::: figure fig:phe-exr-liquids {fig=f1-11-exr-liquids width=0.8}
The mass of one drop from one tip for three liquids, for @exr:phe-alcohol. Water and soapy water are the simulated readings of @sec:phe-drops-lab. The three runs of the alcohol, 1.19 g, 1.22 g and 1.20 g for 100 drops, are made up. The bars are one standard error.
:::
