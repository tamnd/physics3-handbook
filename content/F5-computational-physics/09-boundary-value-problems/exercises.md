---
title: Exercises
---

## Shooting

::: exercise exr:bvp-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How many of the 10 eigenvalues of the box on 10 points lie within 10 percent of the true levels? Use the ratios that `Example_box` prints. (b) By what factor does the error of the lowest level fall when the step is halved? Read it from `Example_boxError`. (c) Can shooting find the levels of the harmonic well to nine digits, although the misses grow to millions? What does `Example_harmonicShoot` find?
:::

::: exercise exr:bvp-cable-parabola {level=1 kind=derivation}
(a) Replace $\sqrt{1 + y'^2}$ by 1 in @eq:bvp-cable. Solve the equation with $y(0) = 0$ and $y'(0) = s$, and show that the miss is $m(s) = sL + kL^2/2$, exactly linear in $s$. (b) Show that one secant step from any two guesses then gives $s = -kL/2$. Find it for the cable of @fig:bvp-cable. (c) Compare it with the slope $-0.100167$ of the full equation, and with the first secant step $-0.10066$ of `Example_cable`. What moves the first secant step off the root?
:::

::: exercise exr:bvp-harmonic-steps {level=2 kind=computation}
`Example_harmonicShoot` finds the levels 1.000000000, 3.000000002, 5.000000007 and 7.000000018 of the harmonic well, whose exact levels are odd whole numbers. (a) Run it with 2400 steps instead of 1200, and print ten decimals. How do the errors change? (b) Run it again from $-7$ to 7, with 1400 steps, so that the step stays 0.01. (c) Which source of the error do your results point to, the Runge-Kutta steps or the start at a finite distance? Why do the errors grow with $\varepsilon$?
:::

::: exercise exr:bvp-half-well {level=2 kind=computation}
The harmonic well is symmetric, so each wave function is even or odd. An even one has $\psi'(0) = 0$, and an odd one has $\psi(0) = 0$. (a) Shoot from $x = 0$ to 6 in 600 steps, with $\psi(0) = 1$ and $\psi'(0) = 0$, and find with `Levels` all the energies below 8 for which $\psi(6)$ changes sign. (b) Do the same with $\psi(0) = 0$ and $\psi'(0) = 1$. (c) Compare both lists with the levels of `Example_harmonicShoot`. How much work does each shot save?
:::

## Finite differences

::: exercise exr:bvp-fin-heat {level=2 kind=computation}
The heat that the pin of @eq:bvp-fin gives to the air must enter through its base. (a) Show from @eq:bvp-fin-exact that this heat is $kA\mu\theta_\mathrm{b}\tanh\mu L$, and that it is 0.304090 W for the pin of `Example_fin`. (b) From the grid of $n$ intervals, estimate it in two ways. First take the one-sided difference $kA(\theta_0 - \theta_1)/h$ at the base. Then add what the surface gives to the air, $\alpha P\theta$ along the pin, by the trapezoid rule. Do it for $n = 5$, 10 and 20. (c) Which estimate has an error of order $h$, and which of order $h^2$?
:::

::: exercise exr:bvp-fin-tip {level=2 kind=derivation}
A real tip gives some heat to the air: $-k\theta'(L) = \alpha\,\theta(L)$. (a) Show that the exact solution then has $\theta(L) = \theta_\mathrm{b}/(\cosh\mu L + (\alpha/k\mu)\sinh\mu L)$, and evaluate it for the pin of `Example_fin`. (b) Write the condition with the central difference and a ghost point. Show that the last row becomes $2\theta_{n-1} - (2 + \mu^2h^2 + 2h\alpha/k)\,\theta_n = 0$. (c) Change `Fin` and find the tip for $n = 5$, 10, 20 and 40. Is the error still of order $h^2$? How much cooler is the tip than an insulated one?
:::

::: exercise exr:bvp-fin-march {level=3 kind=computation}
The rounding of @sec:bvp-differences comes from storing $2 + \mu^2h^2$. Here is a way around it. (a) Let $\delta_i = \theta_i - \theta_{i-1}$. Show that @eq:bvp-fin-row says $\delta_i = \delta_{i+1} - \mu^2h^2\,\theta_i$, and that the ghost point gives $\delta_n = -\mu^2h^2\,\theta_n/2$. (b) The rows are linear. So start at the tip with $\theta_n = 1$, march to the base, and scale every value by $\theta_\mathrm{b}/\theta_0$. Program it. (c) Find the error of the tip for $n = 10$ to $10^6$, with $\mu^2 = 40$ per m$^2$, and compare with `Example_finRounding`. Why is no digit of $\mu^2h^2$ lost now? (d) The march is shooting from the tip. Why does it not suffer from a growing solution, as the harmonic well did?
:::

## Eigenvalues

::: exercise exr:bvp-count-hand {level=1 kind=computation}
Take the matrix of size 3 with 2 on the diagonal and $-1$ beside it, whose eigenvalues are 0.59, 2 and 3.41. (a) Count its negative pivots at $x = 3.5$. (b) At $x = 2$ the first pivot is zero. Follow `Count`, which replaces it by $10^{-300}$, and find the count. Which eigenvalues does it count? (c) Gershgorin's rule gives the bracket from 0 to 4. Take three steps of bisection for the lowest eigenvalue by hand.
:::

::: exercise exr:bvp-points-per-wave {level=2 kind=derivation}
(a) Let $p = 2/(kh)$ be the number of steps in a wavelength of level $k$ of the box. Show from @eq:bvp-box-exact that the ratio of the grid eigenvalue to the true one is $(\sin z/z)^2$ with $z = \pi/p$. (b) How many steps per wavelength give a level within 1 percent? Within 0.1 percent? (c) Which levels of the box on 10 points are within 1 percent? (d) A grid of 1000 points for a box: up to which level can you trust it to 1 percent?
:::

::: exercise exr:bvp-well-walls {level=2 kind=computation}
In `Example_tiltedWell` the grid ends at $\pm 10$ nm, where $\psi = 0$. (a) Move the ends to $\pm 15$ nm and keep the step 0.005 nm, with 5999 points. Find the three lowest eigenvalues in the field of 1.2 MV/cm. (b) Which of them stay, and which one moves? (c) Suppose the moving one behaves like a level of a box as wide as the grid, which goes as the inverse square of the width. Estimate its new value, and compare.
:::

::: exercise exr:bvp-red-shift {level=1 kind=context}
In the field of 1.2 MV/cm the lower level of the electron falls by 16.8 meV. (a) Find the energy of a photon of 450 nm, with $hc = 1239.84$ eV nm. (b) Lower it by 16.8 meV and find the new wavelength. By how many nanometres has the light moved? (c) The hole in its own well moves too. Does its shift add to that of the electron or take from it? Use the picture of the field pushing the two to opposite sides of the well.
:::
