---
title: Dispersion and absorption
---

The response of a medium fixes how a light wave travels in it. The real part of the response sets the speed of the wave, and the imaginary part sets how fast the wave is absorbed. Causality ties the two parts together: both are values on the real axis of one function that is analytic in the lower half plane, and an integral round a closed path then gives each part from the other. This section derives the two integrals, the Kramers-Kronig relations, and reads from them why a material that bends light must absorb it somewhere.

## Absorption and the index

A force $F = \operatorname{Re}(\tilde F e^{i\omega t})$ on the oscillator of @sec:ctr-response moves it with the velocity $\operatorname{Re}(i\omega\chi\tilde F e^{i\omega t})$. Over a period the product of a force and a velocity, both written as real parts, has the mean $\tfrac{1}{2}\operatorname{Re}\bigl(\tilde F^*\,i\omega\chi\tilde F\bigr)$, so the mean power fed to the oscillator is
$$ \bar P = \frac{\omega}{2}\,|\tilde F|^2\operatorname{Re}(i\chi) = \frac{\omega}{2}\,\chi''(\omega)\,|\tilde F|^2 . $$ {#eq:ctr-absorbed-power}
A system that only takes energy from the drive has $\chi''(\omega) \ge 0$ for $\omega > 0$. Since $G$ is real, @eq:ctr-chi-from-g gives $\chi(-\omega) = \chi(\omega)^*$: the real part $\chi'$ is an even function of $\omega$ and $\chi''$ an odd one.

In a medium the field $E$ of a wave $e^{i\omega t}$ makes the polarization $\varepsilon_0\chi E$, with a response $\chi$ of the same form, @eq:ctr-opening-response. The wave goes as $e^{i(\omega t - kz)}$ with $k = (\omega/c)\sqrt{1 + \chi}$. Write
$$ \sqrt{1 + \chi(\omega)} = n(\omega) - i\kappa(\omega) . $$ {#eq:ctr-index}
The wave becomes $e^{i\omega(t - nz/c)}\,e^{-\kappa\omega z/c}$: it travels with the speed $c/n$, so $n$ is the refractive index, and its amplitude falls by the factor $e$ in the distance $c/(\kappa\omega) = \lambda/(2\pi\kappa)$, where $\lambda$ is the wavelength in vacuum. The extinction index $\kappa$ is positive where $\chi'' > 0$. Panel (b) of @fig:ctr-opening shows $n$ and $\kappa$ of a model medium.

## The Kramers-Kronig relations

Fix a real $\omega$ and integrate $\chi(\omega')/(\omega' - \omega)$ round the path of @fig:ctr-kk-path. The path runs along the real axis from $-R$ to $R$, steps round the point $\omega$ on a small half circle of radius $\varepsilon$ below it, and comes back on a large half circle through the lower half plane. Inside the path the integrand is analytic, since $\chi$ is analytic in the lower half plane and the point $\omega' = \omega$ lies above the small half circle, outside. So the integral round the path is zero. On the large half circle the integrand falls faster than $1/R$, and its part goes to zero. On the small half circle, $\omega' = \omega + \varepsilon e^{i\theta}$ with $\theta$ from $\pi$ to $2\pi$, the integrand is close to $\chi(\omega)/(\varepsilon e^{i\theta})$ and $\mathrm{d}\omega' = i\varepsilon e^{i\theta}\,\mathrm{d}\theta$, so its part is $i\pi\chi(\omega)$, half of a full turn round a simple pole. What is left of the real axis, as $\varepsilon$ goes to zero, is the *principal value*
$$ \mathrm{P}\!\int_{-\infty}^{\infty} f(\omega')\,\mathrm{d}\omega' = \lim_{\varepsilon \to 0}\Bigl(\int_{-\infty}^{\omega - \varepsilon} + \int_{\omega + \varepsilon}^{\infty}\Bigr) f(\omega')\,\mathrm{d}\omega' , $$
in which the large positive and negative values of the integrand on the two sides of $\omega$ cancel. So $\mathrm{P}\!\int\chi(\omega')/(\omega' - \omega)\,\mathrm{d}\omega' + i\pi\chi(\omega) = 0$, or
$$ \chi(\omega) = \frac{i}{\pi}\,\mathrm{P}\!\int_{-\infty}^{\infty}\frac{\chi(\omega')}{\omega' - \omega}\,\mathrm{d}\omega' . $$ {#eq:ctr-hilbert}
The values of $\chi$ on the real axis fix themselves. With $\chi = \chi' - i\chi''$, the real and the imaginary parts of @eq:ctr-hilbert are the **Kramers-Kronig relations**
$$ \chi'(\omega) = \frac{1}{\pi}\,\mathrm{P}\!\int_{-\infty}^{\infty}\frac{\chi''(\omega')}{\omega' - \omega}\,\mathrm{d}\omega' , \qquad \chi''(\omega) = -\frac{1}{\pi}\,\mathrm{P}\!\int_{-\infty}^{\infty}\frac{\chi'(\omega')}{\omega' - \omega}\,\mathrm{d}\omega' . $$ {#eq:ctr-kk}
The absorption at all frequencies gives the real part at each frequency, and the other way round. In the language of math3:N8, $\chi'$ and $\chi''$ are Hilbert transforms of each other. Since $\chi''$ is odd, the part of the first integral from $-\infty$ to $0$ equals $\int_0^\infty\chi''(\omega')/(\omega' + \omega)\,\mathrm{d}\omega'$, and the two parts add up to an integral over the measured frequencies only:
$$ \chi'(\omega) = \frac{2}{\pi}\,\mathrm{P}\!\int_0^{\infty}\frac{\omega'\chi''(\omega')}{\omega'^2 - \omega^2}\,\mathrm{d}\omega' . $$ {#eq:ctr-kk-even}

::: figure fig:ctr-kk-path {fig=f4-02-kk-path width=0.8}
The path of the Kramers-Kronig relations in the plane of a complex $\omega'$: the real axis from $-R$ to $R$, a small half circle of radius $\varepsilon$ below the point $\omega$ (hollow), and a large half circle back through the lower half plane (accent, clockwise). The poles of $\chi$ (dots) lie above the axis, outside the path.
:::

## The index from the absorption

The argument uses only two facts about $\chi$: it is analytic in the lower half plane, and it goes to zero as $|\omega|$ grows. For a medium that only absorbs, $1 + \chi$ has no zero in the lower half plane [@landau1984], so $n - 1 - i\kappa = \sqrt{1 + \chi} - 1$ has both properties too, and the same steps give
$$ n(\omega) - 1 = \frac{2}{\pi}\,\mathrm{P}\!\int_0^{\infty}\frac{\omega'\kappa(\omega')}{\omega'^2 - \omega^2}\,\mathrm{d}\omega' . $$ {#eq:ctr-kk-index}
Read the weight $1/(\omega'^2 - \omega^2)$. Absorption at frequencies above $\omega$ raises the index at $\omega$, and absorption below lowers it. Glass absorbs strongly in the ultraviolet, above the visible, so its index is above 1 and grows toward the blue, as the prism of @fig:ctr-opening shows. Above the line of the model medium the index falls below 1. And if $\kappa$ were zero at every frequency, $n$ would be 1 at every frequency: a material that bends light must absorb it somewhere (@fig:ctr-kk-lorentz).

::: figure fig:ctr-kk-lorentz {fig=f4-02-kk-lorentz width=1 interactive=kramers-kronig}
(a) The line of the model medium of @fig:ctr-opening, with $\omega_\mathrm{p} = 0.6\,\omega_0$ and $\gamma = 0.05\,\omega_0$: $\chi''$ (accent) and $\chi'$ (ink) against $\omega/\omega_0$, and the values of $\chi'$ computed from $\chi''$ only, with @eq:ctr-kk-even (dots). (b) Its index $n$ (ink) and the narrow-line estimate of @ex:ctr-model-index (dashed) against $\omega/\omega_0$; the dots mark $\omega = 0.5\,\omega_0$ and $2\,\omega_0$. In the moving figure, the sliders set the centre, width and strength of the absorption band, and the index that causality requires follows.
:::

## A narrow line and the sum rule

Let $\chi''$ be large only in a narrow band round $\omega_0$. For $\omega$ well away from the band, $\omega'^2 - \omega^2$ is close to $\omega_0^2 - \omega^2$ across the band, and @eq:ctr-kk-even becomes
$$ \chi'(\omega) \approx \frac{2}{\pi}\,\frac{S}{\omega_0^2 - \omega^2} , \qquad S = \int_0^{\infty}\omega'\chi''(\omega')\,\mathrm{d}\omega' . $$ {#eq:ctr-narrow-line}
Below the line $\chi'$ is positive, above it negative, and the line acts only through its strength $S$. For $\omega$ far above every line, @eq:ctr-kk-even gives $\chi' \approx -(2/\pi\omega^2)\int_0^\infty\omega'\chi''\,\mathrm{d}\omega'$. There each charge moves as a free charge, whose response is the limit $-\omega_\mathrm{p}^2/\omega^2$ of @eq:ctr-opening-response. The two limits agree only if
$$ \int_0^{\infty}\omega'\chi''(\omega')\,\mathrm{d}\omega' = \frac{\pi}{2}\,\omega_\mathrm{p}^2 . $$ {#eq:ctr-sum-rule}
This is the *sum rule*: the frequency-weighted area under the absorption is set by $\omega_\mathrm{p}$, which measures how many charges there are, and not by the damping. A larger $\gamma$ makes the line lower and wider with the same weighted area (@fig:ctr-sum-rule). @exr:ctr-sum-rule-residues derives it for the oscillator by residues. Since $n - 1 \approx \chi/2$ when $\chi$ is small, the extinction index obeys $\int_0^\infty\omega'\kappa\,\mathrm{d}\omega' = (\pi/4)\,\omega_\mathrm{p}^2$; the lab of @sec:ctr-water-lab uses it to count the electrons of water that its table of $\kappa$ holds.

::: figure fig:ctr-sum-rule {fig=f4-02-sum-rule width=1}
Lines of the same strength, $\omega_\mathrm{p} = 0.6\,\omega_0$, with $\gamma = 0.02\,\omega_0$ (solid), $0.05\,\omega_0$ (dashed) and $0.15\,\omega_0$ (dotted). (a) $\chi''$ against $\omega/\omega_0$; the peaks, $9.0$, $3.6$ and $1.2$, are cut off at 4. (b) The weighted area up to $\omega$, $\int_0^\omega\omega'\chi''\,\mathrm{d}\omega'$, as a fraction of $(\pi/2)\,\omega_\mathrm{p}^2$; all three reach 1, the wider lines more slowly.
:::

::: example ex:ctr-model-index (The index below and above a line)
The model medium of @fig:ctr-opening has one absorption line at $\omega_0$, narrow compared with $\omega_0$, and $\omega_\mathrm{p} = 0.6\,\omega_0$. Use the Kramers-Kronig relation and the sum rule to find its index at $\omega = 0.5\,\omega_0$ and at $2\,\omega_0$, and compare with the full model, $\gamma = 0.05\,\omega_0$.

*Estimate.* At $0.5\,\omega_0$ the line is above the frequency and raises the index; $\chi$ should be of the order of $\omega_\mathrm{p}^2/\omega_0^2 = 0.36$, so $n$ near $\sqrt{1.36} = 1.17$. At $2\,\omega_0$ the line is below and lowers it, to a little under 1.

*Solution.* By @eq:ctr-sum-rule, $S = (\pi/2)\,\omega_\mathrm{p}^2$, and @eq:ctr-narrow-line gives $\chi' = \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$. At $0.5\,\omega_0$, $\chi' = 0.36/0.75 = 0.48$ and $n = \sqrt{1.48} = 1.216553$, with $\chi''$ small enough to leave out. At $2\,\omega_0$, $\chi' = 0.36/(1 - 4) = -0.12$ and $n = \sqrt{0.88} = 0.938083$, below 1.

*Check.* The full model @eq:ctr-opening-response gives $\chi = 0.477876 - 0.031858\,i$ at $0.5\,\omega_0$, so $n - i\kappa = \sqrt{1 + \chi}$ has $n = 1.215750$ and $\kappa = 0.013102$. At $2\,\omega_0$ it gives $\chi = -0.119469 - 0.007965\,i$ and $n = 0.938376$. The estimates differ by $0.0008$ and $0.0003$, an effect of the width of the line. An index below 1 means a phase speed $c/n$ above $c$. This breaks no law: the front of a signal travels at $c$, because @eq:ctr-kk-index makes $n \to 1$ at high frequency, and the phase of a steady wave carries no signal.
:::

::: check chk:ctr-kramers-kronig
1. Compute $\mathrm{P}\!\int_0^3\mathrm{d}x/(x - 1)$.
2. A medium has one narrow absorption line in the ultraviolet and nothing else. Is its index in the visible above or below 1? Does it grow or fall toward the blue?
3. Write the mean power absorbed by the oscillator of @ex:ctr-kick, driven by $\tilde F = \qty{0.10}{N}$ at $\omega = \omega_0$, with @eq:ctr-oscillator-parts.
4. A line keeps its strength while its damping doubles. What happens to its peak value of $\chi''$, and to $\chi'$ far from the line?
:::
