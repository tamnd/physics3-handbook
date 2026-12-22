---
title: Exercises
---

## Rayleigh's method

::: exercise exr:dan-spring {level=1 kind=derivation}
A body of mass $m$ hangs on a spring of stiffness $k$, a force per length, and goes up and down. (a) Find the form of the period $T$ from $m$ and $k$. (b) By what factor does the period change when the mass is made 4 times larger? (c) Put $g$ on the list too, and show that its exponent is zero.
:::

::: exercise exr:dan-helium {level=2 kind=computation}
Helium at 20 °C and at $p = \const{atm}$ has the density $\qty{0.1664}{kg/m^3}$, and the ratio of its heat capacities is $\gamma = 5/3$. (a) Find the speed of sound in helium with Newton's constant 1. (b) Find it with Laplace's constant $\sqrt{\gamma}$. (c) Find the ratio of the speed in helium to the speed in air, 343.4 m/s. A voice sounds higher after a breath of helium. Why?
:::

::: exercise exr:dan-drop {level=2 kind=derivation}
A small drop of water wobbles about its round shape (@fig:dan-exr-drop). Surface tension pulls it back, and the inertia of the water carries it past the round shape. (a) Find the form of the frequency $\nu$ of the wobble from $\gamma_\mathrm{s}$, $\rho$ and the radius $R$. (b) Find $\sqrt{\gamma_\mathrm{s}/(\rho R^{3})}$ for $R = 1$ mm, with $\gamma_\mathrm{s}$ and $\rho$ of @sec:dan-waves. (c) By what factor does the frequency change for a drop of radius 2 mm?
:::

::: figure fig:dan-exr-drop {fig=f1-04-exr-drop width=0.8}
A drop of radius $R$ that wobbles, for @exr:dan-drop. It turns from a long shape to a round shape and to a flat shape, and back. Surface tension pulls it toward the round shape.
:::

::: exercise exr:dan-drag-ratios {level=1 kind=computation}
Use the drag law $F = C\rho v^{2} A$ of @sec:dan-rayleigh, with one value of $C$ in each part. (a) A cyclist rides at twice the speed. By what factor do the drag and the power $F v$ against the drag change? (b) Find the ratio of the drag on a car at 120 km/h to the drag at 90 km/h. (c) A ball moves through water, $\rho = \qty{998}{kg/m^3}$, and through air, $\rho = \qty{1.204}{kg/m^3}$, at one speed. Find the ratio of the two drag forces.
:::

## Orbits

::: exercise exr:dan-saturn {level=2 kind=data}
In `nasa-planets`, Titan goes round Saturn at $a = \qty{1221870}{km}$ in 15.945421 days [@williams2025saturnian]. (a) Use @eq:dan-kepler with $C = 2\pi$ and $G = \const{G}$ to find the mass of Saturn. (b) Compare it with the mass in the table, $\qty{5.68e26}{kg}$ [@williams2026]. (c) Why does the mass of Titan not change the answer much?
:::

::: exercise exr:dan-geostationary {level=1 kind=computation}
A geostationary satellite goes round the Earth once in 0.99727 days, the time of one turn of the Earth, so it stays above one point of the equator. (a) Use the Moon, 27.3 days at $a = \qty{384000}{km}$, to find the radius of its orbit with no constant. (b) Find its height above the surface, with the radius of the Earth 6378 km. (c) The radius from the product $GM$ of the Earth is 42 164 km. Give two reasons why your answer differs a little.
:::

## Waves

::: exercise exr:dan-tsunami {level=2 kind=context}
A tsunami has a wavelength of more than 100 km, much longer than the depth $h$ of the ocean. Then the depth sets the speed in place of the wavelength. (a) Find the form of the speed from $g$, $h$ and $\rho$. (b) The full theory gives $C = 1$. Find the speed for $h = 4000$ m, in m/s and in km/h. (c) Find the time that the tsunami takes to cross 10 000 km of ocean of this depth.
:::

::: exercise exr:dan-guitar {level=2 kind=derivation}
A string of length $L_\text{s}$ is fixed at its two ends. (a) Find the form of the frequency $\nu$ of its note from $L_\text{s}$, $F$ and $\mu$. (b) The full theory gives $C = \frac{1}{2}$ for the lowest note. Find $\nu$ for the string of @ex:dan-string with $L_\text{s} = \qty{0.648}{m}$. (c) By what factor must the tension change to raise the note by an octave, twice the frequency?
:::

## The lab

::: exercise exr:dan-spring-data {level=2 kind=data}
@fig:dan-exr-spring shows the periods of a body on a spring for five masses, on log-log axes, with the line of a fit. The readings are simulated. For 0.05 kg, 0.10 kg, 0.20 kg, 0.30 kg and 0.50 kg the periods are 0.313 s, 0.446 s, 0.634 s, 0.781 s and 0.983 s. (a) Find the slope from the first and the last point. (b) The fit gives the slope $0.500 \pm 0.006$. Compare it with the exponent of @exr:dan-spring. (c) The line of the fit gives $T = 1.409$ s at $m = 1$ kg. Find $k$ with $C = 2\pi$.
:::

::: figure fig:dan-exr-spring {fig=f1-04-exr-spring width=0.8}
The periods of a body on a spring against its mass, on log-log axes, with the line of a fit, for @exr:dan-spring-data. The readings are simulated.
:::

## The limits

::: exercise exr:dan-viscous-drag {level=3 kind=derivation}
Put the viscosity $\eta$ of the air on the list of the drag law, with $\rho$, $v$ and the diameter $D$ of the ball, where $\dim\eta = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$. (a) Write the three equations for the exponents of $F = C\rho^{x} v^{y} D^{z} \eta^{w}$. (b) Show that one exponent stays free, and write the solution with $w$ free. (c) Show that the law has the form $F = \rho v^{2} D^{2}\, \phi(\rho v D/\eta)$, where $\phi$ is a function that the method cannot give.
:::
