---
title: Misconceptions
---

The sines of Chapter 7 leave habits behind, and some of them fail once the density or the tension changes along the line. Six common ones are below. Each comes with the section or the lab that answers it.

::: misconception mis:stl-always-sines (The modes of anything that swings are sines)
Sines are the modes only when $p$ and $w$ are the same everywhere. The hanging chain has a tension that grows up the chain, and its modes are the series $S(\lambda x)$, the Bessel function $J_0$ of Chapter 10 (@sec:stl-form). On the string of two densities each half carries its own sine, with a different wavelength on each side of the knot. The hump of the first mode leans into the heavy half, where the waves are shorter.
:::

::: misconception mis:stl-whole-harmonics (The second mode always has twice the frequency of the first)
The ratio $2$ belongs to a uniform string with fixed ends. For the chain the ratio is $\sqrt{7.6178/1.4458} = 2.2954$, and for the string of two densities it is $2.2885$ (@sec:stl-form). The sample run of the lab reads $2.283$ from the video, within one frame of the model (@sec:stl-chain-lab). Overtones in whole steps are a property of one equation, not a law.
:::

::: misconception mis:stl-plain-overlap (Two modes always have a zero overlap)
The overlap that vanishes carries the weight $w$. For the string of two densities the weighted overlap of modes 1 and 2 is zero, but the plain integral of their product is \qty{0.14361}{m} (@sec:stl-eigen). The Legendre, Hermite and Laguerre polynomials each need their own weight, and the weight by itself fixes the family (@sec:stl-polynomials).
:::

::: misconception mis:stl-rayleigh-either-side (A rough guess of the shape can give a frequency too low or too high)
The Rayleigh quotient of any trial lies on or above the lowest eigenvalue, never below it (@sec:stl-rayleigh). A wrong shape adds the energy of higher modes, and they only raise the quotient. The stiff rod gives a chain a frequency \qty{1.9}{\%} high, and the trial $1 - u^2$ is high by much more, but no trial falls below \qty{0.6701}{Hz}.
:::

::: misconception mis:stl-heavy-chain (A heavier chain swings more slowly)
The mass per metre cancels from the equation of the chain, as the mass of the bob cancels for a pendulum (@sec:stl-form). Only the length and $g$ set the period, $T_1 = \qty{1.6684}{s/m^{1/2}} \times \sqrt{L}$, so a chain of thick links and one of fine balls agree. What changes the period is how the mass is spread along the length. A bead at the lower end lowers the frequency, because it moves the mass to where the swing is widest (@sec:stl-shooting).
:::

::: misconception mis:stl-zero-miss (A shot with a zero miss is the mode you want)
A zero miss gives some eigenvalue, but not always the one you want. A shot for the plain chain at $\Lambda = 7.6178$ lands on the hook too, with one zero on the chain, and that is mode 2. The count of zeros on the way tells which mode was found (@sec:stl-shooting). The step size matters too: Euler with $20$ steps puts $\lambda_1 L$ off by $0.091$ (@fig:stl-shoot-error).
:::
