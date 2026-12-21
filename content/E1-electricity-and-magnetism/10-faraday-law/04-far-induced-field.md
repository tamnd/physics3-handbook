---
title: The induced electric field
---

In @sec:far-motional the wire moved, and the magnetic force $q\mathbf{v}\times\mathbf{B}$ on its charges was the emf. But in Faraday's ring the coil B is at rest, and so are the charges in its wire, before the current starts. The magnetic force on a charge at rest is zero. Yet a current starts in coil B when the field through it changes. Some force pushes charges that are at rest, and the only force that acts on a charge at rest, apart from gravity, is an electric force. So a changing magnetic field must make an electric field.

## The law for the field

The emf round a loop at rest is then the work per charge of this electric field once round the loop, $\oint \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell}$, where $\mathrm{d}\boldsymbol{\ell}$ is a small step along the loop, in the positive direction. Faraday's law for a loop at rest becomes a law for the field.

::: law law:far-faraday-field (Faraday's law for the electric field) {evidence=xp:far-kerst lean="none: Stokes' theorem on surfaces in R^3 is not in Mathlib at the pin"}
For every closed path $C$ that is at rest, and every surface $S$ with $C$ as its edge,
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\boldsymbol{\ell} = -\frac{\mathrm{d}}{\mathrm{d}t}\int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:far-integral}
The direction round $C$ and the normal $\hat{\mathbf{n}}$ of $S$ go together by the right-hand rule.
:::

The electric field of @eq:far-integral is the **induced electric field**. The path $C$ does not have to be a wire. It can be any closed curve, in a metal, in glass or in empty space. The field is there whether or not a wire is there to carry a current. A wire only shows it: its free charges move under the field, and a meter in the wire measures the current. This was Maxwell's view of Faraday's law, and it is one of the four equations of the field of Chapter 12.

Compare @eq:far-integral with @eq:pot-loop of Chapter 4. For the field of charges at rest the work round every closed path is zero, and the field is [conservative]{.idx key="conservative field"}. For the induced field the work round a path that encloses a changing flux is not zero. A charge that goes once round such a path gains energy, and a charge that goes round again gains it again. So the induced field is not conservative, and it has no potential: the voltage between two points depends on the path between them. Chapter 4 saw this coming: a field whose lines close on themselves.

@fig:far-curl-e shows the two kinds side by side. Both kinds push on a charge with the force $q\mathbf{E}$, and a charge cannot tell them apart at one point. The difference is in the pattern. The total electric field is the sum of the two. In a wire with a current, both are often present: the induced field drives the current, and charges on the surface of the wire make a conservative field that guides the current along the wire.

::: figure fig:far-curl-e {fig=e1-10-curl-e width=1}
Two kinds of electric field. (a) The field of charges at rest: the lines start on the positive charge and end on the negative one. Round every closed path the work of the field on a charge is zero. (b) The induced field round a region where $\mathbf{B}$ changes: the lines close on themselves, with no start and no end. Round each of them the work of the field on a charge is not zero.
:::

## The field of a changing solenoid

A [long solenoid]{.idx key="solenoid" sub="induced electric field of"} of radius $R$ has a uniform field $\mathbf{B}$ inside, along its axis, and almost no field outside (@eq:bsv-solenoid). Let the current in it grow, so that $B$ grows at the rate $\mathrm{d}B/\mathrm{d}t$. What induced field does it make, inside and outside?

The symmetry decides the shape. Turn the solenoid about its axis, or move it along its axis: it looks the same. So the induced field has the same size at all points at the distance $r$ from the axis, and it can point round the axis, along the radius, or along the axis. A part along the radius would give a flux out of a closed cylinder round the axis, and by Gauss's law (Chapter 3) that needs a charge inside, which there is not. For a part along the axis, take a rectangle in a plane through the axis, with two sides along the axis at different distances from it. The field $\mathbf{B}$ lies in the plane of the rectangle, so no flux crosses it, and by @eq:far-integral the work round it is zero. So the part along the axis has the same size at every distance. Far from the solenoid it must vanish, so it is zero everywhere. The lines of $\mathbf{E}$ are circles round the axis, as in @fig:far-solenoid-e.

::: figure fig:far-solenoid-e {fig=e1-10-solenoid-e width=0.8 interactive=induced-field}
The end of a long solenoid of radius $R$, seen along its axis. The field inside points out of the page and grows. The induced electric field goes round the axis in closed circles, clockwise here. Its size, shown by the length of the arrows, grows in proportion to $r$ inside and falls as $1/r$ outside.
:::

::: derivation der:far-solenoid-e (The induced field of a solenoid)
Take for $C$ a circle of radius $r$ round the axis, in a plane across the solenoid, and for $S$ the flat disc inside it, with the normal along $\mathbf{B}$. On the circle $\mathbf{E}$ is along the path and has the same size $E$ everywhere, so the left side of @eq:far-integral is $E \times 2\pi r$ in size.

<!-- phb:allow U003 R is the radius of the solenoid here, not a resistance -->
Inside the solenoid, $r < R$, the flux through the disc is $\pi r^2B$. So
$$ E \cdot 2\pi r = \pi r^2\frac{\mathrm{d}B}{\mathrm{d}t} , \qquad E = \frac{r}{2}\,\frac{\mathrm{d}B}{\mathrm{d}t} . $$ {#eq:far-e-inside}
<!-- phb:allow U003 R is the radius of the solenoid here, not a resistance -->
Outside, $r > R$, the field is zero beyond the winding, so the flux through the disc is $\pi R^2B$, whatever the radius $r$ of the circle:
<!-- phb:allow U003 R is the radius of the solenoid here, not a resistance -->
$$ E \cdot 2\pi r = \pi R^2\frac{\mathrm{d}B}{\mathrm{d}t} , \qquad E = \frac{R^2}{2r}\,\frac{\mathrm{d}B}{\mathrm{d}t} . $$ {#eq:far-e-outside}
The two agree at the winding. By Lenz's law, the field points round the axis in the direction in which a current would make a field against the growth of $\mathbf{B}$.
:::

::: lean der:far-solenoid-e
<!-- phb:allow U003 R is the radius of the solenoid here, not a resistance -->
Lean checks the two results for a solenoid of radius $R$ and a circle of radius $r > 0$. It takes the flux through the disc as $\pi r^2B$ for $r \le R$ and $\pi R^2B$ for $r \ge R$. When $B$ has a derivative, Lean shows that the flux has the derivative $\pi r^2\,\mathrm{d}B/\mathrm{d}t$ inside and $\pi R^2\,\mathrm{d}B/\mathrm{d}t$ outside. With $E \cdot 2\pi r$ equal to this rate, it shows @eq:far-e-inside for $r \le R$ and @eq:far-e-outside for $r \ge R$, and that $E$ is a continuous function of $r$, so the two agree at the winding. The left side of @eq:far-integral and the direction of $\mathbf{E}$ are assumptions in Lean.
:::

Inside, the field grows in proportion to the distance from the axis, as the speed of a point on a turning wheel does. Outside, it falls as $1/r$. Note the outside: there is no magnetic field there, but there is an electric field. A ring of wire round a solenoid, outside it, gets the emf $\pi R^2\,\mathrm{d}B/\mathrm{d}t$ whatever its size, although the field $\mathbf{B}$ is zero all along the wire. What the law needs is the flux through the ring, not the field at the wire.

::: example ex:far-solenoid (The induced field of a solenoid)
<!-- phb:allow U003 R is the radius of the solenoid here, not a resistance -->
A long solenoid of radius $R = \qty{5.0}{cm}$ has $n = \qty{1000}{m^-1}$, a thousand turns per metre. Its current grows at the steady rate of $\qty{10}{A/s}$. Find the induced field at $r = \qty{2.0}{cm}$ from the axis, at the winding, and at $\qty{10}{cm}$ from the axis.

The field inside is $B = \mu_0 n I$ (Chapter 8), so it grows at the rate
$$ \frac{\mathrm{d}B}{\mathrm{d}t} = \const[4]{mu_0} \times \qty{1000}{m^-1} \times \qty{10}{A/s} = \qty{0.0126}{T/s} . $$
At $r = \qty{2.0}{cm}$, inside, @eq:far-e-inside gives
$$ E = \frac{r}{2}\,\frac{\mathrm{d}B}{\mathrm{d}t} = \frac{\qty{0.020}{m}}{2} \times \qty{0.0126}{T/s} = \qty{1.3e-4}{V/m} . $$
At the winding the field is $5/2$ times as large, $\qty{0.31}{mV/m}$. At $\qty{10}{cm}$ from the axis, outside, @eq:far-e-outside gives
<!-- phb:allow U003 R is the radius of the solenoid here, not a resistance -->
$$ E = \frac{R^2}{2r}\,\frac{\mathrm{d}B}{\mathrm{d}t} = \frac{(\qty{0.050}{m})^2}{2 \times \qty{0.10}{m}} \times \qty{0.0126}{T/s} = \qty{1.6e-4}{V/m} . $$
@fig:far-e-vs-r shows the field at all distances. These fields are tiny: a fraction of a millivolt per metre. But round a coil of many turns, or round the iron core of a transformer with a large flux, the same law gives volts and kilovolts.
:::

::: figure fig:far-e-vs-r {fig=e1-10-e-vs-r width=0.8}
The size of the induced field of @ex:far-solenoid against the distance from the axis: a solenoid of radius \qty{5.0}{cm} whose field grows at \qty{0.0126}{T/s}. Inside, $E = (r/2)\,\mathrm{d}B/\mathrm{d}t$; outside, $E = (R^2/2r)\,\mathrm{d}B/\mathrm{d}t$. The largest field, \qty{0.31}{mV/m}, is at the winding. At $r = \qty{2.0}{cm}$ the field is \qty{0.13}{mV/m}.
:::

## The local form

@eq:far-integral holds for every closed path, also for a small one. By the theorem of Stokes (math3:N2, Chapter 15), the work of $\mathbf{E}$ round a small loop is the component of the curl $\nabla\times\mathbf{E}$ along the normal of the loop, times its area. The flux through the small loop is the component of $\mathbf{B}$ along the normal, times the area. So for every point and every direction of the normal,
$$ \nabla\times\mathbf{E} = -\frac{\partial\mathbf{B}}{\partial t} . $$ {#eq:far-curl}
This is Faraday's law in [local form]{.idx key="Faraday's law!local form"}. Where the magnetic field changes, the electric field curls round the change. Where $\mathbf{B}$ is steady, $\nabla\times\mathbf{E} = \mathbf{0}$, as in @eq:pot-curl of Chapter 4: electrostatics is the case of fields that do not change. The partial derivative $\partial/\partial t$ is at a fixed point. Outside the solenoid of @ex:far-solenoid, $\mathbf{B}$ is zero and does not change, so the curl of $\mathbf{E}$ is zero there, although $\mathbf{E}$ goes round in circles. You can check it: a field that falls as $1/r$ round an axis has no curl except on the axis, @fig:far-wedge-loops. In the same way, a whirl of water whose speed falls as $1/r$ turns no small paddle wheel that floats in it. The circulation comes from the flux in the middle.

::: figure fig:far-wedge-loops {fig=e1-10-wedge-loops width=0.8}
The work of the induced field of @ex:far-solenoid round two loops, each a wedge of $45^\circ$, drawn to scale. The field is at a right angle to the straight sides, so only the arcs give work. Inside the solenoid, between \qty{2}{cm} and \qty{4}{cm} from the axis, the outer arc gives more work than the inner arc. The net work, \qty{5.9}{\mu V}, is the rate of change of the flux through the wedge. Outside, between \qty{6}{cm} and \qty{10}{cm}, the field on the inner arc is larger, but the arc is shorter in the same ratio. The two arcs give the same work, and the net work is zero: the curl of $\mathbf{E}$ is zero where $\mathbf{B}$ does not change.
:::

## The betatron

The induced field does work on charges in empty space, with no wire. The [betatron]{.idx} uses it to speed up electrons, @fig:far-betatron. Electrons go round in a ring-shaped vacuum tube between the poles of an electromagnet that is fed with AC. In each quarter of a period the field grows from zero, and the induced field round the orbit pushes the electrons along it. They gain a little energy on each turn, and they go round about a million times before the field stops growing.

::: figure fig:far-betatron {fig=e1-10-betatron width=1}
The betatron (not to scale). (a) A cut through the machine: the poles of an electromagnet, shaped so that the field is stronger near the axis, and the ring-shaped vacuum tube in which the electrons go round. (b) Seen from above: the electrons move on a circle of radius $r_0$. The field through the circle grows, so an induced field $\mathbf{E}$ acts along the orbit and speeds the electrons up, while the field at the orbit keeps them on the circle.
:::

The field must do two things at once. The field at the orbit, $B_0$, bends the electrons into a circle of radius $r_0$. @eq:mag-radius shows that this needs $p = eB_0r_0$, where $p$ is the momentum of the electron; this holds also at speeds near the speed of light, with the momentum of special relativity. As the electrons gain momentum, $B_0$ must grow with $p$ to keep $r_0$ fixed. The flux $\Phi_B$ through the orbit gives the push. By @eq:far-integral the induced field at the orbit has the size $E = (\mathrm{d}\Phi_B/\mathrm{d}t)/(2\pi r_0)$, and by Newton's second law in the form $\mathrm{d}p/\mathrm{d}t = eE$,
$$ \frac{\mathrm{d}p}{\mathrm{d}t} = \frac{e}{2\pi r_0}\,\frac{\mathrm{d}\Phi_B}{\mathrm{d}t} . $$
For a fixed $r_0$, $p = eB_0r_0$ gives $\mathrm{d}p/\mathrm{d}t = er_0\,\mathrm{d}B_0/\mathrm{d}t$. The two agree if $\mathrm{d}\Phi_B/\mathrm{d}t = 2\pi r_0^2\,\mathrm{d}B_0/\mathrm{d}t$, so, from zero, $\Phi_B = 2\pi r_0^2 B_0$. The flux through the orbit must be twice the flux that a uniform field $B_0$ would give, $\pi r_0^2B_0$. The mean field inside the orbit must be twice the field at the orbit. This is the [two-to-one rule]{.idx key="betatron!two-to-one rule"} of the betatron, and the shaped poles of @fig:far-betatron(a) meet it: the field is stronger near the axis than at the orbit.

::: estimate est:far-betatron (The energy of a betatron)
A betatron has an orbit of radius $r_0 = \qty{0.20}{m}$. Its field at the orbit grows from zero to $B_0 = \qty{0.40}{T}$ in a quarter of a period of $\qty{60}{Hz}$, $\Delta t = \qty{4.2e-3}{s}$. By the two-to-one rule the flux through the orbit grows to
$$ \Phi_B = 2\pi r_0^2B_0 = 2\pi \times (\qty{0.20}{m})^2 \times \qty{0.40}{T} = \qty{0.10}{Wb} , $$
so the mean emf round the orbit is $\Phi_B/\Delta t = \qty{24}{V}$, and an electron gains about $\qty{24}{eV}$ on each turn. It moves at almost the speed of light, so it makes $c\Delta t/(2\pi r_0) = \const{c} \times \qty{4.2e-3}{s}/(2\pi \times \qty{0.20}{m}) \approx 1.0 \times 10^6$ turns, and it ends with about $\qty{24}{MeV}$. The momentum at the end gives the same: $pc = ecB_0r_0 = \const{e} \times \const{c} \times \qty{0.40}{T} \times \qty{0.20}{m} \approx \qty{3.8e-12}{J}$, which is $\qty{24}{MeV}$, much more than the rest energy of the electron, $\qty{0.51}{MeV}$. So the energy is $pc$, and the two ways agree.
:::

::: experiment xp:far-kerst (Kerst's betatron)
The idea of the betatron is older, but the first machines failed because the electrons did not stay on their orbit. In 1940 [Donald Kerst]{.idx key="Kerst, Donald W."}, at the University of Illinois, built the first betatron that worked, with the right shape of the poles and a good vacuum. It gave electrons an energy of $\qty{2.3}{MeV}$ [@kerst1941]. Electrons gained their energy in a vacuum, from an electric field made by a changing magnetic field, with no charge and no wire near them. Larger betatrons reached $\qty{300}{MeV}$ by 1950, and smaller ones made X-rays for hospitals and for the inspection of welds for many years.
:::

::: check chk:far-induced-field
1. In @ex:far-solenoid the current stops growing and stays at a steady value. What is the induced field then?
2. A ring of wire of radius $\qty{20}{cm}$ goes round the solenoid of @ex:far-solenoid, outside it, while the current grows at $\qty{10}{A/s}$. Find the emf in the ring. Does it depend on the radius of the ring?
3. Is the field $E = (r/2)\,\mathrm{d}B/\mathrm{d}t$ inside the solenoid a conservative field? Give the work of the field on a charge $q$ once round the circle of radius $r$.
:::
