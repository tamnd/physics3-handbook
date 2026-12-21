---
title: The equation of continuity
---

Water in a hose, air in a pipe and charge in a wire have one thing in common: none of them appears from nothing or vanishes. If the amount in a region goes up, it came in through the surface of the region. This bookkeeping is a law in integral form. The divergence theorem turns it into a law at each point, the equation of continuity, which holds for each conserved quantity that flows.

## The flow out of a region

Let a fluid have the density $\rho(\mathbf{r}, t)$, the mass per unit volume, and the velocity $\mathbf{v}(\mathbf{r}, t)$. In a short time $\mathrm{d}t$, the fluid that crosses a small patch of area $\mathrm{d}A$ fills a slanted prism of the volume $\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$, as Chapter 7 found for the flux of a flow. Its mass is $\rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$. So the vector $\rho\mathbf{v}$ is the flux density of mass: the mass per unit time and per unit area that crosses a surface at a right angle to the flow. Its unit is $\mathrm{kg/(m^2\,s)}$.

Take a region $V$ that is fixed in space, with the closed surface $S$, as in @fig:ith-fluid-box. The mass that leaves the region per unit time is the flux of $\rho\mathbf{v}$ out of $S$. If mass is not made or destroyed in the region, this is the rate at which the mass inside falls:
$$ \frac{\mathrm{d}}{\mathrm{d}t} \int_V \rho\,\mathrm{d}V = -\oint_S \rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-mass-integral}
This is the conservation of mass in integral form. It speaks of a region of any size and shape. The minus sign says that a flow out, with a positive flux, makes the mass inside fall.

::: figure fig:ith-fluid-box {fig=f3-08-fluid-box width=0.8}
A region fixed in space (the box) in a flow of a gas, drawn as arrows of $\rho\mathbf{v}$. More mass leaves through the right face than comes in through the left face, so the flux out of the box is positive (accent) and the mass inside falls. The shading of the box is the density, lighter at the later time.
:::

## The law at a point

The region is fixed, so the derivative by time can go inside the integral on the left of @eq:ith-mass-integral, as a partial derivative. The divergence theorem turns the right side into an integral over $V$. Both sides are then integrals over the same region:
$$ \int_V \left( \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) \right) \mathrm{d}V = 0 . $$
This holds for each region, so, as in @sec:ith-gauss-law, the integrand is zero at each point where it is continuous:
$$ \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0 . $$ {#eq:ith-continuity}
This is the **equation of continuity**: at each point, the density falls at the rate at which the flux density spreads out from the point. A positive divergence of $\rho\mathbf{v}$ means that more mass leaves a small box than enters it, so the density in the box falls.

The same steps work for each conserved quantity: you need its density and its flux density. For charge, the density is $\rho_q$ and the flux density is the current density $\mathbf{J}$, the current per unit area. The charge in a region changes only by the current through its surface, so
$$ \frac{\partial \rho_q}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:ith-charge-continuity}
E1 found the same equation for charge in @eq:mxw-continuity, from the equations of Maxwell. Here it comes from the bookkeeping of a region and from the divergence theorem, with no electromagnetism at all.

## Steady flow

In a steady flow nothing changes with time at a given point, so $\partial\rho/\partial t = 0$ and the equation of continuity becomes $\nabla\cdot(\rho\mathbf{v}) = 0$. The flux of $\rho\mathbf{v}$ out of any closed surface is then zero. Take the surface of a length of a pipe, as in @fig:ith-pipe: the two ends and the wall. No fluid crosses the wall, so the mass that comes in through the first end leaves through the second:
$$ \rho_1 v_1 A_1 = \rho_2 v_2 A_2 , $$ {#eq:ith-pipe}
with $A$ the area of each end and $v$ the speed there, at a right angle to the end. This form takes the density and the speed to be the same across each end; otherwise $\rho v$ stands for its mean value over the end. The product is the mass per unit time, $\dot{m}$, the same through each cut of the pipe. A liquid hardly changes its density, so for a liquid $\rho$ is the same at both ends, and the speed is larger where the pipe is narrow. For a liquid, the equation of continuity becomes $\nabla\cdot\mathbf{v} = 0$: the flow of a liquid has no divergence.

::: figure fig:ith-pipe {fig=f3-08-pipe width=0.9}
A pipe that narrows from the diameter \qty{5.0}{cm} to \qty{3.5}{cm}, with the flow lines of a gas. The surface for the law is the two cuts and the wall between them (accent). The lines crowd together in the narrow part, where the speed is larger. The numbers are those of @ex:ith-pipe: the same \qty{0.1414}{kg/s} through each cut.
:::

::: example ex:ith-pipe (Air through a narrow pipe)
Air flows in a pipe of the diameter $d_1 = \qty{0.050}{m}$ with the speed $v_1 = \qty{60}{m/s}$ and the density $\rho_1 = \qty{1.20}{kg/m^3}$. The pipe narrows to $d_2 = \qty{0.035}{m}$, where a sensor reads the density $\rho_2 = \qty{1.134}{kg/m^3}$. Find the mass per unit time, and the speed in the narrow part, first as for a liquid and then with the density that the sensor reads.

*Estimate.* The area goes as the square of the diameter, and $(5/3.5)^2$ is about 2, so the speed about doubles, to near \qty{120}{m/s}.

*Mass per unit time.* The first area is $A_1 = \pi d_1^2/4 = \qty{1.9635e-3}{m^2}$, and
$$ \dot{m} = \rho_1 v_1 A_1 = \qty{0.1414}{kg/s} . $$

*As for a liquid.* With the same density at both ends, @eq:ith-pipe gives the speed $v_\text{liq} = v_1 (d_1/d_2)^2 = \qty{122.4}{m/s}$ in the narrow part.

*With the density of the sensor.* The second area is $A_2 = \pi d_2^2/4 = \qty{9.621e-4}{m^2}$. By @eq:ith-pipe,
$$ v_2 = \frac{\dot{m}}{\rho_2 A_2} = \qty{129.6}{m/s} . $$

*Check.* The air at the narrow part is faster, so its pressure is lower, and air at a lower pressure is less dense: the density falls by 5.5 %. The same mass then needs a speed larger by the factor $1.20/1.134$, about 6 %. The units: $(\mathrm{kg/s})/((\mathrm{kg/m^3})\,\mathrm{m^2})$ is $\mathrm{m/s}$.
:::

In the example the air reaches \qty{130}{m/s} in the narrow part, more than a third of the speed of sound, and the rule for a liquid is off by about 6 %. In the air around a car on a road, at \qty{30}{m/s}, the density changes by less than 1 %, and the flow of the air obeys $\nabla\cdot\mathbf{v} = 0$ to that accuracy. Near the speed of sound the density changes by tens of percent, and you need the full equation.

## Charge at a junction

For a steady current, @eq:ith-charge-continuity gives $\nabla\cdot\mathbf{J} = 0$, and the current out of each closed surface is zero. Put a small closed surface about a junction of wires, as in @fig:ith-node-charge. The currents in the wires that cross it add up to zero, counted positive out of the surface. This is the junction rule of Kirchhoff. It is the equation of continuity for charge, for a surface that cuts wires.

::: figure fig:ith-node-charge {fig=f3-08-node-charge width=0.8}
(a) A closed surface (dashed) about a junction of three wires. A current of \qty{2.0}{A} comes in and \qty{1.2}{A} goes out on one wire, so in a steady state \qty{0.8}{A} goes out on the third (accent). (b) A closed surface about one plate of a capacitor. The current comes in on the wire and no current leaves, so the charge inside the surface grows.
:::

::: example ex:ith-node (A junction and a plate)
A current $I_1 = \qty{2.0}{A}$ flows into a junction, and $I_2 = \qty{1.2}{A}$ flows out on a second wire. (a) Find the current on the third wire in a steady state. (b) The third wire leads to one plate of a capacitor, and no current leaves the plate. Find the charge that the plate gains in the time $t = \qty{5.0e-3}{s}$.

*Estimate.* The two numbers differ by a little less than \qty{1}{A}, and a current of \qty{1}{A} moves \qty{1}{C} each second.

*Junction.* Take a closed surface about the junction. In a steady state no charge builds up inside, so the current out is zero: $I_3 = I_1 - I_2 = \qty{0.8}{A}$, out of the junction on the third wire.

*Plate.* Take a closed surface about the plate. The current $I_3$ comes in, and none goes out, so by the integral form the charge inside grows at the rate $I_3$. In the time $t$ the plate gains $Q = I_3 t = \qty{4.0e-3}{C}$.

*Check.* The charge on the plate grows by $I_3$ each second, so the plate does not stay in a steady state. The units: an ampere times a second is a coulomb.
:::

## What the equation hides

The equation of continuity needs a quantity that is conserved: one that is not made or destroyed, but only moved. Mass, charge and energy are of this kind. Heat is not, because a current in a wire or a reaction in a battery makes heat from other forms of energy. For a quantity that is made at the rate $s$ per unit volume, the right side of @eq:ith-continuity becomes $s$ instead of zero. The same holds for the atoms of a radioactive element, which decay as they move. For the energy in a solid body at rest, the flux density is the heat flux $\mathbf{q} = -\lambda\nabla T$ of Fourier's law in Chapter 5. Take a body whose conductivity $\lambda$ and heat capacity per unit volume are the same everywhere. The equation of continuity for its energy, with no source, then ties the rate of change of the temperature at a point to the divergence of the gradient of the temperature. That is the heat equation, which F4 solves; [@feynman1964, Chapter 3] derives it in this way.

The differential form also needs a smooth density and a smooth velocity. Across a shock wave, as the front of the blast of an explosion or the shock in front of a jet that flies faster than sound, the density jumps in a thin layer. There the derivatives are not defined, but the integral form @eq:ith-mass-integral still holds for a box across the shock. It gives the jump of the density from the jump of the speed. This is one reason why the programs that compute the flow of air around a jet use the integral form, cell by cell, and not the differential form.

::: check chk:ith-continuity
1. A river \qty{20}{m} wide flows at \qty{1.5}{m/s}. Downstream it widens to \qty{50}{m} with the same depth. Find its speed there, and say which law you use.
2. A flow of a liquid in a plane has the velocity $\mathbf{v} = k(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, with a constant $k$. Show that it obeys the equation of continuity for a liquid. Does the flow $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ obey it?
:::
