---
title: Magnetic energy
---

The spark at a switch gives light, heat and a small crack of sound, and all this takes energy. But the open switch has cut off the battery, so the energy must come from the coil. It went in when the current started: the source had to push against the emf of the coil, and this work did not turn into heat. In this section we find how much energy a coil stores, and show that the energy sits in the magnetic field.

## The energy of a coil

::: derivation der:lac-inductor-energy (The energy of a coil)
Multiply @eq:lac-lr-ode by $I$:
$$ \mathcal{E}I = I^2R + LI\frac{\mathrm{d}I}{\mathrm{d}t} . $$
The left side is the power of the battery. The first term on the right is the power that heats the resistor (Chapter 6). The second term is the power that goes into the coil. While the current grows from 0 to $I$, the coil takes the energy
$$ U = \int_0^I LI'\,\mathrm{d}I' = \frac12 LI^2 . $$ {#eq:lac-inductor-energy}
The energy depends only on the current at the end, and not on how fast the current grew.
:::

::: lean der:lac-inductor-energy
Lean checks the integral of @eq:lac-inductor-energy, $\int_0^I LI'\,\mathrm{d}I' = \tfrac12 LI^2$, for any real $L$ and $I$, with the integral of Mathlib. The step from the power $LI\,\mathrm{d}I/\mathrm{d}t$ to this integral is not in Lean.
:::

@fig:lac-lr-energy shows the balance of power in an LR circuit. At first all the work of the battery goes into the coil. At the end all of it heats the resistor. The area between the two curves is $\tfrac12 LI_\mathrm{f}^2$. When the current falls, $\mathrm{d}I/\mathrm{d}t$ is negative and the coil gives energy back to the circuit. In @eq:lac-lr-fall the resistor takes all of it as heat.

::: figure fig:lac-lr-energy {fig=e1-11-lr-energy width=0.8}
The power in the LR circuit of @fig:lac-lr-circuit while the current grows, in units of $\mathcal{E}I_\mathrm{f}$. The battery gives $\mathcal{E}I$ (solid) and the resistor takes $I^2R$ (dashed). The shaded area between the curves is the energy that goes into the coil, $\tfrac12 LI_\mathrm{f}^2$.
:::

@eq:lac-inductor-energy has the form of the [kinetic energy]{.idx sub="analogy with a coil"} $\tfrac12 mv^2$ of M1 Mechanics, with $L$ in place of the mass and $I$ in place of the speed. So the trolley of @sec:lac-lr was a fair picture. A mass resists a change of its speed, and a coil resists a change of its current. A mass in motion keeps moving with no force, and a current in a coil with no resistance keeps flowing with no source. @sec:lac-lc uses this analogy.

## The energy is in the field

Chapter 4 found that a capacitor stores its energy in its electric field, with the energy density $u_E = \varepsilon_0E^2/2$ (@eq:pot-energy-density). A coil does the same with its magnetic field.

::: derivation der:lac-energy-density (The energy density of the magnetic field)
Take a long solenoid of $N$ turns, of length $\ell$ and cross-section $A$, as in @fig:lac-energy-density (a). Its field $B = \mu_0NI/\ell$ is uniform inside, and close to zero outside. Put @eq:lac-solenoid into @eq:lac-inductor-energy:
$$ U = \frac12\,\frac{\mu_0N^2A}{\ell}\,I^2 = \frac{1}{2\mu_0}\left(\frac{\mu_0NI}{\ell}\right)^2A\ell = \frac{B^2}{2\mu_0}\,A\ell . $$
The volume of the field is $A\ell$. So the energy per volume is
$$ u_B = \frac{B^2}{2\mu_0} . $$ {#eq:lac-energy-density}
:::

We found @eq:lac-energy-density for one shape of field, the uniform field of a solenoid, but it holds for every shape. A magnetic field $B$ at a point in a vacuum has the **energy density of the magnetic field** $u_B = B^2/(2\mu_0)$ there. The general proof uses Maxwell's equations [@griffiths2017]. For a field that is not uniform, the energy of the field is the integral of $u_B$ over the volume, and it is equal to $\tfrac12 LI^2$.

::: figure fig:lac-energy-density {fig=e1-11-energy-density width=1}
(a) A long solenoid cut along its axis. The field $\mathbf{B}$ is uniform in the shaded volume, of cross-section $A$ and length $\ell$, and close to zero outside. So the energy $\tfrac12 LI^2$ fills the volume $A\ell$. (b) The energy per volume of four fields, on a log scale. The fields are the magnetic field of the Earth, the electric field at which dry air breaks down, a magnetic field of $\qty{1}{T}$, and the field of an MRI magnet.
:::

::: example ex:lac-field-energy (Magnetic and electric fields)
Compare the energy density of a magnetic field of $B = \qty{1.0}{T}$, the field of a strong magnet in a laboratory, with the energy density of an electric field of $E = \qty{3.0e6}{V/m}$. Air breaks down near this electric field, so it is about the largest electric field in air.

Estimate first: $1/(2\mu_0)$ is about $\qty{4e5}{}$ in SI units, and $\varepsilon_0/2$ is about $\qty{4e-12}{}$, so the magnetic field wins by a large factor.

@eq:lac-energy-density gives
$$ u_B = \frac{B^2}{2\mu_0} = \qty{3.98e5}{J/m^3} , $$
and @eq:pot-energy-density gives
$$ u_E = \frac{\varepsilon_0E^2}{2} = \qty{39.8}{J/m^3} . $$
The magnetic field stores about ten thousand times as much energy per volume. This is one reason that motors and generators work with magnetic fields. @fig:lac-energy-density (b) compares the two with other fields. Check the unit: $\mathrm{T^2}/(\mathrm{N/A^2}) = (\mathrm{N/(A\,m)})^2\,\mathrm{A^2/N} = \mathrm{N/m^2} = \mathrm{J/m^3}$.
:::

::: estimate est:lac-mri (The energy of an MRI magnet)
A machine for [magnetic resonance imaging]{.idx key="MRI magnet!energy of"} (MRI) in a hospital has a superconducting coil with a field of about $B = \qty{3.0}{T}$. Take the field as uniform in a cylinder of radius $r = \qty{0.50}{m}$ and length $\ell = \qty{1.6}{m}$. The energy of the field is
$$ U = \frac{B^2}{2\mu_0}\,\pi r^2\ell \approx \qty{4.5e6}{J} . $$
A car of mass $m = \qty{1500}{kg}$ with this kinetic energy has the speed
$$ v = \sqrt{\frac{2U}{m}} \approx \qty{80}{m/s} , $$
about 280 km/h. The coil has no resistance, so the current flows for years with no source. If a part of the coil stops being a [superconductor]{.idx sub="quench of a magnet"}, it gets a resistance, and the energy turns into heat in a few seconds. The coil must be built so that this heat spreads over the whole coil.
:::

## Two coils and the symmetry of M

@sec:lac-inductance stated that $M_{12} = M_{21}$, and no symmetry of the two coils explains it: one can be large and the other small. The energy of the field shows why it is true.

::: derivation der:lac-mutual-symmetry (Why the two mutual inductances are equal)
Two coils start with no current. We bring them to the currents $I_1$ and $I_2$ in two orders, @fig:lac-two-orders.

Order 1. Keep coil 2 open and raise $I_1$ from 0 to its final value. The source of coil 1 does the work $\tfrac12 L_1I_1^2$. Then raise $I_2$ from 0, and keep $I_1$ fixed. The source of coil 2 does the work $\tfrac12 L_2I_2^2$. The changing $I_2$ also drives the emf $-M_{12}\,\mathrm{d}I_2/\mathrm{d}t$ in coil 1, so the source of coil 1 must do the extra work
$$ \int M_{12}\frac{\mathrm{d}I_2}{\mathrm{d}t}\,I_1\,\mathrm{d}t = M_{12}I_1I_2 . $$
Order 2 is the same with the coils in the other order, and it gives $M_{21}I_1I_2$ in place of $M_{12}I_1I_2$.

The end state is the same in both orders: the same currents make the same field, with the same energy. If the two orders needed different work, we could go out by the cheap order and back by the reverse of the dear one, and gain energy from nothing in each cycle. So $M_{12} = M_{21} = M$, and the energy of two coils is
$$ U = \frac12 L_1I_1^2 + \frac12 L_2I_2^2 + MI_1I_2 . $$ {#eq:lac-two-coil-energy}
:::

::: figure fig:lac-two-orders {fig=e1-11-two-orders width=0.75}
Two ways to bring two coils from no current to the currents $I_1$ and $I_2$, drawn in the plane of the two currents. Order 1 (solid): first $I_1$ with coil 2 open, then $I_2$ with $I_1$ fixed. Order 2 (dashed): first $I_2$, then $I_1$. The work on each leg is written beside it. The two orders end in the same state.
:::

The sign of $M$ depends on the directions in which we count the currents. When the fluxes of the two currents add in each coil, $M$ is positive. When they cancel in part, $M$ is negative, and so is the last term of @eq:lac-two-coil-energy.

The energy of a field is never negative, since $u_B \ge 0$ at each point. So @eq:lac-two-coil-energy is positive or zero for every pair of currents. Write $I_2 = -xI_1$ with a number $x$:
$$ U = \frac12 I_1^2\left(L_1 - 2Mx + L_2x^2\right) . $$
The bracket is smallest at $x = M/L_2$, where it is $L_1 - M^2/L_2$. This must not be negative, so
$$ M^2 \le L_1L_2 . $$ {#eq:lac-m-bound}
Two coils on one iron ring, as in the [ideal transformer]{.idx key="transformer!ideal"} of @sec:far-transformer, reach the bound. There each turn sees the same flux, and this flux is proportional to the number of turns times the current. So $L_1$ is proportional to $N_1^2$, $L_2$ to $N_2^2$ and $M$ to $N_1N_2$, with the same factor, and $M^2 = L_1L_2$.

::: check chk:lac-energy
1. A coil of $\qty{0.20}{H}$ carries $\qty{3.0}{A}$. How much energy does it store?
2. The current in a coil doubles. By what factor does its energy change?
3. Find the energy per volume of a magnetic field of $\qty{0.10}{T}$.
:::
