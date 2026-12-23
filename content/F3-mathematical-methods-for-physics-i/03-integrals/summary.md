---
title: Summary
---

- A physical total, such as the work of a changing force, the mass of a rod or the charge on a wire, is a sum of small pieces. Cut the range into strips of the width $\Delta x$, take the value of the function in each strip, and add: $\sum f(x_i)\,\Delta x$. As the strips get narrower, the sum tends to the definite integral $\int_a^b f(x)\,\mathrm{d}x$.
- The integral is the area under the curve, with a sign: the parts below the axis count as negative. Its unit is the unit of the function times the unit of the variable.
- The area grows at the rate of the height: $\frac{\mathrm{d}}{\mathrm{d}x}\int_a^x f = f(x)$. So $\int_a^b f\,\mathrm{d}x = G(b) - G(a)$ for any $G$ with $G' = f$. The work to stretch a spring by $x$ is $\tfrac12 kx^2$. Check each antiderivative by its derivative.
- Set up an integral in words first. Choose an axis, and cut the body into pieces so small that the density is the same all through each one. Write the quantity of one piece, the element, as $\mathrm{d}m = \lambda\,\mathrm{d}x$. Then find the limits. The centre of mass is $\int x\,\mathrm{d}m/M$; for a uniform cone it is $\tfrac34$ of the way from the apex.
- Substitution is the chain rule backwards: change the variable, the element and the limits together. Integration by parts is the product rule backwards: $\int u\,\mathrm{d}v = [uv] - \int v\,\mathrm{d}u$. A table, or a program of computer algebra, gives most other integrals of physics.
- An improper integral runs to infinity, or past a point where the integrand grows without limit; it is the limit of integrals over finite ranges. $\int_1^\infty x^{-p}\,\mathrm{d}x$ is finite for $p > 1$ only. Gravity falls as $1/r^2$, so the work to escape the Earth is finite, $GMm/R$, and the escape speed is \qty{11.19}{km/s}. A divergent integral in physics most often means that the model left something out.
- The Gaussian integral $\int_{-\infty}^{\infty} e^{-x^2}\,\mathrm{d}x = \sqrt{\pi}$ follows from the square of the integral, cut into rings. In the normal distribution, 68.27, 95.45 and 99.73 percent of the readings fall within one, two and three standard deviations of the mean. The Maxwell distribution gives the speeds of molecules: \qty{422}{m/s} is the most likely speed of nitrogen at \qty{300}{K}.
- The midpoint, trapezoid and Simpson rules integrate any function, and any table of data. The errors of the first two fall as $h^2$, and that of Simpson's rule as $h^4$. Halve the step and compare, to estimate the error. The density of the U.S. Standard Atmosphere gives \qty{10356}{kg} of air above each square metre at sea level, 0.23 percent more than $p_0/g$ because gravity is weaker up high.
- The work of a rubber band needs no formula. The trapezoid rule on nine pairs of readings gives \qty{1.723}{J} on the way up and \qty{1.360}{J} on the way down. Each is uncertain by \qty{0.016}{J} for readings to the millimetre. The loop between the two curves, \qty{0.363}{J}, is the energy that one cycle leaves in the rubber as heat.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\int_a^b f(x)\,\mathrm{d}x$ | the definite integral of $f$ from $a$ to $b$ | @sec:itg-sums |
| $\Delta x$ | the width of a strip | @sec:itg-sums |
| $\mathrm{d}x$ | the width of a strip in the limit | @sec:itg-sums |
| $W$ | the work | @sec:itg-sums |
| $G$ | an antiderivative of $f$, with $G' = f$ | @sec:itg-sums |
| $\bar{f}$ | the mean of $f$ over an interval | @sec:itg-sums |
| $\lambda$ | the mass, or the charge, per unit length | @sec:itg-elements |
| $\mathrm{d}m$ | the mass element | @sec:itg-elements |
| $\mathrm{d}q$ | the charge element | @sec:itg-elements |
| $\rho$ | the density, mass per unit volume | @sec:itg-elements |
| $x_\text{cm}$ | the position of the centre of mass | @sec:itg-elements |
| $\tau$ | the mean life of a decay | @sec:itg-techniques |
| $v_\text{esc}$ | the escape speed | @sec:itg-improper |
| $p$ | the power in $x^{-p}$ | @sec:itg-improper |
| $\mu$ | the mean of a distribution | @sec:itg-gaussian |
| $\sigma$ | the standard deviation of a distribution | @sec:itg-gaussian |
| $p(x)$ | the normal distribution | @sec:itg-gaussian |
| $\operatorname{erf}$ | the error function | @sec:itg-gaussian |
| $f(v)$ | the distribution of molecular speeds | @sec:itg-gaussian |
| $v_\text{p}$ | the most likely speed | @sec:itg-gaussian |
| $\bar{v}$ | the mean speed | @sec:itg-gaussian |
| $v_\text{rms}$ | the root mean square speed | @sec:itg-gaussian |
| $h$ | the step of a numerical rule | @sec:itg-numerical |
| $M$ | the midpoint sum | @sec:itg-numerical |
| $T$ | the trapezoid sum | @sec:itg-numerical |
| $S$ | the Simpson sum | @sec:itg-numerical |
