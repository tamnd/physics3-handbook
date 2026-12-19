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

## Energy

::: exercise exr:cap-supercap {level=1 kind=computation}
A supercapacitor of \qty{10}{F} is rated \qty{2.7}{V}. (a) Find its charge and its energy at the rated voltage. (b) To what height could this energy lift a mass of \qty{1.0}{kg}? (c) How many flashes of @ex:cap-flash could it give?
:::

::: exercise exr:cap-constant-v {level=2 kind=derivation}
Two plates of area $A$ at the gap $d$ stay connected to a battery of voltage $V$ while you pull them apart slowly to the gap $2d$ (@fig:cap-exr-constant-v). Write $C_0 = \varepsilon_0 A/d$. (a) Find the change of the energy of the capacitor. (b) How much charge flows back into the battery, and how much energy does the battery take back? (c) Find the work that you do, from parts (a) and (b), and again from the force $F = \varepsilon_0 A V^2/(2x^2)$ at the gap $x$. (d) Why is your work positive, while the energy of the capacitor falls?
:::

::: figure fig:cap-exr-constant-v {fig=e1-05-exr-constant-v width=0.6}
Plates pulled apart from the gap $d$ to $2d$ while a battery holds their voltage at $V$ (@exr:cap-constant-v).
:::

## Dielectrics

::: exercise exr:cap-cable-plastic {level=1 kind=computation}
The thin cable of @ex:cap-coax is filled with a plastic of $\kappa = 2.3$. Find its capacitance per metre.
:::

::: exercise exr:cap-side-slab {level=2 kind=computation}
A slab with $\kappa = 3.0$ fills the left half of the area of two plates, from plate to plate; the right half has air (@fig:cap-exr-side-slab). The capacitance with air only is $C_0$. (a) Show that the two halves act as capacitors in parallel, and find $C/C_0$. (b) Compare the field and the free charge per area in the two halves. (c) Compare with a slab of the same $\kappa$ that fills half the gap over the whole area, as in @ex:cap-predict.
:::

::: figure fig:cap-exr-side-slab {fig=e1-05-exr-side-slab width=0.6}
A slab that fills half of the area of a capacitor, from plate to plate (@exr:cap-side-slab).
:::

::: exercise exr:cap-slab-pull {level=3 kind=derivation}
Two rectangular plates have the width $w$, the length $L$ and the gap $d$. A slab of dielectric constant $\kappa$, as thick as the gap and as wide as the plates, is pushed in a length $x$ along $L$. (a) Show that $C = \varepsilon_0 w\,(L + (\kappa - 1)x)/d$, if you neglect the edges. (b) With the charge $Q$ fixed, find the force on the slab from $U = Q^2/(2C)$, and show that it equals $\tfrac12 V^2\,\mathrm{d}C/\mathrm{d}x$, where $V$ is the voltage at that $x$. Which way does it point? (c) Find the force for $w = \qty{10}{cm}$, $d = \qty{1.0}{mm}$, $\kappa = 3.0$ and $V = \qty{1.0}{kV}$.
:::

## The lab

::: exercise exr:cap-lab-unweighted {level=2 kind=data}
Fit a line to the five readings of the table in @sec:cap-epsilon0-lab by least squares without weights. (a) Find the slope and the intercept, with their errors from the scatter of the points. (b) The slope is further from the CODATA value than the weighted one, yet its error is smaller. Explain why, and say which fit you trust.
:::
