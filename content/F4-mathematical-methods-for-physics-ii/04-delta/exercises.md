---
title: Exercises
---

## Impulse and the sifting rule

::: exercise exr:dlt-predict-check {level=1 kind=computation}
Go back to @fig:dlt-predict and to your prediction. The swing and its rider have the mass \qty{25}{kg}, and the period is \qty{3.0}{s}. (a) Find the impulse of each push. (b) Treat each push as a kick @eq:dlt-kick, and find the speed it gives the swing at rest and the amplitude of the swing that follows. (c) Which push gives the larger swing? Was your prediction right?
:::

::: exercise exr:dlt-sift-practice {level=1 kind=computation}
Compute (a) $\int_{-\infty}^{\infty}\sin x\,\delta(x - \pi/6)\,\mathrm{d}x$, (b) $\int_{-1}^{1}e^{x}\,\delta(x - 2)\,\mathrm{d}x$, (c) $\int_{-\infty}^{\infty}(x^3 + 1)\,\delta(x + 1)\,\mathrm{d}x$ and (d) $\int_{-\infty}^{\infty}e^{-x}\,\delta(2x - 1)\,\mathrm{d}x$.
:::

::: exercise exr:dlt-units {level=1 kind=computation}
(a) Give the units of $\delta(t)$ with $t$ in seconds, of $\delta(x)$ with $x$ in metres, of $\delta^3(\mathbf{r})$ and of $\delta(\omega)$ with $\omega$ in \unit{rad/s}. (b) A hammer gives a nail the impulse \qty{3.0}{N s} at $t = \qty{2.0}{s}$. Write the force as a delta, and check that both sides are in newtons. (c) A bead of \qty{2.0}{g} sits at $x = \qty{0.30}{m}$ on a thin rod. Write its mass per unit length.
:::

::: exercise exr:dlt-rect-average {level=2 kind=derivation}
How fast does a pulse of width $\varepsilon$ approach the delta? (a) Show that the rectangle of @eq:dlt-families gives $\int f\,\delta_\varepsilon\,\mathrm{d}x$ equal to the mean of $f$ over $|x| < \varepsilon/2$. (b) Expand $f$ in a Taylor series round $0$, and show that the mean is $f(0) + f''(0)\,\varepsilon^2/24$ to second order. (c) Do the same for the Gaussian, and find the factor in place of $1/24$. (d) Compare both with the numbers of @ex:dlt-sift-three for $f = \cos x$ and $\varepsilon = 0.3$. (e) Why does the Lorentzian fail this test?
:::

## Rules of the delta

::: exercise exr:dlt-scale-proof {level=2 kind=derivation}
(a) Prove @eq:dlt-scale for $a < 0$ by the change of variable $u = ax$, and say where the sign of $a$ goes. (b) Compute $\int_{-\infty}^{\infty}e^{x}\,\delta(4 - 2x)\,\mathrm{d}x$. (c) Show that @eq:dlt-scale is the case $g(x) = ax$ of @eq:dlt-composite.
:::

::: exercise exr:dlt-energy-shell {level=2 kind=computation}
Counting states of a fixed energy needs $\delta(E - p^2/2m)$ for a particle on a line. (a) Show that $\int f(p)\,\delta(E - p^2/2m)\,\mathrm{d}p = m[f(p_0) + f(-p_0)]/p_0$, with $p_0 = \sqrt{2mE}$. (b) Show that $\int\delta(E - p^2/2m)\,\mathrm{d}p = 2/v$, with $v$ the speed at the energy $E$. (c) Compute it for an electron of \qty{1.0}{eV}, and give its units.
:::

::: exercise exr:dlt-kinks {level=1 kind=computation}
(a) Write $|x|$ with the step, and find its first and second derivatives. (b) Do the same for $f(x) = \Theta(x)\,e^{-x}$. (c) Check (b) by integrating $f'$ over the whole line. @fig:dlt-exr-kinks draws both functions and their derivatives.
:::

::: figure fig:dlt-exr-kinks {fig=f4-04-exr-kinks width=1}
The functions of @exr:dlt-kinks. (a) $|x|$ (ink), its derivative $2\Theta(x) - 1$ (accent) and its second derivative, a delta of weight $2$ at $0$ (arrow). (b) $\Theta(x)\,e^{-x}$ (ink) and its derivative (accent): $-e^{-x}$ for $x > 0$, with a delta of weight $1$ at the jump (arrow).
:::

## Point sources

::: exercise exr:dlt-shell-charge {level=2 kind=computation}
A thin spherical shell of radius $R$ carries the charge $Q$ spread evenly over its surface. (a) Write its density as $\rho = \sigma\,\delta(r - R)$, and find $\sigma$ from the total charge. (b) Compute $\sigma$ for $Q = \qty{1.0}{nC}$ and $R = \qty{5.0}{cm}$. (c) Gauss's law makes the field jump by $\sigma/\varepsilon_0$ across the shell. Find the jump, and compare it with the field $Q/4\pi\varepsilon_0 R^2$ at the outer face of the shell. (d) Write the density of a plane sheet of charge per unit area $\sigma$ in the plane $z = 0$.
:::

::: exercise exr:dlt-yukawa {level=3 kind=derivation}
In a plasma or an electrolyte the potential of a point charge is screened: $\phi \propto e^{-r/\lambda}/r$, with the screening length $\lambda$. (a) Away from the origin, use $\nabla^2 f = (1/r)\,\mathrm{d}^2(rf)/\mathrm{d}r^2$ to find $\nabla^2(e^{-r/\lambda}/r)$. (b) Find the flux of the gradient of $e^{-r/\lambda}/r$ out of a sphere of radius $R$, and its limit as $R$ shrinks. (c) Conclude that $\nabla^2(e^{-r/\lambda}/r) = e^{-r/\lambda}/(\lambda^2 r) - 4\pi\,\delta^3(\mathbf{r})$. (d) Check (c) by the divergence theorem over a ball of radius $R$, for $\lambda = 1$. @fig:dlt-exr-yukawa compares the screened potential with $1/r$.
:::

::: figure fig:dlt-exr-yukawa {fig=f4-04-exr-yukawa width=1}
The screened potential of @exr:dlt-yukawa with $\lambda = 1$. (a) $e^{-r}/r$ (accent) and $1/r$ (dashed) against $r$: near the origin the two agree. (b) The flux of the gradient out of a sphere of radius $R$: $-4\pi(1 + R)\,e^{-R}$ (accent), which tends to $-4\pi$ (dashed) as $R$ shrinks, the weight of the delta.
:::

## The delta and the transform

::: exercise exr:dlt-rect-tap {level=2 kind=computation}
Model the tap of @ex:dlt-click by a rectangle of \qty{10}{N} for \qty{1.0}{ms}, with the same impulse \qty{0.010}{N s} as the half sine. (a) Write $|\tilde{F}|/J$ for the rectangle with Chapter 3. (b) Up to what frequency does it stay within $1\,\%$ of $J$? Compare with the half sine of @ex:dlt-click. (c) Compute $|\tilde{F}|/J$ at \qty{880}{Hz} for both shapes. Which one starts the note of the glass more strongly? @fig:dlt-exr-rect-tap draws both spectra.
:::

::: figure fig:dlt-exr-rect-tap {fig=f4-04-exr-rect-tap width=0.8}
The spectra of two taps of \qty{1.0}{ms} with the same impulse, $|\tilde{F}|/J$ against the frequency: a rectangle (ink) and half a sine (accent). The dashed line marks \qty{880}{Hz}.
:::

::: exercise exr:dlt-cos-squared {level=1 kind=computation}
(a) Use @eq:dlt-cosine and a constant to find the transform of $\cos^2\omega_0 t$. (b) Where are its lines, and what are their weights? (c) A lamp on the mains at \qty{50}{Hz} has the brightness $\propto\cos^2\omega_0 t$ with $\omega_0/2\pi = \qty{50}{Hz}$. At what frequency does it flicker?
:::

::: exercise exr:dlt-poisson {level=3 kind=derivation}
The comb gives a sum rule, the Poisson sum. (a) Integrate $f(t)$ times both sides of @eq:dlt-comb with $T_\mathrm{s} = 1$, and show that $\sum_n f(n) = \sum_m\tilde{f}(2\pi m)$. (b) Apply it to $f = e^{-t^2/2\sigma^2}$, and show that $\sum_n e^{-n^2/2\sigma^2} = \sigma\sqrt{2\pi}\sum_m e^{-2\pi^2\sigma^2m^2}$. (c) For $\sigma = 1$ and for $\sigma = 0.5$, how far is the sum of the samples from $\sigma\sqrt{2\pi}$? (d) What does this say about sampling a Gaussian once per unit? @fig:dlt-exr-poisson draws the case $\sigma = 0.5$.
:::

::: figure fig:dlt-exr-poisson {fig=f4-04-exr-poisson width=1}
The Poisson sum of @exr:dlt-poisson for $\sigma = 0.5$. (a) The Gaussian $e^{-t^2/2\sigma^2}$ (ink) and its samples at the whole numbers (dots), whose sum is $1.271342$. (b) Its transform $\sigma\sqrt{2\pi}\,e^{-\sigma^2\omega^2/2}$ (dashed) and the copies of it $2\pi$ apart, whose sum (accent) has the value $1.271342$ at $\omega = 0$ against $\sigma\sqrt{2\pi} = 1.253314$ for one copy.
:::
