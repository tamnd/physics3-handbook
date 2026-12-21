---
title: Misconceptions
---

Six wrong ideas about integrals are common, also among students who can integrate. Each one below comes with the evidence against it.

::: misconception mis:itg-only-area (An integral is only an area)
The area under a curve is one picture of an integral, not what it is. An integral is the limit of a sum of elements, and the elements can be masses, charges, works, times or chances (@sec:itg-elements). The mass of a rod is an integral of its density, with no area in sight (@ex:itg-rod), and the mean life of a nucleus is an integral of times weighted by their chances (@ex:itg-mean-life). Even the "area" under a force curve is a work in joules, not an area in square metres. Set up an integral from its element, and draw the area afterwards if it helps.
:::

::: misconception mis:itg-force-times-distance (Work is force times distance, even when the force changes)
Force times distance is the work only when the force stays the same over the whole distance. The rubber band of @lab:itg-rubber-band ends at \qty{15.696}{N} after \qty{0.240}{m}. The product is \qty{3.767}{J}, more than twice the \qty{1.723}{J} of the lab, because the force was smaller over most of the stretch (@fig:itg-misc-force-distance). The mean force times the distance is right, and the mean comes from the integral: $\bar{F} = W/x = \qty{7.18}{N}$ for the band.
:::

::: figure fig:itg-misc-force-distance {fig=f3-03-misc-force-distance width=0.7}
The loading curve of @lab:itg-rubber-band with its area, the work of \qty{1.72}{J}, shaded. The rectangle of the final force and the final stretch, outlined in dashes, holds \qty{3.77}{J}. The accent line at $\bar{F} = \qty{7.18}{N}$ makes a rectangle of the same area as the shaded one.
:::

::: misconception mis:itg-infinite-range (An infinite range gives an infinite integral)
An integral over an endless range is finite when the integrand falls fast enough. The work to take a payload from the ground to an endless distance is finite, \qty{6.256e10}{J} for a tonne (@ex:itg-escape), because gravity falls as $1/r^2$. The integral of $x^{-p}$ from 1 to infinity is finite for $p > 1$ and infinite for $p \le 1$ (@sec:itg-improper), and the Gaussian falls faster than any power. The reverse error also occurs: a finite range can give an infinite integral, as $\int_0^1 \mathrm{d}x/x$ does.
:::

::: misconception mis:itg-needs-formula (Data must be fitted with a formula before you can integrate it)
An integral is a limit of sums, and the sum can be formed from the readings themselves. The trapezoid rule gives the work of the rubber band from nine pairs of readings, with no formula for the force (@lab:itg-rubber-band). The mass of the air column comes from the table of the standard atmosphere (@ex:itg-air-column). A fitted formula adds an assumption, and its error is hard to judge. The rule on the readings has an error that halving the step, or comparing with Simpson's rule, measures.
:::

::: misconception mis:itg-trapezoid-enough (The trapezoid rule is always good enough)
The error of the trapezoid rule shrinks as $h^2$, but it starts from the bend of the curve, and a curve that bends sharply makes it large. With a step of \qty{10}{km} the rule makes the air column 10 percent too heavy, because the density falls by a factor of $e$ in less than one step (@ex:itg-air-column). A curve with a kink or a narrow peak between two readings can hide from it entirely. Check by halving the step: if the result moves, the step was too long (@sec:itg-numerical).
:::

::: misconception mis:itg-units (An integral has the units of its integrand)
Each element is the integrand times a width, so the integral has the units of the integrand times the units of the variable. The density of a rod in kg/m integrates over metres to a mass in kilograms (@ex:itg-rod). The speed distribution of @sec:itg-gaussian is in s/m, so that its integral over the speed in m/s is a pure number, the total chance 1. Check the units of an integral with the units of its element, $f(x)\,\mathrm{d}x$.
:::
