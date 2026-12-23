---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $c = \const{c}$, $m_\mathrm{e}c^2 = \qty{0.511}{MeV}$ and $m_\mathrm{p}c^2 = \qty{938.3}{MeV}$. The data of Bertozzi are in `data/Q1/bertozzi1964/`.

## The momentum of light

::: exercise exr:fst-pointer (The push of a laser pointer) {level=1 kind=computation}
A laser pointer sends a beam of $\qty{5.0}{mW}$ onto a black wall at a right angle. Find the force on the wall. What mass has this force as its weight?
:::

::: exercise exr:fst-tilted-sail (The best tilt of a sail) {level=3 kind=derivation}
A flat mirror sail of the area $A$ is in sunlight of the intensity $I$. Its normal makes the angle $\theta$ with the direction of the sunlight. (a) Show that the force on the sail is $F = (2IA/c)\cos^2\theta$, at a right angle to the sail. (b) Find the component of the force at a right angle to the sunlight. (c) A sail on an orbit round the Sun uses this sideways component to speed up along its orbit. For what $\theta$ is it largest, and what part of $2IA/c$ is it then?
:::

::: exercise exr:fst-ikaros (The sail IKAROS) {level=2 kind=computation}
The sail of IKAROS was a square $\qty{14}{m}$ on a side [@tsuda2011]. Take the sail as a perfect mirror that faces the Sun at the distance of the Earth, $I = \qty{1361}{W/m^2}$. Take the mass of the craft as $\qty{300}{kg}$. (a) Find the force and the acceleration. (b) Find the change of speed in 30 days. (c) Give two reasons why the real change was smaller.
:::

## The speed limit

::: exercise exr:fst-newton-time (Newton's time for 4.5 MeV) {level=1 kind=computation}
By $K = \frac{1}{2}mv^2$, how long does an electron of $\qty{4.5}{MeV}$ take for Bertozzi's $\qty{8.4}{m}$? Compare with the measured $\qty{2.84e-8}{s}$ and with the time of light.
:::

::: exercise exr:fst-v2-ratio (How far below Newton?) {level=2 kind=data}
Use the file `bertozzi1964/extract/runs.csv`. (a) For each run, find $v^2$ and the ratio of $v^2$ to Newton's $2K/m_\mathrm{e}$. (b) Plot the ratio against $K$. (c) Show that the ratio is close to $c^2/(2K/m_\mathrm{e})$ for the three highest energies, and say what this means.
:::

## Momentum and energy at high speed

::: exercise exr:fst-gamma-values (Two speeds) {level=1 kind=computation}
For a body at $0.6c$ and at $0.8c$, find $\gamma$, $p/(mc)$ and $K/(mc^2)$. By what factor does the kinetic energy grow from the first speed to the second, by relativity and by Newton?
:::

::: exercise exr:fst-proton-gev (A proton of 1 GeV) {level=1 kind=computation}
A proton has the kinetic energy $\qty{1.00}{GeV}$. Find $\gamma$ and $v/c$.
:::

::: exercise exr:fst-third-term (The next term of the series) {level=3 kind=derivation}
(a) Find the term of $(1 - x)^{-1/2}$ in $x^3$, and from it the third term of the series @eq:fst-k-series of $K$. (b) At $v = 0.5c$, find $K/(mc^2)$ from one, two and three terms of the series, and compare with the exact value $\gamma - 1$. (c) How many terms do you need for an error below 1 percent at $0.5c$?
:::

::: exercise exr:fst-box-numbers (A larger box) {level=2 kind=computation}
In Einstein's box, take $M = \qty{10}{kg}$, $L = \qty{2.0}{m}$ and a flash of $\qty{100}{J}$. Find the shift $\Delta x$ of the box and the mass that the flash carries. Compare $\Delta x$ with the size of an atom, about $\qty{1e-10}{m}$.
:::

::: exercise exr:fst-battery (A charged battery) {level=2 kind=context}
A phone battery of the mass $\qty{50}{g}$ stores 15 watt hours, $15 \times \qty{3600}{J} = \qty{5.4e4}{J}$, when it is full. (a) How much more mass does it have when it is full than when it is empty? (b) What part of its mass is that? (c) The best balances compare masses of $\qty{1}{kg}$ to about a part in $10^{10}$. Can they see the difference?
:::

## The energy-momentum relation

::: exercise exr:fst-proton-pc (A proton with a known momentum) {level=1 kind=computation}
A proton has the momentum $\qty{1.00}{GeV}/c$. Find its energy, its kinetic energy and its speed.
:::

::: exercise exr:fst-k-from-p (Kinetic energy from momentum) {level=2 kind=computation}
An electron has the momentum $\qty{1.00}{MeV}/c$. (a) Find $E$, $K$ and $v/c$. (b) Newton's kinetic energy for a momentum $p$ is $p^2/(2m)$. Find it and compare with $K$. (c) Is Newton's value too large or too small, and why?
:::

::: exercise exr:fst-lhc-lap (A race with light) {level=2 kind=computation}
A proton of the Large Hadron Collider has $K = \qty{6.8}{TeV}$ and goes round the ring of $\qty{26.7}{km}$. (a) Use @eq:fst-near-c to find $1 - v/c$. (b) A flash of light could go round the same ring in vacuum. By how much does the proton fall behind it on each lap, as a distance and as a time?
:::

## Units and scales

::: exercise exr:fst-conversions (Units of particle physics) {level=1 kind=computation}
(a) Find the momentum of Bertozzi's electron of $\qty{15}{MeV}$ in $\mathrm{MeV}/c$ and in $\mathrm{kg\,m/s}$. (b) The charged pion has the mass $\qty{139.57}{MeV}/c^2$. Find its mass in kilograms and in u.
:::

::: exercise exr:fst-which-range (Newton or relativity?) {level=2 kind=context}
For each particle below, find $K/(mc^2)$ and say which of the three ranges of @sec:fst-units it is in. (a) An electron of $\qty{100}{eV}$ in an electron microscope for surfaces. (b) A neutron of $\qty{2}{MeV}$ from the fission of uranium. (c) A proton of $\qty{200}{MeV}$ in a machine for the treatment of cancer. (d) An electron of $\qty{1}{GeV}$ in a synchrotron.
:::

## The data lab

::: exercise exr:fst-lab-one-run (One run at a time) {level=2 kind=data}
Take $\sigma_t = \qty{0.05e-8}{s}$, as in @lab:fst-bertozzi. (a) Find, from the run of $\qty{1.5}{MeV}$ only, $mc^2 = K/(\gamma - 1)$ and its uncertainty. (b) Do the same for the run of $\qty{4.5}{MeV}$. (c) For the run of $\qty{4.5}{MeV}$, find $\beta$ for a time shorter by one $\sigma_t$. What does this say about the uncertainty that you found in (b)?
:::

::: exercise exr:fst-lab-newton-mass (Newton's mass from relativity) {level=2 kind=derivation}
(a) Suppose that $K = (\gamma - 1)mc^2$ holds. Show that the value that Newton's rule gives, $m_\mathrm{N}c^2 = 2K/\beta^2$, is $2(\gamma - 1)mc^2/\beta^2$, and that it is $mc^2\left(1 + \frac{3}{4}\beta^2\right)$ to the first order at low speed. (b) With $mc^2 = \qty{0.511}{MeV}$, find $m_\mathrm{N}c^2$ for the five energies of Bertozzi and compare with the values from the times in @lab:fst-bertozzi.
:::

::: exercise exr:fst-lab-long-path (A race that the clock can see) {level=2 kind=computation}
The electron of $\qty{15}{MeV}$ reaches the end of Bertozzi's path only $\qty{1.5e-11}{s}$ after light would. (a) With the time uncertainty $\sigma_t = \qty{0.05e-8}{s}$, how long must the path be for the delay behind light to be $3\sigma_t$? (b) On the path of $\qty{8.4}{m}$, what time uncertainty would make the delay $3\sigma_t$?
:::

## Wrong ideas

::: exercise exr:fst-constant-force (An electron in a constant field) {level=2 kind=computation}
An electron starts from rest in a uniform electric field of $\qty{1}{MV/m}$, so a constant force of $\qty{1}{MeV/m}$ acts on it. (a) Use $p = Ft$ and @eq:fst-velocity to show that $v/c = Ft/\sqrt{(Ft)^2 + (mc)^2}$. (b) Find the time and the distance that the electron needs to reach $0.99c$. (c) Compare with Newton's time and distance for the same speed.
:::
