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

::: exercise exr:trw-power-history {level=1 kind=data}
A harmonic wave moves along a long rope of \qty{0.10}{kg/m} at the tension \qty{40}{N}. A sensor finds the power that crosses one point of the rope, and @fig:trw-exr-power shows it over half a second. (a) Read the period of the power from the graph. What is the frequency of the wave? (b) Read the largest power, and find the mean power. (c) Find the amplitude of the wave. (d) Find the mean energy per length of the rope.
:::

::: figure fig:trw-exr-power {fig=m2-07-exr-power width=0.8}
The power that a harmonic wave carries past one point of a rope, against time. The grid helps you read the graph.
:::

::: exercise exr:trw-sketch-join {level=1 kind=computation}
In @fig:trw-exr-sketch a triangular pulse moves to the right along a light string toward a join with a string of 9 times the mass per length, at the same tension. (a) Find $\mathcal{R}$ and $\mathcal{T}$. (b) Draw the string at the time when the centre of the incident pulse would be at $x = \qty{0.60}{m}$ if the light string went on. Give the height, the width and the place of each pulse. (c) Use the energy of a triangular pulse from @exr:trw-triangle to check that the two pulses of (b) carry the energy of the incident pulse.
:::

::: figure fig:trw-exr-sketch {fig=m2-07-exr-sketch width=1}
A triangular pulse on a light string at $t = 0$, moving toward the join with a heavy string at $x = 0$. Each square of the grid is \qty{0.10}{m} wide and \qty{1}{cm} high.
:::

::: exercise exr:trw-middle {level=2 kind=computation}
A long light string has a piece of heavy string, of length $L = \qty{0.50}{m}$ and 9 times the mass per length, in its middle (@fig:trw-exr-middle). The whole string has one tension, and waves move at \qty{30}{m/s} on the light string. A short pulse of the height \qty{3.0}{cm} comes from the left. (a) Find the heights of the pulse that comes back from the first join and of the pulse that goes into the heavy piece. (b) Follow the pulse in the heavy piece to the second join and back to the first join. Find the heights of the pulse that leaves to the right and of the second pulse that leaves to the left. (c) How long after the first pulse does the second pulse leave to the left, and how far apart are they on the light string? (d) Find the fraction of the energy that each of the three pulses of (a) and (b) carries away, and the fraction that is still in the heavy piece.
:::

::: figure fig:trw-exr-middle {fig=m2-07-exr-middle width=1}
A light string with a heavy piece of length $L$ in its middle, and a pulse that comes from the left.
:::

::: exercise exr:trw-speaker {level=1 kind=computation}
A small source sends sound out evenly in all directions with the power \qty{0.10}{W}. Take the air to lose no energy. (a) Use @fig:trw-exr-sphere to explain why the intensity falls as $1/r^2$ with the distance $r$ from the source. (b) Find the intensity at \qty{1.0}{m} and at \qty{3.0}{m}. (c) The opening of an ear has the area \qty{0.50}{cm^2}. Find the power that enters it at \qty{3.0}{m}. (d) Ships once had speaking tubes between the bridge and the engine room. Why does the sound in a long tube of constant area not become weaker as $1/r^2$?
:::

::: figure fig:trw-exr-sphere {fig=m2-07-exr-sphere width=0.6}
A small source at the centre of two spheres of radius $r$ and $2r$. The lines from the source mark the same part of the sound on each sphere.
:::

::: exercise exr:trw-whip {level=2 kind=context}
A whip tapers along its length of \qty{2.0}{m}, from \qty{0.10}{kg/m} at the handle to \qty{0.0010}{kg/m} at the tip (@fig:trw-exr-whip). Take the tension as \qty{50}{N} along the whole whip, and the change as so slow that no wave comes back. (a) Find the wave speed and the impedance at the handle and at the tip. (b) A wave carries the same power past each point. Show that its amplitude grows as $Z^{-1/2}$, and find the ratio of its amplitude at the tip to that at the handle. (c) The hand moves the handle at \qty{20}{m/s} across the whip. Find the velocity of the tip across the whip. What ratio of the masses per length would make the tip as fast as sound, \qty{343}{m/s}? (d) A pulse from the hand lasts \qty{0.05}{s}. Find its length at the handle and at the tip, and say where the model of a slow change fails.
:::

::: figure fig:trw-exr-whip {fig=m2-07-exr-whip width=1}
(a) A whip and a pulse that moves along it toward the tip. (b) The mass per length of the whip against the distance from the handle, on a log scale.
:::

::: exercise exr:trw-ring-mass {level=3 kind=derivation}
A string with the impedance $Z$ ends at a ring of mass $m$ that slides along a smooth pole, as in @fig:trw-exr-ring. The string lies along $x < 0$, and the ring is at $x = 0$. (a) Show that the motion of the ring obeys $m\,\mathrm{d}^2y/\mathrm{d}t^2 = -F_\mathrm{T}\,\partial y/\partial x$ at $x = 0$. (b) A harmonic wave $\operatorname{Re}(a\,e^{i(\omega t - kx)})$ comes from the left, and the reflected wave is $\operatorname{Re}(b\,e^{i(\omega t + kx)})$. Show that $\mathcal{R} = b/a = (Z - i\omega m)/(Z + i\omega m)$, and that $|\mathcal{R}| = 1$. (c) What does the ring do at low and at high frequencies? Compare with the free and the fixed end. (d) For $Z = \qty{0.20}{kg/s}$ and $m = \qty{2.0}{g}$, find the frequency at which $\mathcal{R} = -i$.
:::

::: figure fig:trw-exr-ring {fig=m2-07-exr-ring width=0.6}
A string that ends at a ring of mass $m$ on a smooth pole. The tension pulls the ring along the string.
:::

::: exercise exr:trw-lab-thin {level=2 kind=data}
Use the simulated readings of @lab:trw-rope-join, or your own. In a fifth run a pulse goes from the light cord, \qty{0.0200}{kg/m}, into the thin cord, \qty{0.0100}{kg/m}. The mean heights are $h_\mathrm{i} = \qty{41.0}{mm}$, $h_\mathrm{r} = \qty{6.8}{mm}$ and $h_\mathrm{t} = \qty{46.1}{mm}$. (a) Find the measured $\mathcal{R}$ and $\mathcal{T}$, and the predicted values from the kitchen scale. (b) Find $\mathcal{T} - \mathcal{R}$, and compare it with the four runs of the lab. (c) Use @eq:trw-lab-ratio to find $Z_2/Z_1$ and the mass per length of the thin cord. Compare it with the kitchen scale. (d) Find $\mathcal{R}^2 + (Z_2/Z_1)\,\mathcal{T}^2$ with the measured values, and explain the result.
:::

::: exercise exr:trw-pulse-points {level=2 kind=computation}
@fig:trw-exr-pulse shows a pulse on a rope of \qty{0.050}{kg/m} at the tension \qty{20}{N}, at one instant. The pulse moves to the right. The two straight lines touch the string at the points $P_1$ and $P_3$, and $P_2$ is the crest. (a) Read the slope of the string at the three points. (b) Find the velocity of the rope at each point, and say whether it moves up or down. (c) Find the energy per length and the power at each point. (d) Check the powers with $P = Zw^2$.
:::

::: figure fig:trw-exr-pulse {fig=m2-07-exr-pulse width=1}
A pulse on a rope at one instant, with the lines that touch it at $P_1$ and $P_3$. Each square of the grid is \qty{0.10}{m} wide and \qty{1}{cm} high.
:::
