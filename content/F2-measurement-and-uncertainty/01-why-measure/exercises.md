---
title: Exercises
---

## What a measurement is

::: exercise exr:msr-predict-check {level=1 kind=computation}
Return to the two pairs of @fig:msr-predict. (a) For each pair, find the difference of the two values, the standard uncertainty of the difference by @eq:msr-u-difference, and the ratio of the two. (b) Which pair disagrees more? Which pair is not compatible by @eq:msr-compatible? (c) Explain in one sentence why a difference in grams and a difference in millimetres can be compared once each is divided by its standard uncertainty.
:::

::: exercise exr:msr-coin-thickness {level=1 kind=context}
You want the thickness of a coin to 0.01 mm with a digital caliper. The coin has a raised rim and a raised design on each face. Write a measurand that is defined well enough for this purpose. Name two choices that "the thickness of the coin" leaves open, and say how large the effect of each might be.
:::

::: exercise exr:msr-short-form {level=1 kind=computation}
A certificate gives the mass of a steel weight as 199.999 87(15) g. (a) Write the result in words and with the sign $\pm$. (b) Find the relative standard uncertainty. (c) Draw the result as an interval on a line, with the nominal mass of 200 g marked. Is the weight compatible with its nominal mass of exactly 200 g?
:::

::: exercise exr:msr-four-results {level=2 kind=computation}
Four laboratories measure one reference weight, independently. Their results are A: 200.012(5) g, B: 200.020(4) g, C: 199.998(6) g and D: 200.009(3) g (@fig:msr-exr-four-results). (a) For each of the six pairs, find the ratio of the difference to its standard uncertainty. (b) Which pairs are not compatible? (c) Can you tell from these numbers which laboratory has a problem? What would you ask the laboratories?
:::

::: figure fig:msr-exr-four-results {fig=f2-01-exr-four-results width=0.8}
Four results for one reference weight, from four laboratories, as points with bars of one standard uncertainty: A 200.012(5) g, B 200.020(4) g, C 199.998(6) g and D 200.009(3) g. The dashed line marks 200.000 g.
:::

## Error and uncertainty

::: exercise exr:msr-error-or-uncertainty {level=1 kind=context}
Say whether each sentence uses "error" or "uncertainty" correctly, and rewrite the wrong ones. (a) "The error of my reading is $\pm 0.5$ mm." (b) "In the simulation the true value is 10.00 g, so the error of the reading 10.03 g is $+0.03$ g." (c) "The uncertainty of the length is 0.3 mm, so the length is at most 0.3 mm from the true value." (d) "The balance reads 0.02 g high against a certified weight, so I apply a correction of $-0.02$ g, whose uncertainty I take from the certificate."
:::

::: exercise exr:msr-four-sets {level=1 kind=data}
A reference mass of 100.0 g is weighed five times on each of four scales P, Q, R and S. The readings, in grams, are P: 100.1, 99.9, 100.0, 100.1, 99.9; Q: 102.1, 102.0, 102.2, 101.9, 102.0; R: 98.5, 101.6, 100.4, 99.1, 100.6; S: 103.5, 100.9, 102.2, 104.1, 101.4 (@fig:msr-exr-four-sets). (a) Find the mean and the range of each set. (b) Say for each scale whether it is precise, whether it is true, and whether it is accurate, in the words of the VIM. (c) Which scale would you correct, and by how much?
:::

::: figure fig:msr-exr-four-sets {fig=f2-01-exr-four-sets width=0.9}
Five readings of a reference mass of 100.0 g on each of four scales P, Q, R and S, drawn as dots on four lines of mass from 98 g to 105 g. A vertical dashed line marks 100.0 g.
:::

::: exercise exr:msr-thermometer {level=2 kind=computation}
One thermometer reads a cup of water as 20.4 °C and, ten minutes later, as 23.1 °C. Each reading has a standard uncertainty of 0.1 °C from the display and the noise, independent between the readings, and 0.3 °C from the calibration of the thermometer, the same in both readings. (a) Find the standard uncertainty of each temperature. (b) Find the standard uncertainty of the rise of temperature, first wrongly as if the readings were independent, then with @eq:msr-u-difference-shared. (c) Explain why the rise is known better than either temperature.
:::

::: exercise exr:msr-tape-correction {level=2 kind=computation}
The certificate of a steel tape says that it reads 0.4 mm short at 2000 mm, with a standard uncertainty of 0.1 mm, and that the error grows in proportion to the length. You read a length of 1843.0 mm, with a standard uncertainty of 0.3 mm from placing the tape. (a) Find the correction at this length and the corrected value. (b) Find the standard uncertainty of the corrected value, assuming the two parts are independent. (c) Does the correction matter, given the uncertainty?
:::

## The SI and its seven constants

::: exercise exr:msr-light-time {level=1 kind=computation}
(a) How far does light travel in vacuum in one nanosecond? (b) A satellite navigation receiver finds its distance from a satellite by timing a signal that travels at $c$. How large is the error of the distance for an error of 10 ns in the time? (c) Which defining constants did you use, and why do they add no uncertainty?
:::

::: exercise exr:msr-kilogram-formula {level=2 kind=derivation}
The SI brochure writes the kilogram in terms of $h$, $\Delta\nu_\mathrm{Cs}$ and $c$. (a) Starting from the units of $h$ (kg m² s⁻¹), of $c$ (m s⁻¹) and of $\Delta\nu_\mathrm{Cs}$ (s⁻¹), show that $h\Delta\nu_\mathrm{Cs}/c^2$ has the unit of a mass. (b) Using the exact values, show that 1 kg is $1.475\,521 \times 10^{40}$ times $h\Delta\nu_\mathrm{Cs}/c^2$, to the digits shown. (c) Why does the formula not give a practical way to make a kilogram?
:::

::: exercise exr:msr-old-second {level=2 kind=context}
<!-- phb:allow U008 the exact or rounded value of the constant is the subject here -->
Before 1967 the second was a fraction of the year 1900. (a) Name two faults of a unit defined by the motion of the Earth, in the terms of @sec:msr-si. (b) The value 9 192 631 770 was chosen to keep the caesium second equal to the old second. Why was it important that the new unit agree with the old one within the uncertainty of the old one?
:::

## A kilogram from the Planck constant

::: exercise exr:msr-kibble-units {level=1 kind=derivation}
(a) Show that the two sides of @eq:msr-kibble, $mgv$ and $UI$, have the same unit. (b) The factor $BL$ has the unit tesla metre. Show from $mg = BLI$ that a tesla metre is a newton per ampere, and from $U = BLv$ that it is also a volt second per metre. (c) A Kibble balance has $BL = \qty{400}{T m}$ and weighs a mass of 500 g where $g$ is \qty{9.80}{m/s^2}. Find the current.
:::

::: exercise exr:msr-sphere-atoms {level=2 kind=estimation}
A silicon-28 sphere has a diameter of 93.6 mm, and the cubic cell of its lattice has the edge 0.543 nm and holds 8 atoms. (a) Estimate the number of atoms in the sphere. (b) The molar mass of silicon-28 is about 28.0 g/mol. Estimate the mass of the sphere with \const{N_A}, and check that it is near 1 kg. (c) To realize the kilogram to 2 parts in $10^8$, to what relative uncertainty must the diameter be measured? (The volume goes as the cube of the diameter.)
:::

::: exercise exr:msr-planck-pairs {level=2 kind=data}
Use the eight values of `planck-2017` (@fig:msr-planck-values; the table is in `data/F2/planck-2017/extract/planck.csv`). (a) For each of the 28 pairs, find the ratio of the difference to its standard uncertainty, as if all eight were independent. How many ratios are larger than 2? (b) Which pair has the largest ratio, and are its two values from the same method? (c) For which pair is the assumption of independence wrong, and why? (d) If the eight values had independent errors of the size their uncertainties state, about 1 pair in 20 would have a ratio above 2 by chance. Compare with your count.
:::

::: exercise exr:msr-drift {level=1 kind=computation}
The copies of the kilogram gained about 50 μg in a century relative to the prototype. (a) Find the rate in micrograms per year and in parts in $10^9$ of a kilogram per year. (b) A Kibble balance realizes the kilogram with a relative standard uncertainty of $1 \times 10^{-8}$. How many years of such a drift would it take to reach that size?
:::

## Traceability

::: exercise exr:msr-ladder {level=2 kind=computation}
A chain of four calibrations for a mass of 1 kg has the standard uncertainties of its own comparisons, with independent errors: 10 μg at the national laboratory, 30 μg at a second national standard, 0.5 mg at a calibration laboratory and 20 mg at the balance of a factory (@fig:msr-exr-ladder). (a) Find the standard uncertainty at each rung, from the top down. (b) By how much does the uncertainty at the bottom change if the national laboratory were ten times better? If the calibration laboratory were ten times better? (c) Which rung decides the uncertainty at the bottom?
:::

::: figure fig:msr-exr-ladder {fig=f2-01-exr-ladder width=0.85}
A chain of four calibrations for 1 kg, drawn as horizontal bars of the standard uncertainty of each comparison, on a scale of powers of ten from 1 μg to 100 mg: the national laboratory 10 μg, a second national standard 30 μg, a calibration laboratory 0.5 mg and the balance of a factory 20 mg.
:::

::: exercise exr:msr-coins-covariance {level=3 kind=derivation}
A stack has $n$ coins. Each coin has the standard uncertainty $u$ of its mass, and each pair of coins has the covariance $\rho u^2$, with the same $\rho$ between 0 and 1 for every pair. (a) The variance of a sum is the sum of all the variances and of twice all the covariances (Chapter 7). Show that the standard uncertainty of the mass of the stack is $u\sqrt{n + n(n-1)\rho}$. (b) Check that it gives the two cases of @ex:msr-coins for $\rho = 0$ and $\rho = 1$. (c) For 20 coins with $u = \qty{0.115}{g}$ and $\rho = 0.1$, find the standard uncertainty of the stack. Is a small correlation between the coins small in its effect?
:::

## How well can a phone measure g?

::: exercise exr:msr-g-latitude {level=1 kind=data}
@fig:msr-exr-g-latitude shows the normal gravity of the WGS 84 model of the Earth at sea level against the latitude, from 9.780 m/s² at the equator to 9.832 m/s² at the poles. (a) Find the relative difference between the two ends. (b) Find the period of a pendulum of length 1.000 m at each end, and the difference of the two periods. (c) The target of the book is a relative standard uncertainty of $1 \times 10^{-3}$ in $g$. Could a phone pendulum tell the equator from the poles?
:::

::: figure fig:msr-exr-g-latitude {fig=f2-01-exr-g-latitude width=0.85}
The normal gravity of the WGS 84 model at sea level against the latitude, from $0^\circ$ to $90^\circ$. The curve rises from 9.780 m/s² at the equator to 9.832 m/s² at the poles, most steeply near $45^\circ$.
:::

::: exercise exr:msr-free-fall-sound {level=2 kind=computation}
A phone on the floor times a ball that falls from rest through $H = \qty{1.000}{m}$, from the click of the release to the bang of the landing (@fig:msr-exr-free-fall). The phone is 0.50 m from the point of landing, and so $\sqrt{1.000^2 + 0.50^2}$ m = 1.12 m from the point of release, and sound travels at \qty{343}{m/s}. (a) Find the time of the fall with $g = \const{g}$. (b) The click and the bang each reach the phone late. Find the two delays and the error of the measured time. (c) Find the value of $g$ that the measured time gives, and its error in percent. Is the error random or systematic?
:::

::: figure fig:msr-exr-free-fall {fig=f2-01-exr-free-fall width=0.8}
A free fall timed by sound. A ball falls 1.000 m from a hand to the floor. A phone on the floor lies 0.50 m from the point of landing and 1.12 m from the point of release; dashed lines show the paths of the two sounds to the phone.
:::

::: exercise exr:msr-pendulum-length {level=2 kind=computation}
A phone pendulum has the length $L = \qty{1.000}{m}$ from the pivot to the centre of mass. (a) Find its period with $g = \const{g}$. (b) The phone is 15 cm long, and you guess the centre of mass to be in the middle, but it is 1.0 cm lower. Find the value of $g$ that your guess gives with the true period. (c) Compare the error with the error of 0.010 s in the period of @ex:msr-pendulum-sensitivity, and say which input to improve first.
:::

## Lab and beyond

::: exercise exr:msr-lab-own {level=2 kind=data}
Do @lab:msr-scale-check with your own scale and coins. (a) Make the table of the lab with your readings. (b) Draw the differences against the number of coins with their bars. (c) Write your result in words, as the lab does, with every number and where it came from. (d) Name the rung of the traceability chain that limits your check.
:::

::: exercise exr:msr-three-scales-sim {level=3 kind=computation}
Simulate the opening of the chapter. Three scales read a bag of 500.0 g with the offsets $-2$ g, 0 g and $+2$ g and a random noise of standard deviation 2 g, independent between the scales, and each rounds to 1 g. (a) With a spreadsheet or a short program, make 1000 bags and the three readings of each. Take the standard uncertainty of each reading as 3 g. For what fraction of the bags are the first and the third scales compatible by @eq:msr-compatible? (b) Repeat with the offsets $-5$ g, 0 g and $+5$ g. (c) Explain why "compatible" does not mean "without an offset", and why a single comparison rarely finds an offset of the size of the uncertainty.
:::
