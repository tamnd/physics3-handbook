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

## Continuous charges

::: exercise exr:pot-ring-electron {level=1 kind=computation}
An electron starts from rest on the axis of the ring of @ex:pot-ring, $\qty{10}{cm}$ from its centre. (a) Through what potential difference does it fall on its way to the centre? (b) How fast does it pass the centre? (c) Where does it stop again, and what does it do next?
:::

::: exercise exr:pot-disc-limits {level=2 kind=derivation}
Start from the potential on the axis of a disc, @eq:pot-disc. (a) Take $E_z = -\mathrm{d}V/\mathrm{d}z$ and show that it gives @eq:efl-disc of Chapter 2. (b) Show that $E_z$ tends to $\sigma/2\varepsilon_0$ as $z \to 0$ and to $kQ/z^2$ as $z \to \infty$. (c) Expand $V$ in powers of $R/z$ up to the second term, and show that $V \approx (kQ/z)\,(1 - R^2/4z^2)$. Use it to explain the 0.3 % of @ex:pot-disc.
:::

::: exercise exr:pot-rod-axis {level=2 kind=computation}
The rod of @ex:efl-rod has the length $L = \qty{20}{cm}$ and the charge $\lambda = \qty{5.0e-8}{C/m}$ per length. (a) Use @eq:pot-continuous to find the potential on the line of the rod, at the distance $d$ beyond one end. (b) Check your result against @eq:pot-rod. (c) Find $V$ and the field at $d = \qty{5.0}{cm}$. (d) Show that $V \approx kQ/d$ when $d \gg L$.
:::

::: exercise exr:pot-rod-ellipse {level=3 kind=derivation}
Put a rod of length $L$ with the charge $\lambda$ per length on the $x$ axis from $-L/2$ to $L/2$, and take a point P at $(x, y)$. Let $r_1$ and $r_2$ be the distances from P to the ends at $-L/2$ and $L/2$. (a) Use $\int \mathrm{d}u/\sqrt{u^2 + y^2} = \ln\left(u + \sqrt{u^2 + y^2}\right)$ to show that
$$ V = k\lambda\ln\frac{L/2 - x + r_2}{-L/2 - x + r_1} . $$
(b) Use $r_1^2 - r_2^2 = 2xL$ to show that this equals @eq:pot-rod. (c) Explain why the equipotentials are ellipses with their foci at the ends of the rod. (d) Show that $V \approx k\lambda L/r$ far from the rod.
:::

::: exercise exr:pot-geiger {level=2 kind=context}
A Geiger counter is a metal tube of radius $b = \qty{1.0}{cm}$ filled with gas, with a thin wire of radius $a = \qty{25}{\mu m}$ along its axis. The wire is held $\qty{1000}{V}$ above the tube. (a) Use @eq:pot-line to find the charge per length on the wire. (b) Find the field at the surface of the wire and at the inner surface of the tube. (c) An electron set free in the gas gains enough energy to free more electrons only where the field is strong. Take $\qty{1e6}{V/m}$ as the threshold, the order of the value for common counter gases at atmospheric pressure [@knoll2000], and find how far from the axis this region reaches. (d) Why does the counter use a thin wire and not a thick rod?
:::

## The energy of charges and fields

::: exercise exr:pot-three-in-line {level=1 kind=computation}
The charges $\qty{+3.0}{nC}$, $\qty{-2.0}{nC}$ and $\qty{+1.0}{nC}$ sit on the $x$ axis at $x = 0$, $\qty{5.0}{cm}$ and $\qty{10}{cm}$. (a) Find the energy of the set with @eq:pot-system-energy. (b) Check it with @eq:pot-half-sum. (c) How much work must you do to take the middle charge away to far away, with the other two held fixed?
:::

::: exercise exr:pot-ion-chain {level=3 kind=derivation}
A long row of ions has the charges $+e$ and $-e$ in turn, at the distance $a$ from each neighbour. (a) Show that the potential at one ion due to all the others is $V = \mp(2ke/a)\left(1 - \tfrac12 + \tfrac13 - \tfrac14 + \dots\right)$, with the minus sign at a positive ion. (b) The sum in the bracket is $\ln 2$. Use @eq:pot-half-sum to find the energy per pair of ions. (c) Take $a = \qty{0.282}{nm}$, the distance in a crystal of salt, and give the result in electronvolts. (d) For the cubic crystal of salt the same sum gives $1.748$ in place of $2\ln 2$ [@kittel2005]. Is the crystal bound more or less tightly than the row?
:::

::: exercise exr:pot-ball-inside-energy {level=2 kind=derivation}
Take a uniformly charged ball of radius $R$ and charge $Q$. (a) Integrate the energy density $u_E$ of @eq:pot-energy-density over the inside of the ball, and show that this part is $kQ^2/(10R)$. (b) Integrate $u_E$ over the outside, and show that this part is $kQ^2/(2R)$, the energy of a shell. (c) Check that the sum is @eq:pot-ball-energy. (d) Give the two parts for the ball of @ex:pot-ball.
:::

::: exercise exr:pot-proton-energy {level=2 kind=computation}
CODATA gives the radius of the charge of the proton as $\qty{0.84075}{fm}$ [@mohr2025]. (a) Treat the proton as a uniform ball of charge $e$ with this radius, and find its electric energy in MeV with @eq:pot-ball-energy. (b) What part of the rest energy of the proton, $\qty{938.3}{MeV}$, is this? (c) The neutron has no charge, yet its rest energy is $\qty{1.29}{MeV}$ larger than that of the proton [@mohr2025]. What does this tell you about the other parts of the energy of the two particles?
:::

::: exercise exr:pot-dome-spark {level=1 kind=context}
A Van de Graaff generator has a dome of radius $R = \qty{0.15}{m}$ charged to $V = \qty{300}{kV}$. (a) Find the charge on the dome. (b) Find the energy that it holds. (c) Find the field and the energy density $u_E$ in the air at the surface of the dome. (d) Compare them with the breakdown field and the largest energy density that air holds, from @est:pot-storm-energy. Can you charge this dome to $\qty{500}{kV}$?
:::

## Laplace's equation and relaxation

::: exercise exr:pot-laplace-check {level=1 kind=derivation}
(a) Use $\partial(1/r)/\partial x = -x/r^3$ from @der:pot-point-field to show that $\partial^2(1/r)/\partial x^2 = -1/r^3 + 3x^2/r^5$. Add the three second derivatives, and show that $V = kQ/r$ satisfies Laplace's equation, @eq:pot-laplace, everywhere except at $r = 0$. (b) The potential $V = x^2 - y^2$, with $x$ and $y$ in metres and $V$ in volts, satisfies Laplace's equation in the plane. Check @eq:pot-mean-value at the node $(1, 1)$ with the step $h = 0.5$.
:::

::: exercise exr:pot-poisson-slab {level=2 kind=derivation}
A wide flat slab, $-a \le x \le a$, carries the charge $\rho$ per volume, spread evenly. The potential depends only on $x$, and we put $V = 0$ at $x = 0$. (a) Solve @eq:pot-poisson inside the slab, and show that $V = -\rho x^2/(2\varepsilon_0)$. (b) Find the field inside from @eq:pot-gradient. Check it with Gauss's law and a box whose faces are at $-x$ and $x$. (c) Take $\rho = \qty{1.0e-6}{C/m^3}$ and $a = \qty{1.0}{cm}$. Find $V$ and $E$ at the face $x = a$.
:::

::: exercise exr:pot-relax-two {level=2 kind=computation}
A square box has $2 \times 2$ free nodes inside. Its top side is held at \qty{80}{V} and the other three sides at \qty{0}{V}. (a) By symmetry the two top nodes have one value $a$ and the two bottom nodes one value $b$. Start with \qty{0}{V} at the free nodes and do two sweeps as in @ex:pot-relax-hand. (b) Write @eq:pot-mean-value for a top node and for a bottom node, and solve for $a$ and $b$. (c) Check the result with the argument of @ex:pot-relax-hand: put each side in turn at \qty{80}{V}, and add the four values of one node.
:::

::: exercise exr:pot-earnshaw {level=3 kind=derivation}
Eight equal positive charges sit at the corners of a cube. A small positive test charge sits at the centre, where the field is zero. (a) Is the test charge in stable equilibrium? Use the mean value of the potential on a small sphere round the centre. (b) Show with Gauss's law that no point of empty space can have a field that points inward from every side. (c) Why can a fixed set of charges at rest never hold a charge in stable equilibrium?
:::

## The lab and the misconceptions

::: exercise exr:pot-tray-lab {level=2 kind=context}
In the lab of @sec:pot-tray-lab, the battery reads \qty{9.00}{V}. With the probe in the water next to the tins the meter reads $V_+ = \qty{7.86}{V}$ and $V_- = \qty{0.92}{V}$. On the centre line it reads \qty{4.96}{V} at $x = \qty{14}{cm}$, \qty{4.39}{V} at $x = \qty{15}{cm}$ and \qty{3.82}{V} at $x = \qty{16}{cm}$. (a) Is the reading at the centre what the symmetry predicts? (b) Find the field at the centre from the readings at $x = 14$ and $\qty{16}{cm}$. (c) Scale the two readings as in @sec:pot-tray-lab, and find the field again. Compare it with the model value \qty{0.73}{V/cm}. (d) How many volts are lost at each tin?
:::

::: exercise exr:pot-mis-zero {level=1 kind=computation}
A charge $+q$ sits at $x = 0$ and a charge $-2q$ at $x = d$. (a) Find the point between them where $V = 0$. (b) Find the field at that point. (c) Find the point on the $x$ axis where $\mathbf{E} = \mathbf{0}$, and the potential there.
:::
