---
title: The equation of continuity
---

Water in a hose, air in a pipe and charge in a wire never appear from nothing or vanish. If the amount in a region goes up, it came in through the surface of the region. This bookkeeping is a law in integral form, and the divergence theorem turns it into a law at each point: the equation of continuity.

## The flow out of a region

Let a fluid have the density $\rho(\mathbf{r}, t)$ and the velocity $\mathbf{v}(\mathbf{r}, t)$. In a time $\mathrm{d}t$ the fluid that crosses a small patch of area $\mathrm{d}A$ fills a slanted prism of the volume $\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$, as in Chapter 7, with the mass $\rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$. So $\rho\mathbf{v}$ is the flux density of mass: the mass per unit time and per unit area through a surface at a right angle to the flow, in $\mathrm{kg/(m^2\,s)}$.

Take a region $V$ that is fixed in space, with the closed surface $S$, as in @fig:ith-fluid-box. If mass is not made or destroyed in the region, the mass inside falls at the rate at which the flux of $\rho\mathbf{v}$ carries it out through $S$:
$$ \frac{\mathrm{d}}{\mathrm{d}t} \int_V \rho\,\mathrm{d}V = -\oint_S \rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-mass-integral}
This is the conservation of mass in integral form. The minus sign says that a flow out, with a positive flux, makes the mass inside fall.

::: figure fig:ith-fluid-box {fig=f3-08-fluid-box width=0.8}
A region fixed in space (the box) in a flow of a gas, drawn as arrows of $\rho\mathbf{v}$. More mass leaves through the right face than comes in through the left, so the flux out is positive (accent) and the mass inside falls. The shading is the density, lighter at the later time.
:::

## The law at a point

The region is fixed, so the derivative by time goes inside the integral on the left of @eq:ith-mass-integral as a partial derivative, and the divergence theorem turns the right side into an integral over $V$:
$$ \int_V \left( \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) \right) \mathrm{d}V = 0 . $$
This holds for each region, so, as in @sec:ith-gauss-law, the integrand is zero at each point where it is continuous:
$$ \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0 . $$ {#eq:ith-continuity}
This is the **equation of continuity**. Where $\rho\mathbf{v}$ has a positive divergence, more mass leaves a small box than enters it, and the density in the box falls.

The same steps work for each conserved quantity that has a density and a flux density. For charge these are $\rho_q$ and the current density $\mathbf{J}$, the current per unit area, so
$$ \frac{\partial \rho_q}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:ith-charge-continuity}
@eq:mxw-continuity finds this equation from Maxwell's equations. Here it comes from nothing but bookkeeping and the divergence theorem, with no electromagnetism.

## Steady flow

In a steady flow nothing changes with time at a given point, so $\partial\rho/\partial t = 0$, $\nabla\cdot(\rho\mathbf{v}) = 0$ and the flux of $\rho\mathbf{v}$ out of any closed surface is zero. Take the surface of a length of a pipe, as in @fig:ith-pipe: the two ends and the wall. No fluid crosses the wall, so the mass that comes in through one end leaves through the other:
$$ \rho_1 v_1 A_1 = \rho_2 v_2 A_2 , $$ {#eq:ith-pipe}
with $A$ the area of each end and $v$ the speed there, at a right angle to the end; if $\rho$ and $v$ vary across an end, $\rho v$ stands for its mean value. The product is the mass per unit time, $\dot{m}$, the same through each cut. A liquid hardly changes its density, so its speed is larger where the pipe is narrow, and its equation of continuity becomes $\nabla\cdot\mathbf{v} = 0$.

::: figure fig:ith-pipe {fig=f3-08-pipe width=0.9}
A pipe that narrows from the diameter \qty{5.0}{cm} to \qty{3.5}{cm}, with the flow lines of a gas. The surface for the law is the two cuts and the wall between them (accent). The lines crowd together in the narrow part, where the speed is larger. The numbers are those of @ex:ith-pipe: the same \qty{0.1414}{kg/s} through each cut.
:::

::: example ex:ith-pipe (Air through a narrow pipe)
Air flows in a pipe of the diameter $d_1 = \qty{0.050}{m}$ with the speed $v_1 = \qty{60}{m/s}$ and the density $\rho_1 = \qty{1.20}{kg/m^3}$. The pipe narrows to $d_2 = \qty{0.035}{m}$, where a sensor reads the density $\rho_2 = \qty{1.134}{kg/m^3}$. Find the mass per unit time, and the speed in the narrow part, first as for a liquid and then with the density of the sensor.

*Estimate.* The area goes as the square of the diameter, and $(5/3.5)^2$ is about 2, so the speed about doubles.

*Mass per unit time.* The first area is $A_1 = \pi d_1^2/4 = \qty{1.9635e-3}{m^2}$, and
$$ \dot{m} = \rho_1 v_1 A_1 = \qty{0.1414}{kg/s} . $$

*As for a liquid.* With the same density at both ends, @eq:ith-pipe gives $v_\text{liq} = v_1 (d_1/d_2)^2 = \qty{122.4}{m/s}$.

*With the density of the sensor.* The second area is $A_2 = \pi d_2^2/4 = \qty{9.621e-4}{m^2}$. By @eq:ith-pipe,
$$ v_2 = \frac{\dot{m}}{\rho_2 A_2} = \qty{129.6}{m/s} . $$

*Check.* The faster air in the narrow part has a lower pressure and is 5.5 % less dense, so it needs a speed larger by the factor $1.20/1.134$, about 6 %. The units: $(\mathrm{kg/s})/((\mathrm{kg/m^3})\,\mathrm{m^2})$ is $\mathrm{m/s}$.
:::

At \qty{130}{m/s}, more than a third of the speed of sound, the rule for a liquid is off by about 6 %. Around a car at \qty{30}{m/s} the density changes by less than 1 %, and the air obeys $\nabla\cdot\mathbf{v} = 0$ to that accuracy. Near the speed of sound you need the full equation.

## Charge at a junction

For a steady current, @eq:ith-charge-continuity gives $\nabla\cdot\mathbf{J} = 0$, and the current out of each closed surface is zero. So the currents in the wires that cross a small closed surface about a junction, as in @fig:ith-node-charge, add up to zero, counted positive outward. This is the junction rule of Kirchhoff: the equation of continuity for a surface that cuts wires. A closed surface about one plate of a capacitor, as in (b) of the figure, lets current in and none out. So the charge inside grows at the rate of the current, and the state is not steady.

::: figure fig:ith-node-charge {fig=f3-08-node-charge width=0.8}
(a) A closed surface (dashed) about a junction of three wires. A current of \qty{2.0}{A} comes in and \qty{1.2}{A} goes out on one wire, so in a steady state \qty{0.8}{A} goes out on the third (accent). (b) A closed surface about one plate of a capacitor. Current comes in on the wire and none leaves, so the charge inside grows.
:::

## What the equation hides

The equation of continuity needs a conserved quantity, one that is only moved, never made or destroyed: mass, charge or energy. Heat is not: a current in a wire or a reaction in a battery makes heat from other forms of energy. For a quantity made at the rate $s$ per unit volume, the right side of @eq:ith-continuity becomes $s$ instead of zero. For the atoms of a radioactive element, which decay as they move, $s$ is negative. For the energy in a solid body at rest, the flux density is the heat flux $\mathbf{q} = -\lambda\nabla T$ of Fourier's law in Chapter 5. If $\lambda$ and the heat capacity per unit volume are constant, the equation ties the rate of change of the temperature to the divergence of its gradient: the heat equation, which F4 solves. [@feynman1964, Chapter 3] derives it in this way.

The differential form also needs a smooth density and velocity. Across a shock wave, as in front of a blast or of a jet faster than sound, the density jumps in a thin layer. The derivatives are not defined there, but the integral form @eq:ith-mass-integral still holds for a box across the shock, and gives the jump of the density from the jump of the speed. This is one reason why programs for the flow of air around a jet use the integral form, cell by cell.

::: check chk:ith-continuity
1. A river \qty{20}{m} wide flows at \qty{1.5}{m/s}. Downstream it widens to \qty{50}{m} with the same depth. Find its speed there, and say which law you use.
2. A flow of a liquid in a plane has the velocity $\mathbf{v} = k(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, with a constant $k$. Show that it obeys the equation of continuity for a liquid. Does the flow $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ obey it?
:::
