---
title: Problems
---

Take $\varepsilon_0 = \const[3]{epsilon_0}$, $k = 1/(4\pi\varepsilon_0) = \qty{8.99e9}{N m^2/C^2}$ and $g = \const{g}$. Air breaks down near \qty{3.0e6}{V/m}. Give each answer with the number of significant figures of the data.

## Conductors

::: exercise exr:cap-van-de-graaff {level=1 kind=computation}
The dome of a Van de Graaff generator is a metal sphere of radius \qty{15}{cm}. Find the largest potential and the largest charge that the dome can hold before the air at its surface breaks down.
:::

::: exercise exr:cap-two-spheres {level=2 kind=computation}
Two metal spheres of radii \qty{1.0}{cm} and \qty{4.0}{cm} are far apart and are joined by a long thin wire (@fig:cap-exr-two-spheres). Together they carry \qty{50}{nC}. (a) Find the charge on each sphere and their common potential. (b) Find the field at the surface of each sphere. Does the air break down at either sphere?
:::

::: figure fig:cap-exr-two-spheres {fig=e1-05-exr-two-spheres width=0.5}
Two spheres joined by a long wire (@exr:cap-two-spheres).
:::

## Images

::: exercise exr:cap-image-ball {level=2 kind=computation}
A small ball of mass \qty{0.50}{g} carries \qty{20}{nC}. It is below a large grounded metal plate that is horizontal (@fig:cap-exr-image-ball). (a) At what distance $a$ below the plate does the pull of the plate equal the weight of the ball? (b) Is the ball in stable equilibrium there?
:::

::: figure fig:cap-exr-image-ball {fig=e1-05-exr-image-ball width=0.5}
A charged ball below a grounded plate, and its image (@exr:cap-image-ball).
:::

::: exercise exr:cap-corner {level=3 kind=derivation}
Two large grounded metal plates meet at a right angle. A charge $q$ is at the distance $a$ from each plate (@fig:cap-exr-corner). (a) Show that the three image charges of the figure, $-q$, $-q$ and $+q$, make $V = 0$ on both plates. (b) Find the size and the direction of the force on $q$.
:::

::: figure fig:cap-exr-corner {fig=e1-05-exr-corner width=0.5}
A charge in a right-angled metal corner, and its three images (@exr:cap-corner).
:::

## Capacitance

::: exercise exr:cap-concentric {level=2 kind=derivation}
Two thin concentric metal spheres have the radii $a$ and $b > a$. The inner one carries $+Q$ and the outer one $-Q$. (a) Use Gauss's law to find the field between the spheres, and show that $C = 4\pi\varepsilon_0 ab/(b - a)$. (b) Show that $C$ goes to $\varepsilon_0 A/d$, with $A = 4\pi a^2$, when the gap $d = b - a$ is small. (c) Show that $C$ goes to the capacitance of a lone sphere when $b$ goes to infinity. (d) For $a = \qty{10.0}{cm}$ and $b = \qty{11.0}{cm}$, compare the exact $C$ with the value of part (b).
:::

::: exercise exr:cap-cable-length {level=1 kind=computation}
What length of the cable of @ex:cap-coax has the same capacitance as a lone metal sphere of radius \qty{80}{cm}?
:::

::: exercise exr:cap-body {level=1 kind=estimation}
Treat your body as a sphere of water of mass \qty{70}{kg}. Estimate its capacitance as a lone sphere, and the charge on it when you walk on a carpet and reach \qty{5}{kV}.
:::

## Combinations

::: exercise exr:cap-network2 {level=2 kind=computation}
In @fig:cap-exr-network, $C_1 = \qty{1.0}{µF}$ and $C_2 = \qty{3.0}{µF}$ are in series, $C_3 = \qty{2.0}{µF}$ is in parallel with them, and $C_4 = \qty{4.0}{µF}$ is in series with the group, across a battery of \qty{10}{V}. (a) Find the equivalent capacitance. (b) Find the charge and the voltage of each capacitor.
:::

::: figure fig:cap-exr-network {fig=e1-05-exr-network width=0.8}
A network of four capacitors (@exr:cap-network2).
:::

::: exercise exr:cap-series-rating {level=2 kind=context}
You have two capacitors of \qty{1.0}{µF} and \qty{4.0}{µF}. Each is rated for \qty{50}{V}, the largest voltage that it can take. You put them in series to make a capacitor for a higher voltage. What is the largest voltage that you may put across the pair? Why is it not \qty{100}{V}?
:::
