---
title: Exercises
---

## Units

::: exercise exr:dim-convert {level=1 kind=computation}
Convert with chains of fractions equal to 1. Use 1 mile = 1609.344 m, 1 inch = 0.0254 m and 1 pound-force = 4.448 N. (a) 100 km/h in miles per hour. (b) The pressure of the air at sea level, 101 325 Pa, in pound-force per square inch. (c) The density of water, 1000 kg/m³, in g/cm³.
:::

::: exercise exr:dim-cs-metre {level=2 kind=computation}
The SI defines the second by the frequency $\Delta\nu_\mathrm{Cs}$ of caesium and the metre by $c$. (a) Show that $c/\Delta\nu_\mathrm{Cs}$ is a length. (b) Find this length, the wavelength of the radiation of caesium. (c) How many such wavelengths make one metre?
:::

::: exercise exr:dim-impulse {level=1 kind=context}
A program writes the impulse of a thruster firing as 10.0, in pound-force seconds. A second program reads the number as newton seconds. (a) Find the true impulse in newton seconds. (b) By what factor is the impulse that the second program uses too small? (c) What should the first program write with each number so that the second program can check it?
:::

## Dimensions

::: exercise exr:dim-columns {level=1 kind=computation}
@fig:dim-exr-columns shows the columns of four quantities, A to D, as exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. (a) Write the dimension of each. (b) Match them to a pressure, a momentum, a density and an angular momentum $m v r$. (c) Which of the four has the dimension of an energy times a time, the dimension of the Planck constant $h$?
:::

::: figure fig:dim-exr-columns {fig=f1-03-exr-columns width=0.8}
The columns of four quantities A, B, C and D, as exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$, for @exr:dim-columns. A bar up is a positive exponent, and a bar down a negative one.
:::

::: exercise exr:dim-rc-time {level=2 kind=derivation}
In a circuit, the voltage across a resistor is $V = IR$, and the charge on a capacitor is $Q = CV$, with $Q = It$ for a steady current. The power is $P = VI$. (a) Find the dimensions of $V$, $R$ and $C$ in $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$ and $\mathsf{I}$. (b) Show that $RC$ is a time. (c) Find $RC$ for $R = 10$ kΩ and $C = 100$ µF.
:::

::: exercise exr:dim-kepler {level=2 kind=computation}
The third law of Kepler is $T^{2} = k a^{3}$, where $T$ is the period of a planet and $a$ the semi-major axis of its orbit. (a) Find the dimension and the SI unit of $k$. (b) Newton's theory gives $k = 4\pi^{2}/(G M_\odot)$, with $G M_\odot = 1.327 \times 10^{20}$ m³/s² for the Sun. Show that this is homogeneous, and find $k$ in SI units. (c) Write $k$ in years squared per astronomical unit cubed, with 1 AU = $1.496 \times 10^{11}$ m and 1 year = $3.156 \times 10^{7}$ s. Why is the answer so close to 1?
:::

## Homogeneity and dimensionless quantities

::: exercise exr:dim-find-error {level=1 kind=derivation}
Check each formula for homogeneity, and say which are wrong. (a) The kinetic energy $E = \frac{1}{2} m v$. (b) The height of a ball thrown up at the speed $v$, $h = v^{2}/(2g)$. (c) The power of a force $F$ on a body at the speed $v$, $P = F v$. (d) The pressure under water at the depth $h$, $p = \rho g h^{2}$, with $\rho$ the density.
:::

::: exercise exr:dim-sin-degrees {level=2 kind=data}
@fig:dim-exr-sin-degrees plots $\sin\theta$ against $\theta$ in degrees, from 0° to 60°, with the line of slope $\pi/180$ per degree through the origin. (a) Read the gap between the curve and the line at 30° and at 60°. (b) Compute $\sin\theta$ and $\theta$ in radians at 10° and at 30°, and find the error of $\sin\theta \approx \theta$ in per cent. (c) Up to which angle is the error below 1 %?
:::

::: figure fig:dim-exr-sin-degrees {fig=f1-03-exr-sin-degrees width=0.8}
The sine of an angle in degrees, from 0° to 60°, and the line through the origin with the slope $\pi/180$ per degree, for @exr:dim-sin-degrees.
:::

## The stopping distance

::: exercise exr:dim-kmh-rule {level=2 kind=computation}
Write the rule $d = v + v^{2}/20$ for $d$ in metres and $v$ in km/h. (a) Find the two constants with their units, from 0.682 s and 13.1 m/s² of @ex:dim-rule-constants, or from the foot and the mile. (b) Use the new rule at 80 km/h, and compare the result with the row of 50 mph in the table of @sec:dim-stopping-lab. Why do the two differ a little?
:::

::: exercise exr:dim-check-program {level=3 kind=computation}
Write a short program that checks an equation for homogeneity. (a) Store each quantity as its column of exponents of $\mathsf{L}$, $\mathsf{M}$ and $\mathsf{T}$. (b) Write a function for the column of a product of powers of quantities. (c) Give the program the terms of an equation, each as a product of powers, and print whether all the terms have one column. Test it on the equations of @exr:dim-find-error.
:::
