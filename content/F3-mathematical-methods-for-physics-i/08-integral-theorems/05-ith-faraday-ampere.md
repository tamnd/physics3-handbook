---
title: Faraday's and Ampère's laws in two forms
---

@sec:ith-gauss-law turned Gauss's law from a law about closed surfaces into a law about points, with the divergence theorem. Two more laws of E1 speak of loops: Faraday's law of induction and Ampère's law. Stokes' theorem turns each of them into a law about the curl of a field at a point. It takes the same three steps: write the amount inside as an integral, use the theorem on the other side, and let the surface shrink.

## Faraday's law

Faraday's law says that a changing magnetic field drives an electric field around any closed loop. For a loop $C$ that is fixed in space, with a surface $S$ that has $C$ as its edge,
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\mathbf{r} = -\frac{\mathrm{d}}{\mathrm{d}t} \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-faraday-integral}
The left side is the emf around the loop, the work per unit charge that the field does on a charge carried once around it. The right side is minus the rate of change of the magnetic flux through the loop. This is the integral form of E1, @eq:far-integral. The directions of $C$ and $\hat{\mathbf{n}}$ go together by the right-hand rule, and the minus sign is the rule of Lenz: the emf drives a current whose own field works against the change.

The loop is fixed, so the derivative by time goes inside the integral as $\partial\mathbf{B}/\partial t$. Stokes' theorem turns the left side into the flux of $\nabla\times\mathbf{E}$ through $S$:
$$ \int_S (\nabla\times\mathbf{E})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -\int_S \frac{\partial \mathbf{B}}{\partial t}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$
This holds for each surface. Take a small flat disc at a point, with its normal along $\hat{\mathbf{x}}$: the two integrands have the same $x$ component there. Do the same with $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$, and the vectors are equal:
$$ \nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} . $$ {#eq:ith-faraday-differential}
This is Faraday's law at a point, the form of @eq:far-curl in E1. A changing magnetic field at a point makes the electric field curl about that point, whether or not a wire is there to carry a current. In a field that does not change, $\nabla\times\mathbf{E} = \mathbf{0}$, and the electric field has a potential, as in E1. @fig:ith-faraday-loop shows the field that a growing magnetic field makes.


::: figure fig:ith-faraday-loop {fig=f3-08-faraday-loop width=1}
A uniform magnetic field along $+z$ (dots, out of the page), inside a long coil, that grows at \qty{0.50}{T/s}. The induced electric field (arrows) runs in circles about the axis, clockwise as seen from $+z$, and grows in proportion to the distance from the axis. The circle of radius \qty{4.0}{cm} (accent) carries the emf \qty{2.513}{mV}.
:::

::: example ex:ith-faraday (The field inside a growing coil)
Inside a long coil of radius \qty{10}{cm} the magnetic field is uniform, along $+z$, and grows at the rate $\dot{B} = \qty{0.50}{T/s}$. Find the emf around a circle of radius $r = \qty{0.040}{m}$ about the axis, and the electric field on it. Then check the differential form.

*Estimate.* The circle has an area of about \qty{5e-3}{m^2}, so the emf is about $\qty{5e-3}{m^2} \times \qty{0.5}{T/s} = \qty{2.5e-3}{V}$. The circle is about \qty{0.25}{m} long, so the field is near \qty{0.01}{V/m}.

*Integral form.* The flux through the disc is $B\pi r^2$, so by @eq:ith-faraday-integral the size of the emf is $\pi r^2 \dot{B} = \qty{2.513e-3}{V}$. By symmetry the field runs along the circle with the same size $E$ at each point, so the emf is $2\pi r E$, and
$$ E = \frac{r\dot{B}}{2} = \qty{0.010}{V/m} . $$
The minus sign makes the field run clockwise as seen from $+z$, so that a current in a ring of wire would make a field along $-z$, against the growth.

*Differential form.* The field of the circles of all radii is $\mathbf{E} = \tfrac{1}{2}\dot{B}\,(y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}})$. Its curl has the $z$ component $\partial E_y/\partial x - \partial E_x/\partial y = -\tfrac{1}{2}\dot{B} - \tfrac{1}{2}\dot{B} = -\dot{B}$, which is $-\partial B_z/\partial t$, as @eq:ith-faraday-differential says.

*Check.* The units: a metre times a tesla per second is a volt per metre, since a tesla is a volt second per square metre.
:::

## Ampère's law

Ampère's law says that a steady current drives a magnetic field around it. For a loop $C$ and a surface $S$ with $C$ as its edge,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\mathbf{r} = \mu_0 I_\text{enc} = \mu_0 \int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:ith-ampere-integral}
with $I_\text{enc}$ the current through $S$ and $\mathbf{J}$ the current density. This is @eq:bsv-ampere of E1. Stokes' theorem on the left, and the same step with three small discs, give
$$ \nabla\times\mathbf{B} = \mu_0 \mathbf{J} . $$ {#eq:ith-ampere-differential}
At each point, the curl of the magnetic field is $\mu_0$ times the current density there. Outside the wires, where $\mathbf{J} = \mathbf{0}$, the magnetic field has no curl, even though it runs in circles about the wires. @fig:ith-wire-ampere shows both sides of this for one wire.


::: figure fig:ith-wire-ampere {fig=f3-08-wire-ampere width=1}
(a) A long straight wire of radius \qty{1.0}{mm} with the current \qty{10}{A}, and circles of the magnetic field about it. The circle of radius \qty{5.0}{cm} (accent) has $B = \qty{40.0}{\mu T}$. (b) The size of the field against the distance from the axis. It grows in proportion to the distance inside the wire, where the curl is $\mu_0 J$, and falls as one over the distance outside, where the curl is zero.
:::

::: example ex:ith-wire (The field of a thick wire)
A long copper wire of radius $a = \qty{1.0e-3}{m}$ carries the current $I = \qty{10}{A}$, spread evenly over its cut. Use $\mu_0 = \const{mu_0}$. Find the field at $s_1 = \qty{0.050}{m}$ from the axis and the current density, and check @eq:ith-ampere-differential inside the wire.

*Estimate.* The field of a household current at a few centimetres is near the field of the Earth, some tens of microtesla.

*Outside.* By symmetry the field runs in circles about the axis, with a size $B$ that depends only on the distance $s$. A circle of radius $s_1$ gives $2\pi s_1 B_1 = \mu_0 I$, so
$$ B_1 = \frac{\mu_0 I}{2\pi s_1} = \qty{4.00e-5}{T} . $$

*Inside.* The current density is $J = I/(\pi a^2) = \qty{3.183e6}{A/m^2}$. A circle of radius $s$ inside the wire holds the current $J\pi s^2$, so $2\pi s B = \mu_0 J \pi s^2$ and $B = \tfrac{1}{2}\mu_0 J s$. In Cartesian form, $\mathbf{B} = \tfrac{1}{2}\mu_0 J\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, the field of a turntable of @ex:ith-turntable with $\omega$ replaced by $\tfrac{1}{2}\mu_0 J$. Its curl is twice that, $\mu_0 J\,\hat{\mathbf{z}}$, with the size
$$ \mu_0 J = \qty{4.000}{T/m} , $$
as @eq:ith-ampere-differential says.

*Check.* At $s = a$ the two formulas give the same field, $\mu_0 I/(2\pi a) = \qty{2.0e-3}{T}$. The units: a tesla per metre is $\mu_0$, in $\mathrm{T\,m/A}$, times $\mathrm{A/m^2}$.
:::

## A curl of zero and a circulation that is not

Outside the wire the field is $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$, and its curl is zero at each point. Yet the circulation around each loop that goes once round the wire is $\mu_0 I$, and not zero. Stokes' theorem is not broken. A surface with such a loop as its edge must cross the wire, where the curl is $\mu_0\mathbf{J}$, and all of the flux of the curl passes through the cut of the wire. A loop that does not go round the wire bounds a surface outside the wire, and its circulation is zero, as @fig:ith-wire-hole shows.

::: figure fig:ith-wire-hole {fig=f3-08-wire-hole width=1}
The space about a long wire, seen along the wire. (a) A loop that goes round the wire bounds no surface outside it: each surface with that edge is crossed by the wire. The circulation of $\mathbf{B}$ around it is $\mu_0 I$ (accent). (b) A loop beside the wire bounds a surface outside the wire, where the curl is zero, and the circulation around it is zero. The loop is made of two arcs about the wire joined by two radial pieces. The field is stronger on the near arc, but that arc is shorter in the same ratio, and on the radial pieces the field is at a right angle to the path.
:::

So the region outside a wire is not simply connected, and the magnetic field there has zero curl but no potential. Try to build one: walk once round the wire, adding up $\mathbf{B}\cdot\mathrm{d}\mathbf{r}$, and you come back to the start with the extra amount $\mu_0 I$. A single valued potential cannot do that. This is the limit that @sec:ith-stokes-theorem named. Zero curl is enough for a potential in a region where each loop bounds a surface inside the region; in a region with a hole it may not be.

## Where Ampère's law fails

Take the divergence of @eq:ith-ampere-differential. The divergence of a curl is zero, so the law asks for $\nabla\cdot\mathbf{J} = 0$. By the equation of continuity, @eq:ith-charge-continuity, this holds only when the charge density does not change. Now charge a capacitor, as in @ex:ith-node. Take a loop round the wire, and two surfaces with that loop as their edge: a flat disc that the wire crosses, and a bag that passes between the plates. The current through the disc is $I$, and the current through the bag is zero, but the circulation around the loop is one number. So Ampère's law in this form is wrong while charge builds up. Maxwell mended it with a second term on the right, $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$, whose divergence makes up the change of the charge. E1 gives the full law in @sec:mxw-equations. The theorems of this chapter found the flaw without one measurement: two surfaces with one edge must have one flux of the curl.

::: check chk:ith-faraday-ampere
1. In @ex:ith-faraday, find the electric field at \qty{2.0}{cm} from the axis, and the emf around a square of side \qty{4.0}{cm} centred on the axis in a plane at a right angle to it.
2. A field is $\mathbf{B} = k(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ in a region, with a constant $k$. Find the current density that makes it, and say which way the current flows.
3. Show that the field $\hat{\boldsymbol{\varphi}}/s$ has zero curl for $s > 0$, and find its circulation around the unit circle about the $z$ axis.
:::
