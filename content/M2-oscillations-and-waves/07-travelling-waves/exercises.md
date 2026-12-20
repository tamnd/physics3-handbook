---
title: Exercises
---

::: exercise exr:trw-wire {level=1 kind=computation}
A wire of $\mu = \qty{5.0}{g/m}$ is pulled with $F_\mathrm{T} = \qty{80}{N}$. One end is driven up and down at \qty{200}{Hz} with the amplitude \qty{2.0}{mm}, and the wire is so long that no wave comes back. (a) Find the wave speed, the mean energy per length and the mean power. (b) Find the impedance of the wire, and find the mean power again from $\tfrac12 Z\omega^2A^2$.
:::

::: exercise exr:trw-triangle {level=2 kind=derivation}
A pulse on a string has the shape of a triangle. The string rises in a straight line by the height $h$ over the length $\ell$, and falls back in a straight line over the next length $\ell$. The pulse moves at the speed $v$. (a) Show that the energy of the pulse is $2F_\mathrm{T}h^2/\ell$. (b) Find it for $h = \qty{1.0}{cm}$, $\ell = \qty{10}{cm}$ and $F_\mathrm{T} = \qty{50}{N}$, and say how much of it is kinetic. (c) A second pulse has the same height and half the width. Does it have more energy or less? Explain with the slopes.
:::

::: exercise exr:trw-find-mu {level=1 kind=computation}
A pulse on a string of \qty{2.0}{g/m} reaches a knot where a second string begins, at the same tension. The reflected pulse is upside down, and its height is 0.20 of the height of the incident pulse. (a) Find the ratio $Z_2/Z_1$ and the mass per length of the second string. (b) Find the height of the transmitted pulse, as a fraction of the incident pulse, and check that the energy is kept.
:::

::: exercise exr:trw-slinky {level=1 kind=computation}
In @fig:trw-opening the slinky has 16 times the mass per length of the rope, and the two are under the same tension. (a) Find the ratios $v_2/v_1$ and $Z_2/Z_1$. (b) Find $\mathcal{R}$ and $\mathcal{T}$, and compare them with the heights in the figure. (c) Find the fractions of the energy that go back along the rope and on into the slinky. (d) How does the length of the pulse on the slinky compare with the length of the incident pulse?
:::

::: exercise exr:trw-bead {level=3 kind=derivation}
A small bead of mass $m$ is fixed to a long string at $x = 0$. The string has the impedance $Z$ on both sides of the bead. A harmonic wave $\operatorname{Re}(\tilde{w}_\mathrm{i}\,e^{i\omega t})$ of the velocity comes from the left. (a) Show that the bead changes the second condition of @der:trw-join to $Z(w_\mathrm{i} - w_\mathrm{r}) - Zw_\mathrm{t} = m\,\mathrm{d}w_\mathrm{t}/\mathrm{d}t$. (b) Find the complex coefficients $\mathcal{T} = 2Z/(2Z + i\omega m)$ and $\mathcal{R} = \mathcal{T} - 1$. (c) Show that $|\mathcal{R}|^2 = \omega^2m^2/(4Z^2 + \omega^2m^2)$, and say which frequencies pass the bead and which it reflects. (d) For $Z = \qty{0.10}{kg/s}$ and $m = \qty{1.0}{g}$, find the frequency at which half of the energy comes back.
:::

::: exercise exr:trw-probe {level=2 kind=context}
The ceramic of an ultrasound probe has the impedance per area $\rho v = \qty{3.4e7}{kg/(m^2 s)}$, and soft tissue has \qty{1.63e6}{kg/(m^2 s)} (@ex:trw-ultrasound). Take the gel as the same as tissue. (a) Find the fraction of the power that crosses from the ceramic into the tissue with no layer. (b) Find the impedance per area of a quarter-wave layer, by @eq:trw-quarter. (c) The layer material has the speed of sound \qty{2500}{m/s}. Find the thickness of the layer for \qty{5.0}{MHz}. (d) Find the impedance $(Z_1Z_3^2)^{1/3}$ that @sec:trw-matching names for short pulses, and say why a short pulse needs a layer that works over a band of frequencies.
:::

::: exercise exr:trw-local-energy {level=3 kind=derivation}
Let $u = \tfrac12\mu(\partial y/\partial t)^2 + \tfrac12 F_\mathrm{T}(\partial y/\partial x)^2$ and $P = -F_\mathrm{T}(\partial y/\partial x)(\partial y/\partial t)$, for any motion of the string, not only for one travelling wave. (a) Use the wave equation @eq:weq-string to show that
$$ \frac{\partial u}{\partial t} + \frac{\partial P}{\partial x} = 0 . $$
(b) Integrate this from $x = a$ to $x = b$, and say in words what the result means for the energy of the string between $a$ and $b$. (c) For a string with two fixed ends, show that its total energy is constant.
:::

::: exercise exr:trw-underwater {level=1 kind=context}
A person shouts beside a quiet lake, and a swimmer under the water hears almost nothing. Air has $\rho v = \qty{412}{kg/(m^2 s)}$ and water \qty{1.48e6}{kg/(m^2 s)}. (a) Find the fraction of the power of the sound that crosses into the water at right angles. (b) The level of a sound in decibels is $10\log_{10}$ of the ratio of two powers. By how many decibels is the sound weaker in the water below the surface than in the air above it, for the same area?
:::
