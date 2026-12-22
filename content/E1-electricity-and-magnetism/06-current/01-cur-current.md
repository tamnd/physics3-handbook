---
title: Electric current
---

Join the two charged plates of a capacitor with a wire, and charge flows for an instant. When the field inside the wire is zero, the flow stops (@sec:gau-conductors). Now put a battery in place of the capacitor, with a lamp in the loop, and the lamp shines for hours. The battery keeps a potential difference between the two ends of the wire. So the field inside is not zero, and the free charges move all the time. In this section we measure this motion: how much charge passes, and how fast the charges go.

## Charge that crosses a surface

Choose a surface $S$ across a wire, as in @fig:cur-cross-section. In a short time $\mathrm{d}t$ some charge crosses $S$ in one direction and some in the other. Let $\mathrm{d}Q$ be the net charge that crosses $S$ in the chosen direction.

::: definition def:cur-current (Electric current)
The **electric current** $I$ through a surface is the net charge that crosses the surface per unit time:
$$ I = \frac{\mathrm{d}Q}{\mathrm{d}t} . $$ {#eq:cur-current}
Its unit is the **ampere**, $\qty{1}{A} = \qty{1}{C/s}$. The direction of the current is the direction in which positive charge would move.
:::

::: figure fig:cur-cross-section {fig=e1-06-cross-section width=1}
(a) A piece of wire and one cross section $S$. The current is the charge that crosses $S$ in a time $\mathrm{d}t$, divided by $\mathrm{d}t$. (b) Positive charges that move to the right and negative charges that move to the left both carry positive charge to the right. Both give a current $I$ to the right.
:::

Why does the direction need a rule? Look at @fig:cur-cross-section(b). A negative charge that moves to the left takes negative charge away from the right side, and this has the same effect as a positive charge that moves to the right. Both give a current to the right. The free charges that move are the **charge carriers**. In a metal they are electrons, so the electrons move against the direction of the current. In salt water the carriers are positive sodium ions and negative chloride ions, which move in opposite directions, and both add to the current. The convention for the direction of $I$ is older than the discovery of the electron, and we keep it: in a circuit, the current leaves the $+$ terminal of a battery and goes round to the $-$ terminal.

Since 2019 the SI fixes the elementary charge at the exact value $e = \const{e}$. So a current of one ampere carries $1/e$, about $6.24 \times 10^{18}$, elementary charges across the surface each second. @fig:cur-current-scale shows some currents of daily life. They cover more than ten powers of ten.

::: figure fig:cur-current-scale {fig=e1-06-current-scale width=1}
Some currents on a log scale. A quartz watch takes about $\qty{1}{\mu A}$, a red LED $\qty{20}{mA}$, a phone charger $\qty{2}{A}$ at $\qty{5}{V}$, a kettle of $\qty{2}{kW}$ on $\qty{230}{V}$ about $\qty{9}{A}$, the starter motor of a car about $\qty{200}{A}$, and the peak of a typical stroke of lightning about $\qty{30}{kA}$ [@rakov2003].
:::

## Current density

The current tells us the total charge per time through a whole surface. To describe the flow at each point, we use a vector, as we did for the flux of the field in Chapter 3.

::: definition def:cur-current-density (Current density)
The **current density** $\mathbf{J}$ at a point is a vector in the direction of the current at that point. Its size is the current per unit area through a small surface at a right angle to $\mathbf{J}$. The current through any surface $S$ is the flux of $\mathbf{J}$ through it:
$$ I = \int_S \mathbf{J}\cdot\mathrm{d}\mathbf{A} . $$ {#eq:cur-current-flux}
The unit of $J$ is $\mathrm{A/m^2}$.
:::

This is the same integral as the electric flux of @def:gau-flux, with $\mathbf{J}$ in place of $\mathbf{E}$. Only the part of $\mathbf{J}$ along the normal of the surface counts. In a uniform wire of cross section $A$, the current density is the same at all points of the section and is along the wire, so $I = JA$.

Now connect $\mathbf{J}$ with the motion of the carriers. The carriers also move fast in random directions, but the random motions cancel when we take the mean over many carriers. What is left is a slow common motion along the wire. Its mean velocity is the **drift velocity** $\mathbf{v}_\mathrm{d}$.

::: derivation der:cur-drift (Current density and drift velocity)
A wire of cross section $A$ has $n$ carriers per unit volume, each with the charge $q$, and all drift at the speed $v_\mathrm{d}$ along the wire (@fig:cur-drift-volume). In a time $\mathrm{d}t$ each carrier moves the distance $v_\mathrm{d}\,\mathrm{d}t$. So the carriers that cross the end $S$ in $\mathrm{d}t$ are those in the cylinder of length $v_\mathrm{d}\,\mathrm{d}t$ behind $S$. The volume of this cylinder is $Av_\mathrm{d}\,\mathrm{d}t$, and it holds $nAv_\mathrm{d}\,\mathrm{d}t$ carriers. Their charge is
$$ \mathrm{d}Q = nqAv_\mathrm{d}\,\mathrm{d}t . $$
Divide by $\mathrm{d}t$, and then by $A$:
$$ I = nqAv_\mathrm{d} , \qquad \mathbf{J} = nq\mathbf{v}_\mathrm{d} . $$ {#eq:cur-drift}
For electrons, $q = -e$, and $\mathbf{J}$ points against $\mathbf{v}_\mathrm{d}$.
:::

::: figure fig:cur-drift-volume {fig=e1-06-drift-volume width=1}
The carriers that cross the end $S$ of a wire in a time $\mathrm{d}t$ are those in the shaded cylinder of length $v_\mathrm{d}\,\mathrm{d}t$. There are $nAv_\mathrm{d}\,\mathrm{d}t$ of them. The carriers are drawn positive. For electrons, the motion and the charge both change sign, and the current is the same.
:::

To use @eq:cur-drift we need $n$. In copper each atom gives about one free electron to the metal, so $n$ is the number of atoms per unit volume.

::: example ex:cur-drift-copper (The drift speed in a copper wire)
A copper wire with the cross section $A = \qty{1.0}{mm^2}$ carries the current $I = \qty{1.0}{A}$. Copper has the density $\qty{8933}{kg/m^3}$ and the molar mass $\qty{0.06355}{kg/mol}$, and it gives one free electron per atom. Find the drift speed of the electrons, and the time an electron needs to move $\qty{1.0}{m}$ along the wire.

One cubic metre of copper holds $\qty{8933}{kg}/\qty{0.06355}{kg/mol} = \qty{1.406e5}{mol}$ of atoms, so
$$ n = \qty{1.406e5}{mol/m^3} \times \const[4]{N_A} = \qty{8.47e28}{m^-3} . $$
By @eq:cur-drift the drift speed is
$$ v_\mathrm{d} = \frac{I}{neA} = \frac{\qty{1.0}{A}}{\qty{8.47e28}{m^-3} \times \const[4]{e} \times \qty{1.0e-6}{m^2}} = \qty{7.4e-5}{m/s} , $$
less than a tenth of a millimetre per second. To move $\qty{1.0}{m}$ the electron needs
$$ t = \frac{\qty{1.0}{m}}{\qty{7.4e-5}{m/s}} = \qty{1.4e4}{s} , $$
nearly four hours. A snail moves about $\qty{1}{mm/s}$, more than ten times faster.
:::

The drift is slow because $n$ is large. Each cubic millimetre of copper holds about $10^{20}$ free electrons, so a small drift of all of them carries a large charge.

## Why the lamp lights at once

If the electrons need hours to reach the lamp, why does the lamp light at once? Because the wire is already full of electrons, from end to end. When you close the switch, the electrons in the lamp start to move almost at the same instant as those near the battery. Think of a garden hose that is full of water. When you open the tap, water comes out of the far end at once. It is not the water that entered at the tap a moment before.

What moves fast is the field. When the switch closes, the charges at the battery move a little. This changes the field near them, the charges a little further along the wire move, and so on. The signal of the change runs along the wire as an electromagnetic wave, at a speed near that of light: about two thirds of $c$ in a typical cable. Chapter 13 finds the speed of such a wave, and shows that it is smaller in a material, such as the insulation of a cable. After a few times the travel time of the signal round the loop, a few nanoseconds for a loop of one metre, small charges have collected on the surface of the wire, and their field points along the wire at each point, also round the bends. This field drives the drift everywhere in the loop.

A field inside a conductor is new. In @sec:gau-conductors it was zero, but that holds only when the charges are at rest. In a wire that carries a current the charges move, and there is a field along the wire. For copper this field is small: for $\qty{1}{A}$ in $\qty{1}{mm^2}$ it is about $\qty{0.017}{V/m}$, as @sec:cur-ohm shows.

@fig:cur-speeds compares four speeds in the copper wire of @ex:cur-drift-copper. The random motion of the free electrons is fast. Classical physics gives a mean speed of $\sqrt{3k_\mathrm{B}T/m}$ at the temperature $T$, about $\qty{1.2e5}{m/s}$ at $\qty{20}{°C}$. Quantum physics gives a still larger speed, the Fermi speed, about $\qty{1.6e6}{m/s}$ for copper, which the quantum physics volumes derive. The drift is more than a billion times slower than the random motion, and the signal is a hundred times faster.

::: figure fig:cur-speeds {fig=e1-06-speeds width=1}
Four speeds in a copper wire that carries $\qty{1}{A}$ in $\qty{1}{mm^2}$, on a log scale: the drift speed of the electrons, $\qty{7.4e-5}{m/s}$; the speed of their random motion that classical physics gives at $\qty{20}{°C}$, $\qty{1.2e5}{m/s}$; the Fermi speed of quantum physics, $\qty{1.6e6}{m/s}$; and the speed of a signal along a cable, about $\qty{2e8}{m/s}$.
:::

## Charge is conserved: the continuity equation

Charge is never made or destroyed (@law:chg-conservation). So if a current leaves a closed region, the charge inside the region must fall.

::: derivation der:cur-continuity (The equation of continuity)
Take a closed surface $S$ with the charge $Q$ inside, as in @fig:cur-continuity(a), and let $\mathrm{d}\mathbf{A}$ point out of $S$. By @eq:cur-current-flux the net current out of $S$ is the flux of $\mathbf{J}$ through $S$. This current carries charge out of the region, and no charge is made or destroyed inside, so
$$ \oint_S \mathbf{J}\cdot\mathrm{d}\mathbf{A} = -\frac{\mathrm{d}Q}{\mathrm{d}t} . $$ {#eq:cur-continuity}
:::

::: figure fig:cur-continuity {fig=e1-06-continuity width=1}
(a) A closed surface $S$ with the charge $Q$ inside. The net current out of $S$, the flux of $\mathbf{J}$ through $S$, equals $-\mathrm{d}Q/\mathrm{d}t$. (b) A small box with the sides $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$. The current $J_x(x)\,\mathrm{d}y\,\mathrm{d}z$ enters through the left face, and the current $J_x(x + \mathrm{d}x)\,\mathrm{d}y\,\mathrm{d}z$ leaves through the right face.
:::

This is the **continuity equation**. It also has a form at each point. Apply it to the small box of @fig:cur-continuity(b). The net current out through the two faces at right angles to $x$ is $[J_x(x + \mathrm{d}x) - J_x(x)]\,\mathrm{d}y\,\mathrm{d}z = (\partial J_x/\partial x)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. The faces at right angles to $y$ and $z$ add the same terms with $J_y$ and $J_z$. The charge inside the box is the charge density of Chapter 2 times the volume $\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Divide by the volume. With $\rho$ here for the charge density,
$$ \frac{\partial J_x}{\partial x} + \frac{\partial J_y}{\partial y} + \frac{\partial J_z}{\partial z} = \nabla\cdot\mathbf{J} = -\frac{\partial \rho}{\partial t} . $$
The left side is the divergence of $\mathbf{J}$ (math3:N2). In the rest of this chapter $\rho$ is the resistivity, and we need only the integral form, @eq:cur-continuity.

In a **steady current** nothing changes with time, so no charge collects anywhere, and $\mathrm{d}Q/\mathrm{d}t = 0$ for every closed surface. The current that enters any region then equals the current that leaves it. Two results follow at once:

- In a wire without branches, the current is the same at every cross section, also where the wire is thin. In a thin part the current density is larger, and the carriers drift faster.
- At a junction where wires meet, the sum of the currents that enter equals the sum of the currents that leave. A later section of this chapter uses this as the junction rule of Kirchhoff to solve circuits.

The current is not used up in a lamp. The same current that enters the lamp leaves it, and returns to the battery. What the lamp uses is energy, as @sec:cur-emf shows.

::: check chk:cur-current
1. A wire carries $\qty{2.0}{A}$. How many electrons pass a cross section in one minute?
2. Three wires meet at a point. Wire 1 brings $\qty{3.0}{A}$ to the point, and wire 2 takes $\qty{1.2}{A}$ away. What does wire 3 carry, and in which direction?
3. Wire A has twice as many free electrons per volume as wire B. The two wires have the same cross section and carry the same current. Compare their drift speeds.
:::
