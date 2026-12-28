---
title: Exercises
---

## The trapezoid and Simpson rules

::: exercise exr:qdr-predict-check {level=1 kind=context}
Return to your predictions at the start of the chapter. (a) What is the error of the trapezoid rule for $\int_0^\pi \sin x\,\mathrm{d}x$ with 8 panels? Which law gives it? (b) For $\int_0^{2\pi} e^{\cos x}\,\mathrm{d}x$ with 8 panels, which rule is better, and by how much? (c) After how long does an offset of 0.01 m/s² move the computed position by 1 m?
:::

::: exercise exr:qdr-midpoint-simpson {level=2 kind=derivation}
The midpoint rule $M(h)$ takes the value at the middle of each panel, times $h$. (a) Use the expansion of @sec:qdr-trapezoid to show that one panel of the midpoint rule has the error $-h^3 f''(m)/24$, up to a term in $h^5$. (b) Show that $(2M(h) + T(h))/3$ cancels the term in $h^3$. (c) Show that it is Simpson's rule with the step $h/2$.
:::

::: exercise exr:qdr-simpson-estimate {level=1 kind=computation}
(a) Show, as for @eq:qdr-two-step, that the error of $S(h/2)$ is close to $(S(h) - S(h/2))/15$. (b) Simpson's rule gives 2.0045598 with 4 panels and 2.0002692 with 8 panels for $\int_0^\pi \sin x\,\mathrm{d}x$. Estimate the error of the second, and compare with the true error.
:::

::: exercise exr:qdr-root {level=2 kind=computation}
Take $\int_0^1 \sqrt{x}\,\mathrm{d}x = \tfrac23$. The trapezoid rule has the errors $-2.338 \times 10^{-2}$, $-8.536 \times 10^{-3}$, $-3.085 \times 10^{-3}$ and $-1.108 \times 10^{-3}$ with 4, 8, 16 and 32 panels. (a) Find the ratios of successive errors. Which power of $h$ do they suggest? (b) Why does @eq:qdr-trapezoid-error not apply? (c) Substitute $x = u^2$. Show that the integral becomes $\int_0^1 2u^2\,\mathrm{d}u$, and that Simpson's rule with 2 panels gives it exactly.
:::

## Romberg's table and Gauss rules

::: exercise exr:qdr-romberg-exp {level=1 kind=computation}
For $\int_0^1 e^x\,\mathrm{d}x = e - 1$, the trapezoid rule gives 1.8591409, 1.7539311 and 1.7272219 with 1, 2 and 4 panels. (a) Build the three rows of Romberg's table by @eq:qdr-romberg. (b) Give the error of each entry of the last row. (c) How many values of $e^x$ did the table use?
:::

::: exercise exr:qdr-periodic {level=3 kind=derivation}
(a) Show that the trapezoid rule with $n$ panels over $[0, 2\pi]$ integrates $\cos m\theta$ exactly, unless $m$ is a nonzero multiple of $n$. For such $m$, show that it gives $2\pi$ in place of 0. (b) The Fourier series $e^{\cos\theta} = I_0(1) + 2\sum_{m \ge 1} I_m(1)\cos m\theta$ holds for every $\theta$. Show that the trapezoid rule for $Z$ has the error $4\pi\bigl(I_n(1) + I_{2n}(1) + \dots\bigr)$. (c) With $I_4(1) = 0.0027371$ and $I_8(1) = 9.9606 \times 10^{-8}$, compare with the errors in @sec:qdr-romberg.
:::

::: exercise exr:qdr-gauss-three {level=2 kind=derivation}
(a) Find the three-point Gauss rule on $[-1, 1]$ from the conditions that it be exact for $1, t, \dots, t^5$. Assume a symmetric rule, with the nodes $0$ and $\pm t_1$. (b) Check that the nodes are the roots of $P_3 = (5t^3 - 3t)/2$. (c) What does the rule give for $\int_{-1}^1 t^6\,\mathrm{d}t$, and what is its error?
:::

::: exercise exr:qdr-gauss-exp {level=2 kind=computation}
(a) Map the two-point Gauss rule to $[0, 1]$ and use it for $\int_0^1 e^x\,\mathrm{d}x$. (b) Compare its error with the bounds from @eq:qdr-gauss-error, using $1 \le e^\xi \le e$. (c) Simpson's rule with 2 panels uses three values. Which rule is better, and why does it use fewer values?
:::

## Infinite integrands and data

::: exercise exr:qdr-small-swing {level=2 kind=derivation}
(a) For small $k$, expand the integrand of @eq:qdr-pendulum-smooth to the term in $k^2$. Show that $P/P_0 \approx 1 + k^2/4$. (b) Show that this is close to $1 + \theta_0^2/16$ for a small $\theta_0$. (c) The exact ratio is 1.017409 at 30° and 2.439363 at 170°. How well does $1 + \theta_0^2/16$ do at each?
:::

::: exercise exr:qdr-tail {level=2 kind=derivation}
(a) Integrate by parts three times to show that $\int_L^\infty x^3 e^{-x}\,\mathrm{d}x = (L^3 + 3L^2 + 6L + 6)e^{-L}$. (b) Why is this close to the tail of @eq:qdr-planck for large $L$? Is it larger or smaller than the tail? (c) Where must the interval be cut for a tail below $10^{-6}$ of the integral?
:::

::: exercise exr:qdr-offset-budget {level=2 kind=context}
In the lab of @sec:qdr-phone-lab, the window lasts 0.75 s, and the offset is measured from 3.25 s of readings at rest. (a) If the offset had not been subtracted, what would the window give for the distance? Would it agree with the ruler? (b) Use @eq:qdr-drift-ratio. How long must the phone rest for the residual offset to drift as much as the noise? (c) A long push lasts 3 s, with the same rest of 3.25 s. Find $u(x)$ from @eq:qdr-offset-drift and @eq:qdr-noise-x.
:::

::: exercise exr:qdr-noise-density {level=3 kind=derivation}
An accelerometer that reads $n$ times as often averages over a time $n$ times shorter. Its noise then has the standard deviation $\sigma = \sigma_1/\sqrt{\Delta t}$, where $\sigma_1$ is a property of the sensor. (a) Show that $\sigma_v$ and $\sigma_x$ from @eq:qdr-noise-v and @eq:qdr-noise-x then do not depend on $\Delta t$. (b) Find $\sigma_1$ for the phone of the lab, in $\mathrm{m/s^{3/2}}$. (c) What does this say about the misconception that more readings always help?
:::
