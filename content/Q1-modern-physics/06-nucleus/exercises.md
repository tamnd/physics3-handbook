---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## Thomson's atom and what it predicts

::: exercise exr:rth-thick-thomson (A thicker foil of Thomson atoms) {level=1 kind=computation}
Alpha particles of $\qty{7.7}{MeV}$ cross a gold foil $\qty{1.0}{\micro m}$ thick made of Thomson atoms. Use $R = \qty{0.1593}{nm}$ and $\theta_\mathrm{max} = 0.00531°$ from @sec:rth-thomson-atom. Find the number of atoms that a particle crosses, the width $\theta_0$, the most likely angle and the share turned through more than $1°$.
:::

::: exercise exr:rth-heavy-light (A heavy body hits a light one) {level=2 kind=derivation}
A body of mass $M$ and speed $v$ hits a body of mass $m < M$ at rest, and the collision is elastic. (a) Find the velocity $V$ of the centre of mass and the speed $u$ of the heavy body in the centre-of-mass frame (@sec:centre-of-mass-frame). (b) In that frame the collision turns the velocity of the heavy body but keeps its size. Draw the lab velocity as $V$ plus a vector of length $u$ in any direction. Show that the largest angle of turn in the lab has $\sin\theta_\mathrm{max} = m/M$. (c) Find this angle for an alpha particle that hits an electron.
:::

::: exercise exr:rth-rayleigh (The Rayleigh law) {level=2 kind=derivation}
The share of particles turned through more than $\theta$ is $P(>\theta) = \exp(-\theta^2/\theta_0^2)$, @eq:rth-rayleigh. (a) Find the share between $\theta$ and $\theta + \mathrm{d}\theta$. (b) Show that the most likely angle is $\theta_0/\sqrt{2}$. (c) Show that the mean of $\theta^2$ is $\theta_0^2$.
:::

## Geiger and Marsden's large angles

::: exercise exr:rth-a32 (Rutherford's quotient) {level=1 kind=data}
Use the table of @xp:rth-gm1909. (a) Divide each count by $A^{3/2}$, and give the eight quotients in units of $10^{-4}$ counts per minute. (b) Find their mean and their standard deviation. (c) Which metal lies farthest from the mean, in units of the standard deviation?
:::

::: exercise exr:rth-field-ratio (Two fields) {level=1 kind=computation}
Find the electric field of a gold nucleus at the distance $\qty{29.55}{fm}$. Compare it with the field at the surface of a Thomson atom of gold, $\qty{4.48e12}{V/m}$.
:::

::: exercise exr:rth-charge-law (The charge or the weight?) {level=3 kind=data}
Rutherford's law $A^{3/2}$ assumes that the charge of the nucleus is in proportion to $A$. With the charge $Ze$ of Moseley, the same argument gives counts in proportion to $Z^2/\sqrt{A}$. The atomic numbers of the eight metals of @xp:rth-gm1909 are 82, 79, 78, 50, 47, 29, 26 and 13. Test both laws with the table, and say which one fits better. What does the result tell you about the experiment and the argument?
:::

## Hyperbolic orbits in a Coulomb field

::: exercise exr:rth-proton (A proton turned through 60°) {level=1 kind=computation}
A proton of $\qty{5.0}{MeV}$ is turned through $60°$ by a gold nucleus held fixed. Find the distance of closest approach $d$, the impact parameter and the closest distance on this orbit.
:::

::: exercise exr:rth-rmin-energy (The closest distance from the conservation laws) {level=2 kind=derivation}
At the closest point of an orbit the velocity is at right angles to the radius. (a) Use the conservation of energy and of angular momentum to show that $r_\mathrm{min}$ obeys $r^2 - dr - b^2 = 0$. (b) Solve it, and show that the result agrees with @eq:rth-rmin and @eq:rth-impact.
:::

::: exercise exr:rth-al-recoil (The recoil of an aluminium nucleus) {level=2 kind=derivation}
An alpha particle of mass $m$ and speed $v_0$ is scattered by a nucleus of mass $M$ at rest. (a) In the centre-of-mass frame the alpha particle has the same speed before and after. Show that its angle $\theta_\mathrm{lab}$ in the lab follows from $\tan\theta_\mathrm{lab} = \sin\theta/(\cos\theta + m/M)$, where $\theta$ is its angle in the centre-of-mass frame. (b) For an alpha particle of $\qty{7.7}{MeV}$ on aluminium, $m/M = 0.148$, find $d$, $d_\mathrm{cm}$ and $\theta_\mathrm{lab}$ for $\theta = 90°$.
:::

::: exercise exr:rth-backscatter (The energy of a particle that comes back) {level=2 kind=computation}
An alpha particle of mass $m$ and kinetic energy $K$ is turned straight back by a nucleus of mass $M$ that was at rest. (a) Use the conservation of energy and of momentum on a line to show that it leaves with the energy $K' = K\left((M - m)/(M + m)\right)^2$. (b) Find $K'$ for alpha particles of $\qty{2.0}{MeV}$ on gold and on silicon. Take $m = \qty{4.0015}{u}$, and the nuclear masses $\qty{196.92}{u}$ for gold and $\qty{27.969}{u}$ for silicon.
:::

## The cross section

::: exercise exr:rth-hard-sphere (A hard sphere) {level=2 kind=derivation}
A point particle bounces off a fixed hard sphere of radius $a$, and the bounce is elastic. (a) Show that it is turned through $\theta$ with $b = a\cos(\theta/2)$; compare @eq:hard-disc-angle. (b) Find $\mathrm{d}\sigma/\mathrm{d}\Omega$ with @eq:rth-dsdo-general, and the total cross section. (c) How would the counts of Geiger and Marsden against the angle look if a gold nucleus were a hard sphere?
:::

::: exercise exr:rth-counter (Counts per minute) {level=2 kind=computation}
A beam of $10^5$ alpha particles of $\qty{7.7}{MeV}$ per second falls on a gold foil $\qty{0.4}{\micro m}$ thick. A screen of $\qty{1}{mm^2}$ sits $\qty{1.0}{cm}$ from the foil. Find the counts per minute at $30°$, $90°$ and $150°$.
:::

::: exercise exr:rth-single (When is one push enough?) {level=3 kind=derivation}
@eq:rth-rutherford assumes that each particle is turned by at most one nucleus. For alpha particles of $\qty{7.7}{MeV}$ on Rutherford's gold foil of $\qty{0.4}{\micro m}$, find the angles at which $nt\sigma(>\theta)$ is 1, 0.1 and 0.01. Above which angle would you trust the formula to a few percent? Then explain why the total cross section of a screened atom is about $\pi R^2$.
:::
