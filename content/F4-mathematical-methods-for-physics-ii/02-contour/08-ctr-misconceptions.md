---
title: Misconceptions
---

Six wrong ideas about integrals in the complex plane and about causal responses are common. Each one below comes with the evidence against it.

::: misconception mis:ctr-closed-zero (An integral round a closed path is always zero)
Cauchy's theorem needs $f$ to be analytic on the path and at every point inside it (@sec:ctr-paths). The function $1/z$ is analytic everywhere but at $0$, and round a circle about $0$ its integral is $2\pi i$, for every radius. Round a closed path the integral is zero when no pole lies inside, and $2\pi i$ times the sum of the residues inside when some do (@sec:ctr-residues). In a flow, the same integral gives the circulation and the flux of a vortex or a source inside the path.
:::

::: misconception mis:ctr-residue-value (The residue is the value of the function at the pole)
At a pole the function has no value; it grows without bound. The residue is one coefficient of its Laurent series, the coefficient $a_{-1}$ of $1/(z - z_0)$ (@sec:ctr-laurent). For $e^{iz}/(z^2 + a^2)$ the residue at $ia$ is $-ie^{-a}/(2a)$, a finite number, while the function itself is infinite there. The function $1/(z - 1)^2$ has a pole at $1$ with the residue $0$, and its integral round any circle about $1$ is zero.
:::

::: misconception mis:ctr-real-pole (A pole on the real axis makes an integral of physics meaningless)
The integral $\int\chi(\omega')/(\omega' - \omega)\,\mathrm{d}\omega'$ has a pole at $\omega' = \omega$ on the path, and taken in the ordinary way it diverges. Its principal value, where the large values on the two sides of the pole cancel, is finite, and a small half circle round the pole adds $i\pi$ times the residue (@sec:ctr-kramers-kronig). That is how the Kramers-Kronig relations are made. For example, $\mathrm{P}\!\int_0^3\mathrm{d}x/(x - 1) = \ln 2$.
:::

::: misconception mis:ctr-index-above-one (The refractive index is always above 1)
The index is above 1 where most of the absorption lies at higher frequencies, as for glass and water in the visible. Above an absorption line the weight of @eq:ctr-kk-index is negative, and the index can fall below 1: the model medium of @ex:ctr-model-index has $n = 0.938376$ at $2\,\omega_0$, and water has $n$ near $0.8$ in the far ultraviolet (@lab:ctr-water-index). For X-rays, far above all the lines of a material, $n = 1 - \omega_\mathrm{p}^2/(2\omega^2)$ is a little below 1. The phase speed is then above $c$, but no signal travels faster than $c$.
:::

::: misconception mis:ctr-bend-without-absorbing (A material can bend light without absorbing it at any frequency)
By @eq:ctr-kk-index, $n - 1$ at every frequency is an integral of $\kappa$ over all frequencies (@sec:ctr-kramers-kronig). If $\kappa$ were zero at every frequency, $n$ would be 1 at every frequency. A glass that is clear in the visible bends light because it absorbs in the ultraviolet and the infrared, and water bends visible light because of its absorption below \qty{0.2}{\mu m} (@lab:ctr-water-index). Clear in one band means absorbing in another.
:::

::: misconception mis:ctr-causality-time (Causality is a property of the time signal only)
Causality says that the answer to a kick is zero before the kick, a statement in time. Through @eq:ctr-chi-from-g it becomes a statement about frequency: $\chi(\omega)$ is analytic in the lower half plane, and its poles lie in the upper half plane (@sec:ctr-response). It ties the real and the imaginary parts of $\chi$ at all frequencies, so a measured absorption fixes the index. A model whose $\chi$ has a pole in the lower half plane answers before it is pushed (@exr:ctr-acausal).
:::
