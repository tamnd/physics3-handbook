---
title: Exercises
---

## Bisection

::: exercise exr:rts-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) How many halvings take a bracket of length $\pi$ down to $10^{-12}$? (b) A method doubles the number of correct digits at each step, starting with one. How many steps does it need for 15? (c) Can Newton's method jump between two points for ever? Give the example of @sec:rts-newton.
:::

::: exercise exr:rts-steps {level=1 kind=computation}
(a) A root lies in $[0, 100]$, and you want a bracket no longer than $5 \times 10^{-5}$. How many halvings does bisection need? If each evaluation of $f$ is a simulation that runs for an hour, how long does the search take, counting the two ends? (b) A root near $10^{6}$ lies in $[0, 2 \times 10^{6}]$. Find the gap between `float64` numbers near $10^{6}$. How many halvings reach the tolerance $4\epsilon_\mathrm{m}\lvert r \rvert$ of @sec:rts-bisection? (c) Why would a tolerance of $10^{-12}$ in (b) add only a few evaluations to the run of `Bisect`? What would it then say about the answer?
:::

## Newton's method

::: exercise exr:rts-reciprocal {level=2 kind=derivation}
Early computers had no circuit for division, and some found $1/a$ by Newton's method on $f(x) = 1/x - a$. (a) Show that the Newton step is $x_{n+1} = x_n(2 - a x_n)$, which uses no division. (b) Let $r_n = 1 - a x_n$. Show that $r_{n+1} = r_n^2$ exactly. (c) For which starts $x_0$ does the method converge, if $a > 0$? (d) Take $a = 3$ and $x_0 = 0.3$. Give $r_n$ for the first four steps, and say after which step the result is right to the last bit of `float64`.
:::

::: exercise exr:rts-kepler-july {level=2 kind=computation}
Use the orbit of Encke from `kepler.go` for 1 July 2026, the Julian date 2461222.5. (a) Find the mean anomaly in degrees and its value $M$ in radians reduced to $[-\pi, \pi]$. (b) Run Newton's method on @eq:rts-kepler-f from $E_0 = -\pi$, and give the guesses and their errors. Check the ratio $e_3/e_2^2$ against $C = f''(r)/(2f'(r))$. (c) Find the distance $r = a(1 - e\cos E)$ and the true anomaly $\nu$ from $\tan(\nu/2) = \sqrt{(1 + e)/(1 - e)}\,\tan(E/2)$. Is the comet moving towards the Sun or away from it, and how many days is it from perihelion?
:::

::: exercise exr:rts-multiple {level=2 kind=derivation}
Let $f(x) = (x - r)^m g(x)$ with a whole number $m \ge 2$, where $g$ has a continuous derivative and $g(r) \ne 0$. The root $r$ then has the multiplicity $m$. (a) Show that the Newton step gives $e_{n+1}/e_n \to 1 - 1/m$. So the convergence is linear. (b) Show that the step $x_{n+1} = x_n - m f(x_n)/f'(x_n)$ gives $e_{n+1}/e_n \to 0$. (c) For which $m$ can bisection find the root? Test your answer on $(x - 1)^2$ and $(x - 1)^3$.
:::

## The secant method

::: exercise exr:rts-orders {level=2 kind=computation}
If $\lvert e_{n+1} \rvert = A\lvert e_n \rvert^p$, then $p$ is close to $\ln\lvert e_{n+1}/e_n \rvert / \ln\lvert e_n/e_{n-1} \rvert$. (a) Apply this to the secant errors $5.08 \times 10^{-4}$, $3.97 \times 10^{-6}$, $1.46 \times 10^{-9}$ and $4.3 \times 10^{-15}$ of @sec:rts-secant, and to the Newton errors $4.947 \times 10^{-4}$, $1.774 \times 10^{-7}$ and $2.276 \times 10^{-14}$ of @sec:rts-newton. (b) Let the derivative cost $w$ times as much as $f$. Show that Newton's order per evaluation is $2^{1/(1 + w)}$. Below which $w$ does Newton beat the secant method per evaluation?
:::

::: exercise exr:rts-secant-law {level=3 kind=derivation}
This exercise derives the error law @eq:rts-secant-error of the secant method. Write $e_n = x_n - r$. For distinct points use the divided differences $f[a, b] = (f(b) - f(a))/(b - a)$ and $f[a, b, c] = (f[b, c] - f[a, b])/(c - a)$. Assume that $x_{n-1}$, $x_n$ and $r$ are distinct. (a) Show that $f(x_n) = f[x_n, r]\, e_n$. (b) Write the secant step @eq:rts-secant as $x_{n+1} = x_n - f(x_n)/f[x_{n-1}, x_n]$. Subtract $r$ and show that $e_{n+1} = e_n\,(f[x_{n-1}, x_n] - f[x_n, r])/f[x_{n-1}, x_n]$. (c) Show that the difference in the numerator equals $f[r, x_n, x_{n-1}]\, e_{n-1}$, so that $e_{n+1} = \dfrac{f[r, x_n, x_{n-1}]}{f[x_{n-1}, x_n]}\, e_n e_{n-1}$ holds exactly. (d) Let $f''$ be continuous near $r$ and $f'(r) \ne 0$. Show that $f[a, b, c] = f''(\eta)/2$ for some $\eta$ between the least and the largest of $a$, $b$ and $c$. Then show that the factor in (c) tends to $C = f''(r)/(2f'(r))$ as $x_{n-1}$ and $x_n$ approach $r$.
:::

::: exercise exr:rts-beam {level=2 kind=computation}
A ruler clamped at one end and free at the other vibrates in modes. For a ruler of length $L$, the mode $n$ has $kL = x_n$, where $x_n$ is the root $n$ of $\cos x \cosh x + 1 = 0$. The frequency grows as $x_n^2$. (a) Write a function that steps along $[0, 12]$ with the step 0.5, finds the intervals where $f$ changes sign, and calls `Safe` on each. Give the first four roots. (b) Show that for large $x$ the roots approach $(2n - 1)\pi/2$, and compare. (c) What is the ratio of the second frequency to the first? (d) A step of 2 still finds all four roots here. Why can a step that is too large miss two roots of a function, and how would you choose the step?
:::

## Minima

::: exercise exr:rts-golden-ratio {level=2 kind=derivation}
(a) A bracket $[0, 1]$ has its inner points at $1 - r$ and $r$, with $\tfrac12 < r < 1$. The part $[r, 1]$ is dropped. Show that the old point $1 - r$ is at a place that the same rule picks in the new bracket only if $r^2 = 1 - r$. (b) How many steps of the golden section take a bracket of length 1 down to $10^{-8}$? How many evaluations is that, and how many would bisection of a root need? Compare with the run of `Golden` in @sec:rts-minima. (c) Why is a tolerance of $10^{-12}$ no better than $10^{-8}$ for the minimum of the Lennard-Jones potential?
:::

## Roots in physics

::: exercise exr:rts-wien-frequency {level=2 kind=computation}
Per unit of frequency, Planck's law reads $u_\nu = (8\pi h\nu^3/c^3)/(e^{h\nu/(kT)} - 1)$. (a) With $x = h\nu/(kT)$, show that the peak of $u_\nu$ satisfies $x = 3(1 - e^{-x})$. (b) Find the root other than 0 with `Bisect` or `Newton`, and give $\nu_\mathrm{max}/T$ in Hz/K. (c) Show that $\lambda_\mathrm{max}\nu_\mathrm{max} = 0.568\,c$ at the same temperature, where $\lambda_\mathrm{max}$ is the peak of @eq:rts-wien. Why is it not $c$?
:::

::: exercise exr:rts-l2 {level=2 kind=computation}
The point L2 lies on the line from the Sun through the Earth, beyond the Earth, at a distance $r$ from it. The James Webb Space Telescope orbits near it. (a) In the units of @sec:rts-physics, show that the balance there is $(1 - \mu)/(1 + r)^2 + \mu/r^2 - (1 - \mu + r) = 0$. (b) Show that Hill's estimate @eq:rts-hill holds for L2 as well. (c) Solve the balance with `Safe` on $[r_\mathrm{H}/2, 2r_\mathrm{H}]$ for $\mu = 3.040423 \times 10^{-6}$, and give the distance in km. Is L2 nearer or farther than Hill's estimate, and L1?
:::

::: exercise exr:rts-well-count {level=2 kind=derivation}
(a) Show from @eq:rts-well-smooth that a finite well has at least one even level, however small $z_0$ is. (b) Show that the well has $\lceil 2z_0/\pi \rceil$ levels. (c) For $z_0 = 0.5$, find the level and say how far below the rim it lies, as a fraction of $V_0$. (d) How deep must the well of @sec:rts-physics, 1.00 nm wide, be to hold a second level? Compare with the lowest level of the infinite well of the same width.
:::
