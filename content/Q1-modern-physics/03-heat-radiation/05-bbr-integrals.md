---
title: Stefan's constant from Planck's law
---

Stefan's law and Wien's displacement law came from measurements, with constants $\sigma$ and $b$ that thermodynamics could not give (@sec:bbr-stefan-wien). Planck's law gives both from $h$, $k_\mathrm{B}$ and $c$. This section does the two calculations, an integral and a root, and counts the photons in a cavity.

## The total radiance

The exitance of a black body is $\pi$ times its radiance, summed over all frequencies (@sec:bbr-black-body):
$$
M = \pi\int_0^\infty B_\nu\,\mathrm{d}\nu = \frac{2\pi h}{c^2}\int_0^\infty\frac{\nu^3\,\mathrm{d}\nu}{e^{h\nu/(k_\mathrm{B}T)} - 1}.
$$
With $x = h\nu/(k_\mathrm{B}T)$, $\nu = (k_\mathrm{B}T/h)x$ and $\mathrm{d}\nu = (k_\mathrm{B}T/h)\,\mathrm{d}x$, so
$$
M = \frac{2\pi k_\mathrm{B}^4T^4}{h^3c^2}\int_0^\infty\frac{x^3\,\mathrm{d}x}{e^{x} - 1}.
$$ {#eq:bbr-total}
The temperature comes out of the integral as $T^4$. This is Stefan's law, now with a number in front, the area of @fig:bbr-integrand.

::: figure fig:bbr-integrand {fig=q1-03-integrand width=0.8 alt="A plot of x cubed over e to the x minus 1, from 0 to 1.6, against x from 0 to 12. The curve starts at 0, rises to a top of 1.42 at x = 2.82, marked by a dot and a vertical dotted line, and falls toward 0 by x = 12. The area under the curve is shaded and labelled pi to the 4 over 15 = 6.494."}
The integrand $x^3/(e^{x} - 1)$ against $x = h\nu/(k_\mathrm{B}T)$. The shaded area under the curve, out to infinity, is $\pi^4/15 = 6.494$. The peak is at $x = 2.821$, the peak of $B_\nu$.
:::

::: derivation der:bbr-zeta-four (The integral of x cubed over e to the x minus 1)
For $x > 0$, $1/(e^{x} - 1) = e^{-x}/(1 - e^{-x}) = \sum_{n=1}^{\infty}e^{-nx}$, a geometric series with the ratio $e^{-x} < 1$. All the terms are positive, so the sum and the integral can change places (math3:N1):
$$
\int_0^\infty\frac{x^3\,\mathrm{d}x}{e^{x} - 1} = \sum_{n=1}^{\infty}\int_0^\infty x^3e^{-nx}\,\mathrm{d}x = \sum_{n=1}^{\infty}\frac{6}{n^4} = 6\zeta(4) = \frac{\pi^4}{15}.
$$
The integral of $x^3e^{-nx}$ is $3!/n^4$, by three integrations by parts. Euler found the value $\zeta(4) = \sum 1/n^4 = \pi^4/90$.
:::

So $M = \sigma T^4$ with
$$
\sigma = \frac{2\pi^5k_\mathrm{B}^4}{15h^3c^2}.
$$ {#eq:bbr-sigma}
With the exact values of $h$, $k_\mathrm{B}$ and $c$ this is $\const{sigma}$, the value of @eq:bbr-stefan. Since 2019 the SI fixes $h$ and $k_\mathrm{B}$, so $\sigma$ is exact. Before 2019, $\sigma$ had the uncertainty of the measured $k_\mathrm{B}$. The energy density of the cavity is $u = 4M/c = aT^4$ with $a = 4\sigma/c = 8\pi^5k_\mathrm{B}^4/(15h^3c^3)$, the relation that Planck used in @ex:bbr-planck-numbers.

::: theorem thm:bbr-sigma (The Stefan-Boltzmann constant from Planck's law) {lean="none: the integral is a Lean target of Q1 with hasSum_zeta_four of Mathlib; it is not written yet"}
If the radiance of a black body is @eq:bbr-planck-nu at every frequency, then its exitance is $\sigma T^4$ with $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$.
:::

## The peaks

Wien's constant comes from the place of the peak, where the slope of the curve is zero. So the peak of $B_\lambda$ is where $\mathrm{d}B_\lambda/\mathrm{d}\lambda = 0$. With $x = hc/(\lambda k_\mathrm{B}T)$, @eq:bbr-planck-lambda is a constant times $x^5/(e^{x} - 1)$ at a fixed $T$. Its derivative with respect to $x$ is 0 when $5(e^{x} - 1) = x\,e^{x}$, or
$$
x = 5(1 - e^{-x}).
$$ {#eq:bbr-root-five}
For $B_\nu$, a constant times $x^3/(e^{x} - 1)$, the same steps give $x = 3(1 - e^{-x})$. Neither equation has a solution in closed form. Plot both sides, @fig:bbr-roots: the line $y = x$ meets the curve $5(1 - e^{-x})$ at $x = 0$ and at one point near 5.

::: figure fig:bbr-roots {fig=q1-03-roots width=0.8 alt="A plot of y against x, both from 0 to 6. A straight line y = x rises from the origin. Two curves, labelled 3 times 1 minus e to the minus x and 5 times 1 minus e to the minus x, start at the origin more steeply than the line and level off toward 3 and 5. Each curve crosses the line again at a dot: the lower curve at x = 2.821 and the upper curve at x = 4.965, with dotted vertical lines down to the x axis."}
The line $y = x$ and the curves $y = 3(1 - e^{-x})$ and $y = 5(1 - e^{-x})$. Each curve crosses the line at $x = 0$ and once more, at $2.821$ and $4.965$.
:::

::: example ex:bbr-newton-root (The root by Newton's method)
Solve $f(x) = x - 5(1 - e^{-x}) = 0$ by Newton's method from $x_0 = 5$, and find $b$.

With $f'(x) = 1 - 5e^{-x}$, each step is $x_{k+1} = x_k - f(x_k)/f'(x_k)$. The steps give 4.965136, 4.9651142 and 4.965114232. The number of correct digits about doubles at each step (math3:N1). Then $\lambda_\mathrm{max}T = hc/(4.965114\,k_\mathrm{B}) = \qty{2.897772e-3}{m K}$, which is $\const{b}$. For $x = 3(1 - e^{-x})$ the root is 2.821439, so $\nu_\mathrm{max} = 2.821439\,k_\mathrm{B}T/h = \qty{5.879e10}{Hz/K} \times T$.
:::

The two peaks are at different values of $x$, 4.965 and 2.821. This is why the peaks of $B_\lambda$ and $B_\nu$ fall at different wavelengths (@sec:bbr-stefan-wien). The ratio $4.965/2.821 = 1.760$ is the ratio 1.76 of @ex:bbr-cmb-peaks.

## Photons in a cavity

Chapter 4 shows that the energy of light comes in photons of the energy $h\nu$. The mean number of photons in a mode is then $\bar{\varepsilon}/(h\nu) = 1/(e^{h\nu/(k_\mathrm{B}T)} - 1)$, and the number of photons per unit volume is
$$
n = \int_0^\infty\frac{g(\nu)\,\mathrm{d}\nu}{e^{h\nu/(k_\mathrm{B}T)} - 1} = 8\pi\left(\frac{k_\mathrm{B}T}{hc}\right)^3\int_0^\infty\frac{x^2\,\mathrm{d}x}{e^{x} - 1} = 16\pi\zeta(3)\left(\frac{k_\mathrm{B}T}{hc}\right)^3,
$$ {#eq:bbr-photon-number}
with $\zeta(3) = 1.2021$; the integral is $2\zeta(3)$ by the steps of @der:bbr-zeta-four. The mean energy of a photon is $u/n = 2.701\,k_\mathrm{B}T$.

::: example ex:bbr-cmb-photons (Photons of the background in a thimble)
How many photons of the background radiation, at $T = \qty{2.72548}{K}$, are in $\qty{1}{cm^3}$?

$k_\mathrm{B}T/(hc) = \qty{189.43}{m^-1}$, and @eq:bbr-photon-number gives $n = \qty{4.107e8}{m^-3}$, or 411 photons in each cubic centimetre.
:::

::: check chk:bbr-integrals
1. By what factor does the number of photons per unit volume in a cavity grow when its temperature doubles?
2. Why do the equations for the two peaks differ only in the factor 5 or 3?
3. Write $\sigma$ in terms of $h$, $k_\mathrm{B}$ and $c$, and check its unit.
:::
