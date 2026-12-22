---
title: Faraday's and Ampère's laws in two forms
---

Lay a phone on a charging pad. No metal joins the two, and yet a current flows in the phone. The pad makes a magnetic field that changes all the time, and a changing magnetic field drives an electric field around a loop. The coil in the phone is such a loop.

This is Faraday's law of induction. It speaks of a loop, and so does Ampère's law. Stokes' theorem turns both into laws at a point, as the divergence theorem did for Gauss's law in @sec:ith-gauss-law. The three steps are the same: write the amount inside as an integral, use the theorem on the other side, and let the surface shrink.

## Faraday's law

Faraday's law says that a changing magnetic field drives an electric field around any closed loop. For a loop $C$ that is fixed in space, with a surface $S$ that has $C$ as its edge,
$$ \oint_C \mathbf{E}\cdot\mathrm{d}\mathbf{r} = -\frac{\mathrm{d}}{\mathrm{d}t} \int_S \mathbf{B}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-faraday-integral}
The left side is the emf around the loop, and the right side is minus the rate of change of the magnetic flux through it, as in @eq:far-integral. The directions of $C$ and $\hat{\mathbf{n}}$ go together by the right-hand rule. The minus sign is the rule of Lenz: the emf drives a current whose own field works against the change.

The loop is fixed, so the derivative by time goes inside the integral as $\partial\mathbf{B}/\partial t$. Stokes' theorem turns the left side into the flux of $\nabla\times\mathbf{E}$ through $S$:
$$ \int_S (\nabla\times\mathbf{E})\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -\int_S \frac{\partial \mathbf{B}}{\partial t}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$
This holds for each surface. Take a small flat disc at a point, with its normal along $\hat{\mathbf{x}}$, and let it shrink. The two fields must have the same $x$ component there. Discs along $\hat{\mathbf{y}}$ and $\hat{\mathbf{z}}$ do the same for the other components, so
$$ \nabla\times\mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t} . $$ {#eq:ith-faraday-differential}
This is Faraday's law at a point, @eq:far-curl. A changing magnetic field makes the electric field curl about each point, whether or not a wire is there. In a steady field $\nabla\times\mathbf{E} = \mathbf{0}$, and the electric field has a potential. @fig:ith-faraday-loop shows the field that a growing magnetic field makes.


::: figure fig:ith-faraday-loop {fig=f3-08-faraday-loop width=1}
A uniform magnetic field along $+z$ (dots, out of the page), inside a long coil, that grows at \qty{0.50}{T/s}. The induced electric field (arrows) runs in circles about the axis, clockwise as seen from $+z$, and grows in proportion to the distance from the axis. The circle of radius \qty{4.0}{cm} (accent) carries the emf \qty{2.513}{mV}.
:::

For a field that grows uniformly inside a long coil, the integral form gives $E = r\dot{B}/2$ on a circle of radius $r$ about the axis, as @ex:far-solenoid finds it. In @fig:ith-faraday-loop this is \qty{0.010}{V/m} at \qty{4.0}{cm}. The differential form checks it. The field $\mathbf{E} = \tfrac{1}{2}\dot{B}\,(y\,\hat{\mathbf{x}} - x\,\hat{\mathbf{y}})$ has the curl $(\partial E_y/\partial x - \partial E_x/\partial y)\,\hat{\mathbf{z}} = -\dot{B}\,\hat{\mathbf{z}}$, which is $-\partial\mathbf{B}/\partial t$, as @eq:ith-faraday-differential says.

## Ampère's law

Ampère's law says that a steady current drives a magnetic field around it. For a loop $C$ and a surface $S$ with $C$ as its edge,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\mathbf{r} = \mu_0 I_\text{enc} = \mu_0 \int_S \mathbf{J}\cdot\hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:ith-ampere-integral}
with $I_\text{enc}$ the current through $S$ and $\mathbf{J}$ the current density. This is @eq:bsv-ampere. Stokes' theorem on the left, and the same step with three small discs, give
$$ \nabla\times\mathbf{B} = \mu_0 \mathbf{J} . $$ {#eq:ith-ampere-differential}
Outside the wires, where $\mathbf{J} = \mathbf{0}$, the magnetic field has no curl, even though it runs in circles about them. @fig:ith-wire-ampere shows both sides of this for one wire.


::: figure fig:ith-wire-ampere {fig=f3-08-wire-ampere width=1}
(a) A long straight wire of radius \qty{1.0}{mm} with the current \qty{10}{A}, and circles of the magnetic field about it. The circle of radius \qty{5.0}{cm} (accent) has $B = \qty{40.0}{\mu T}$. (b) The size of the field against the distance from the axis. It grows in proportion to the distance inside the wire, where the curl is $\mu_0 J$. Outside it falls as one over the distance, and the curl is zero.
:::

::: example ex:ith-wire (The field of a thick wire)
A long copper wire of radius $a = \qty{1.0e-3}{m}$ carries the current $I = \qty{10}{A}$, spread evenly over its cut. Use $\mu_0 = \const{mu_0}$. Find the field at $s_1 = \qty{0.050}{m}$ from the axis, and check @eq:ith-ampere-differential inside the wire.

*Estimate.* A household current gives some tens of microtesla at a few centimetres, near the field of the Earth.

*Outside.* By symmetry the field runs in circles about the axis, with a size $B$ that depends only on $s$. A circle of radius $s_1$ gives $2\pi s_1 B_1 = \mu_0 I$, so
$$ B_1 = \frac{\mu_0 I}{2\pi s_1} = \qty{4.00e-5}{T} . $$

*Inside.* The current density is $J = I/(\pi a^2) = \qty{3.183e6}{A/m^2}$. A circle of radius $s$ inside the wire holds the current $J\pi s^2$, so $2\pi s B = \mu_0 J \pi s^2$ and $B = \tfrac{1}{2}\mu_0 J s$. So $\mathbf{B} = \tfrac{1}{2}\mu_0 J\,(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$, the turntable of @ex:ith-turntable with $\tfrac{1}{2}\mu_0 J$ in the place of $\omega$. Its curl is $\mu_0 J\,\hat{\mathbf{z}}$, with the size
$$ \mu_0 J = \qty{4.000}{T/m} , $$
as @eq:ith-ampere-differential says.

*Check.* At $s = a$ the two formulas give the same field, $\mu_0 I/(2\pi a) = \qty{2.0e-3}{T}$. The units: $(\mathrm{T\,m/A})(\mathrm{A/m^2}) = \mathrm{T/m}$.
:::

## A curl of zero and a circulation that is not

Outside the wire the field $\mathbf{B} = \mu_0 I\,\hat{\boldsymbol{\varphi}}/(2\pi s)$ has zero curl at each point. Yet its circulation around each loop that goes once round the wire is $\mu_0 I$. Stokes' theorem still holds. A surface on such a loop must cross the wire, where the curl is $\mu_0\mathbf{J}$, and all of the flux of the curl passes through the cut of the wire. A loop that does not go round the wire bounds a surface outside it, and its circulation is zero (@fig:ith-wire-hole).

::: figure fig:ith-wire-hole {fig=f3-08-wire-hole width=1}
The space about a long wire, seen along the wire. (a) A loop that goes round the wire bounds no surface outside it: each surface with that edge is crossed by the wire. The circulation of $\mathbf{B}$ around it is $\mu_0 I$ (accent). (b) A loop beside the wire bounds a surface outside the wire, where the curl is zero, and the circulation around it is zero. The loop is made of two arcs about the wire joined by two radial pieces. The field is stronger on the near arc, but that arc is shorter in the same ratio, and on the radial pieces the field is at a right angle to the path.
:::

So the region outside a wire is not simply connected (@sec:ith-stokes-theorem), and the magnetic field there has zero curl but no potential. Try to build one. Walk once round the wire and add up $\mathbf{B}\cdot\mathrm{d}\mathbf{r}$, and you are back at the start with $\mu_0 I$ on your list. A potential has one value at each point, so its change over a closed walk would be zero.

## Where Ampère's law fails

The divergence of a curl is zero, so @eq:ith-ampere-differential asks for $\nabla\cdot\mathbf{J} = 0$. By the equation of continuity, @eq:ith-charge-continuity, this holds only when the charge density does not change. Now charge a capacitor, as in @fig:ith-node-charge (b). A loop round the wire is the edge of a flat disc that the wire crosses, and also the edge of a bag that passes between the plates. The current through the disc is $I$, and through the bag it is zero. But the loop has only one circulation, so Ampère's law in this form is wrong while charge builds up. Maxwell mended it with a second term on the right, $\mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$, whose divergence makes up for the change of the charge. The full law is in @sec:mxw-equations. We found the flaw here without a measurement: two surfaces with one edge must have one flux of the curl.

::: check chk:ith-faraday-ampere
1. In @fig:ith-faraday-loop, find the electric field at \qty{2.0}{cm} from the axis, and the emf around a square of side \qty{4.0}{cm} centred on the axis in a plane at a right angle to it.
2. A field is $\mathbf{B} = k(-y\,\hat{\mathbf{x}} + x\,\hat{\mathbf{y}})$ in a region, with a constant $k$. Find the current density that makes it, and say which way the current flows.
3. Show that the field $\hat{\boldsymbol{\varphi}}/s$ has zero curl for $s > 0$, and find its circulation around the unit circle about the $z$ axis.
:::
