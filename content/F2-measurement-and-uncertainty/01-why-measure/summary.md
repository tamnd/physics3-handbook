---
title: Summary
---

- Three scales that read one bag as 497 g, 500 g and 503 g do not show that two of them are wrong. Whether two results disagree depends on their uncertainties, and a result without an uncertainty cannot be compared with anything.
- The measurand is the quantity intended to be measured, defined well enough for the purpose: which length of which object, at which temperature. A measurement result is a value, an uncertainty and a unit, as in 500(3) g, where the 3 g is a standard uncertainty.
- For two results with independent errors, the difference $d = x_2 - x_1$ has the standard uncertainty $u(d) = \sqrt{u^2(x_1) + u^2(x_2)}$. The results are compatible when $|d| \le 2u(d)$. The ratio $|d|/u(d)$ is a pure number, so it compares disagreements in grams and in millimetres on one scale. The limit 2 is a convention, and Chapter 8 gives it a probability.
- The measurement error is the measured value minus the true value, and it is not known. The measurement uncertainty is a number that can be stated: it describes the spread of the values that could reasonably be attributed to the measurand. A random error changes from reading to reading and averages down; a systematic error stays the same and does not. A known systematic effect is corrected, and the uncertainty of the correction stays in the result.
- An uncertainty is evaluated by Type A, from the statistics of repeated readings, or by Type B, from other knowledge: a certificate, a resolution, a specification. In the words of the VIM, precision is the closeness of repeated readings, trueness the closeness of their mean to the true value, and accuracy both together.
- When the two results share an error, as when one tape measures two desks, the covariance enters: $u^2(d) = u^2(x_1) + u^2(x_2) - 2u(x_1, x_2)$. A shared error cancels in a difference, and leaving out the covariance makes the difference look less certain than it is.
- Since 2019 the SI defines its seven units by fixing the values of seven defining constants, among them $\Delta\nu_\mathrm{Cs}$, $c$ and $h$. The fixed values are exact by definition. That puts no limit on the uncertainty of a measurement: it moves the uncertainty to the realization of the unit in a laboratory.
- The kilogram was a platinum-iridium cylinder in Sèvres from 1889 to 2019, and its copies drifted from it by about 50 μg in a century. It is now realized from $h$, by a Kibble balance, which compares $mgv$ with $UI$, or by counting the atoms of a silicon-28 sphere. The eight best values of $h$ before the redefinition, from the two methods, met the conditions on their uncertainties set for the redefinition. Some pairs, such as NIST-17 and IAC-17, differed by more than their uncertainties allowed, and CODATA enlarged the uncertainties by 1.7 before it combined them.
- Metrological traceability is the link of a result to a reference, such as the SI, through a documented unbroken chain of calibrations, each of which adds to the uncertainty. With independent errors the uncertainties add in squares, so the worst rung decides the bottom. Coins of a known nominal mass give a kitchen scale a short chain, as long as their tolerance is known. When the coins share an error, the uncertainty of a stack grows as $n$ and not as $\sqrt{n}$.
- The thread of the book asks how well a phone can measure the local $g$. The measurand names the place, because $g$ runs from 9.780 m/s² at the equator to 9.832 m/s² at the poles. A pendulum, $T = 2\pi\sqrt{L/g}$, and a free fall, $H = \tfrac12 g t^2$, give two routes, and an error of 0.010 s in a period of 1.794 s moves $g$ by 1.1 percent. The goal is a relative standard uncertainty of $1 \times 10^{-3}$.
- The lab checks a kitchen scale against stacks of coins. In the simulated readings the scale agrees with the coins to within 0.4 g from 5 g to 100 g, inside two combined standard uncertainties at every load. The simulated scale reads 0.6 percent high, and the check cannot see it: a check finds only the errors larger than its own uncertainty.
- Six misconceptions are to be avoided. They say that a careful measurement has no uncertainty, that more digits mean a better result, that error and uncertainty are the same, that the units still rest on objects in Paris, that a calibrated instrument is exact, and that two different values must be in conflict.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x$ | a measured value | @sec:msr-measurement |
| $x_1$ | the first of two results for one measurand | @sec:msr-measurement |
| $x_2$ | the second of two results for one measurand | @sec:msr-measurement |
| $u(x)$ | the standard uncertainty of $x$; with two arguments, the covariance of their errors | @sec:msr-measurement |
| $d$ | the difference of two results, $x_2 - x_1$ | @sec:msr-measurement |
| $\Delta\nu_\mathrm{Cs}$ | the hyperfine transition frequency of caesium-133 | @sec:msr-si |
| $c$ | the speed of light in vacuum | @sec:msr-si |
| $h$ | the Planck constant | @sec:msr-si |
| $m$ | a mass | @sec:msr-kilogram |
| $g$ | the local acceleration of free fall | @sec:msr-kilogram |
| $v$ | the speed of the coil of a Kibble balance | @sec:msr-kilogram |
| $U$ | the voltage across the coil of a Kibble balance | @sec:msr-kilogram |
| $I$ | the electric current | @sec:msr-kilogram |
| $BL$ | the field times the length of the wire of the coil | @sec:msr-kilogram |
| $T$ | a period | @sec:msr-phone-g |
| $L$ | the length of a pendulum | @sec:msr-phone-g |
| $H$ | the height of a fall | @sec:msr-phone-g |
| $t$ | time | @sec:msr-phone-g |
