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

## Wells

::: exercise exr:bvp-jump-width {level=2 kind=computation}
In `Example_tiltedWell` without the field the grid points at $\pm 1.5$ nm fall on the walls, where the program takes $V = 0$. (a) Explain why the grid then sees a well narrower by about $h$. (b) The matching condition gives $\mathrm{d}E/\mathrm{d}w = -0.049$ eV/nm for the lower level and $-0.135$ eV/nm for the upper. Estimate the errors of both levels for $h = 0.005$ nm, and compare them with the 0.2 and 0.7 meV of @sec:bvp-eigen. (c) Give the wall points the mean value $-0.25$ eV instead, and find the two levels. By what factor do the errors fall? Compare with the errors that `Example_jump` prints, scaled by $h^2$.
:::

::: exercise exr:bvp-harmonic-p4 {level=2 kind=derivation}
(a) The first excited state of the harmonic well is $\psi_1 = \sqrt 2\,\pi^{-1/4}\,x\,e^{-x^2/2}$. Show that $\int\psi_1''^2\,\mathrm{d}x = 15/4$, so that @eq:bvp-level-error gives the error $-5h^2/16$. You need $\int x^{2k}e^{-x^2}\mathrm{d}x = \sqrt\pi\,(2k - 1)(2k - 3)\cdots 1/2^k$. (b) Change `Example_harmonicGrid` to print the errors of the four lowest levels for $h = 0.1$ and $0.05$, and compare them with $-(h^2/16)(2n^2 + 2n + 1)$. (c) What step gives level 3 with an error below $5 \times 10^{-7}$, without Richardson's step?
:::

::: exercise exr:bvp-quartic-scale {level=2 kind=derivation}
(a) Put $x = s u$ in $-\psi'' + \lambda x^4\psi = \varepsilon\psi$, with $s = \lambda^{-1/6}$. Show that the levels are $\lambda^{1/3}\varepsilon_n$, where $\varepsilon_n$ are the levels for $\lambda = 1$. (b) An electron with its free mass, $\hbar^2/2m = 0.0381$ eV nm$^2$, moves in $V = a x^4$ with $a = 1$ eV/nm$^4$. Find its two lowest levels in eV from those of `Example_quartic`. (c) For large $n$, @eq:bvp-quartic-wkb makes the levels grow as $(n + \tfrac12)^{4/3}$. Compare $\varepsilon_3/\varepsilon_2$ with $(3.5/2.5)^{4/3}$.
:::

::: exercise exr:bvp-spurious-airy {level=3 kind=computation}
In `Example_spurious` the two lowest states sit in the corner between the end of the grid at $z_0 = -10$ nm, where $\psi = 0$, and the potential $V = Fz$ that rises from it, with $F = 0.12$ eV/nm. That corner is a triangular well, whose levels are $E_n = Fz_0 + a_n (cF^2)^{1/3}$, with the zeros $a_1 = 2.33811$ and $a_2 = 4.08795$ of the Airy function and $c = 0.2117$ eV nm$^2$. (a) Evaluate both levels and compare them with $-0.8610$ and $-0.6073$ eV. (b) Move the end to $-15$ nm, keep the step 0.005 nm, and find the four lowest eigenvalues and their $\langle z \rangle$. Which ones does the formula predict? (c) Why does the formula hold so well, although the square well lies only 8.5 nm from the end?
:::

## Beams and rulers

::: exercise exr:bvp-beam-roots {level=2 kind=derivation}
(a) Check that $(\cosh bx - \cos bx)/2b^2$ and $(\sinh bx - \sin bx)/2b^3$ solve @eq:bvp-beam with the starts of `BeamEnd`, and derive @eq:bvp-beam-exact from their second and third derivatives at $x = 1$. (b) For large $b$, $\cos b = -1/\cosh b \approx -2e^{-b}$. Put $b = (k - \tfrac12)\pi + \epsilon$ and show that $\epsilon \approx 2(-1)^{k+1}e^{-(k - 1/2)\pi}$. (c) Evaluate $\epsilon$ for $k = 3$ and 4 and compare with the roots of `Example_beam`.
:::

::: exercise exr:bvp-tuning-fork {level=1 kind=context}
Each prong of a tuning fork vibrates like a beam clamped at the stem. (a) A steel fork has prongs 5.0 mm thick in the direction of the motion, with $E = 200$ GPa and $\rho = 7850$ kg/m$^3$. How long must the prongs be for 440 Hz? (b) Struck hard, a fork gives a short high "clang" before the pure tone. At what frequency do you expect it? (c) Why does a fork for a lower note have longer prongs, and how much longer for 220 Hz?
:::

::: exercise exr:bvp-ruler-origin {level=2 kind=computation}
Take the simulated readings of `Example_rulerLab`. (a) Fit $1/\sqrt f = L/\sqrt K$, a line through the origin, by least squares, and find $K$. Print the misses of this fit in percent for each length. What pattern do they show? (b) Predict the tone at $L = 20$ cm from this fit and from the fit with $\delta$. (c) By how many percent does a clamp offset of 0.44 cm lower the tone at 20 cm? Why does it matter less there than at 5 cm?
:::
