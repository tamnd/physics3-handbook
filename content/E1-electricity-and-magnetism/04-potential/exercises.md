---
title: Problems
---

Take $k = \qty{8.99e9}{N m^2/C^2}$ and the constants of the back of the book. Give each answer with the number of significant figures of the data.

## Work and potential energy

::: exercise exr:pot-square {level=1 kind=computation}
Four charges, each $q = \qty{2.0}{nC}$, sit on the corners of a square with the side $a = \qty{10}{cm}$, as @fig:pot-exr-square shows. (a) Find the potential at the centre $O$ of the square. (b) How much work must you do to bring a charge $q_0 = \qty{1.0}{nC}$ slowly from far away to $O$? (c) How much work does the electric force of the four charges do on $q_0$ during the same move?
:::

::: figure fig:pot-exr-square {fig=e1-04-exr-square width=0.45}
Four equal charges on the corners of a square, and its centre $O$ (@exr:pot-square).
:::

::: exercise exr:pot-alpha {level=2 kind=computation}
In 1911 Rutherford explained how alpha particles bounce back from a thin gold foil. An alpha particle (charge $2e$) with the kinetic energy $K_0 = \qty{5.0}{MeV}$ moves straight toward a gold nucleus (charge $79e$). Treat the nucleus as a point charge at rest. @fig:pot-exr-alpha shows the energies. (a) At what distance $r_\text{min}$ does the alpha particle stop and turn back? (b) The radius of a gold nucleus is about $\qty{7}{fm}$. Does the alpha particle touch the nucleus?
:::

::: figure fig:pot-exr-alpha {fig=e1-04-exr-alpha width=0.7}
The potential energy $U(r)$ of an alpha particle near a gold nucleus, and its total energy $K_0$ (@exr:pot-alpha). The particle turns back at $r_\text{min}$, where $U = K_0$.
:::

::: exercise exr:pot-loop {level=3 kind=derivation}
A field in the plane has the components $E_x = -E_0 y/a$ and $E_y = E_0 x/a$, with constants $E_0$ and $a$. (a) Find the work that this field does on a charge $q$ that goes once round a square of side $L$ centred at the origin, against the turn of a clock. (b) Can this field be the field of charges at rest? Use @eq:pot-loop. (c) Chapter 10 shows a way to make such a field. What changes in time there?
:::

## Electric potential

::: exercise exr:pot-aa-cell {level=1 kind=context}
An AA cell is marked $\qty{1.5}{V}$, and its maker says that it can deliver $\qty{2500}{mA h}$ (milliampere hours) before it is empty. One ampere hour is the charge $\qty{3600}{C}$. (a) What charge does the cell move round a circuit in its life? (b) How much energy does it give? (c) How many electrons is that charge? (d) To what height would this energy lift a mass of $\qty{1.0}{kg}$?
:::

::: exercise exr:pot-xray {level=1 kind=context}
A dental X-ray tube accelerates electrons from rest through $\qty{70}{kV}$. (a) What is the kinetic energy of an electron at the anode, in keV and in joules? (b) Compare it with the rest energy of the electron, $m_e c^2 = \qty{511}{keV}$. (c) What speed does $K = \tfrac12 m v^2$ give? Is this formula good enough here?
:::

::: exercise exr:pot-zero-points {level=2 kind=computation}
A charge $+3q$ is at the origin, and a charge $-q$ is at $x = \qty{40}{cm}$. (a) Find the two points on the $x$ axis where $V = 0$. (b) Show that all the points of the plane where $V = 0$ lie on a circle, and find its centre and its radius. (c) Is the field zero at the point of (a) between the charges?
:::

::: exercise exr:pot-dipole-field {level=2 kind=derivation}
Put a dipole $\mathbf{p} = p\,\hat{\mathbf{z}}$ at the origin. Far away its potential is $V = kpz/r^3$, which is @eq:pot-dipole with $\cos\theta = z/r$. Use @eq:pot-gradient to find the field (a) on the $z$ axis and (b) in the plane $z = 0$. Compare your results with @eq:efl-dipole-axis and @eq:efl-dipole-bisector of Chapter 2.
:::

## Equipotentials and the field

::: exercise exr:pot-rank-map {level=1 kind=context}
@fig:pot-exr-rank-map is a computed map of the equipotentials of two charges, every $\qty{200}{V}$, on a grid of $\qty{1}{cm}$. (a) The equipotential $V = 0$ closes round one charge. Which charge has the larger size? (b) Rank the points $A$, $B$, $C$ and $D$ by the size of the field, from the largest. (c) Which way does the field point at $A$? (d) On the line through the charges, the equipotentials of $\qty{800}{V}$ and $\qty{400}{V}$ lie on the two sides of $B$. Read their distance from the map, and estimate the field at $B$.
:::

::: figure fig:pot-exr-rank-map {fig=e1-04-exr-rank-map width=1}
The equipotentials of $+\qty{4.0}{nC}$ and $-\qty{2.0}{nC}$, every $\qty{200}{V}$, computed from @eq:pot-superposition, with four points $A$ to $D$ (@exr:pot-rank-map). The equipotential $V = 0$ is darker.
:::

::: exercise exr:pot-from-v {level=1 kind=computation}
In a region of space the potential is $V = a x^2 - b x y + c z$, with $a = \qty{5.0}{V/m^2}$, $b = \qty{3.0}{V/m^2}$ and $c = \qty{2.0}{V/m}$. Find the field at the point $(x, y, z) = (\qty{1.0}{m}, \qty{2.0}{m}, 0)$, and its size.
:::

::: exercise exr:pot-plates-proton {level=2 kind=computation}
Two large parallel plates are $d = \qty{2.0}{cm}$ apart, and the potential difference between them is $\Delta V = \qty{500}{V}$. A proton leaves the positive plate from rest. (a) Find the field between the plates. (b) Find the speed of the proton when it reaches the negative plate. (c) At what distance from the positive plate is its kinetic energy $\qty{200}{eV}$?
:::
