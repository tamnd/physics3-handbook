---
title: Units and dimensions
---

::: figure fig:dim-opening {fig=f1-03-opening width=1}
The typical stopping distances of a car at 30 mph and at 70 mph, drawn to one scale, from the Highway Code [@dft-highway-code]. Each bar is the thinking distance and then the braking distance. Compare the growth of the two parts when the speed grows by a factor of 2.3.
:::

A driver in Great Britain learns a rule for the stopping distance of a car: in feet, it is the speed in miles per hour plus the square of the speed divided by 20. At 30 mph that gives $30 + 900/20 = 75$ feet. The Highway Code prints the same 75 feet, and also 23 m [@dft-highway-code]. The rule is short, but it hides something. You can add 3 m to 2 m, and you cannot add 3 m to 2 s. So how can a speed and the square of a speed add up to a distance?

The answer is that the 1 in front of the first term and the 20 under the second are not pure numbers. They carry units, and with them a time and an acceleration of the car. Write the speed in metres per second and the distance in metres, and the same rule becomes
$$ d = (0.682\ \mathrm{s})\, v + \frac{v^{2}}{13.1\ \mathrm{m/s^{2}}} . $$
The numbers change with the units, and the physics does not. This chapter separates the two. The units are the choices of people, fixed since 2019 by seven constants of nature. The dimensions are what the units measure: length, mass, time and four more. Each equation of physics must have one dimension in all its terms, and that rule finds errors in a formula before you know any physics.

The rule of dimensions is the base of the rest of this volume. Chapter 4 uses it to find formulas, and Chapter 5 turns it into a theorem. Math 3.0 gives the rules of powers in math3:N1 and vectors and their sums in math3:A1, Chapter 1.

## Goals

After this chapter you can:

- name the seven base quantities and units of the SI, and say which constants define them since 2019;
- find the dimension of a derived quantity, as $\dim F = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$, and keep the number and the unit of a quantity apart;
- check a formula for dimensional homogeneity, and find an error in a formula by its dimensions;
- say which quantities are dimensionless, why an angle is one of them, and why the argument of $\sin$, $\exp$ and $\ln$ must be dimensionless;
- find the units hidden in the constants of a rule of thumb, and test how the two parts of a stopping distance scale with the speed.

## Are you ready?

This chapter uses the rules of powers. Try the questions. If an answer is wrong, read @sec:oom-powers-of-ten again, and the part of math3:N1 on powers.

::: check chk:dim-ready
1. Simplify $(x^{2} y^{-1})^{3} / (x y^{2})$.
2. 1 km is 1000 m and 1 h is 3600 s. Write 1 km/h in m/s.
3. A square has sides of 3 cm. Write its area in m².
:::

## Predict

The rule $d = v + v^{2}/20$ gives the stopping distance in feet when $v$ is in miles per hour. Put in $v = 100$ for a car at 100 km/h, with no other change. Does the rule give the right distance, too much or too little? Write your guess. @sec:dim-stopping-lab gives the answer.
