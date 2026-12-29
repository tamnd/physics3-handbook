---
title: Linear dielectrics
---

In most materials, in fields well below breakdown, the polarization is in proportion to the field and points along it. This section takes that rule, turns the problems of a dielectric into the boundary value problems of Chapter 1, and solves a slab, a cylinder, a sphere and a cavity in a uniform field. It ends with the energy of a dielectric and the force that pulls one into a capacitor.

## The linear medium

A **linear medium** has a polarization in proportion to the field at the same point,
$$ \mathbf{P} = \varepsilon_0\chi_\mathrm{e}\mathbf{E} , \qquad \mathbf{D} = \varepsilon_0\varepsilon_\mathrm{r}\mathbf{E} = \varepsilon\mathbf{E} , \qquad \varepsilon_\mathrm{r} = 1 + \chi_\mathrm{e} , $$ {#eq:fim-linear}
with the susceptibility $\chi_\mathrm{e}$ of E1 (@eq:cap-chi) and the permittivity $\varepsilon = \varepsilon_0\varepsilon_\mathrm{r}$. The relative permittivity $\varepsilon_\mathrm{r}$ is E1's dielectric constant $\kappa$. The rule as written assumes three things. $\mathbf{P}$ follows $\mathbf{E}$ in proportion (linear), it points along $\mathbf{E}$ whatever the direction (isotropic), and $\varepsilon_\mathrm{r}$ is the same at every point of the material (uniform). A crystal of quartz is linear but not isotropic, and a ferroelectric is not linear at all. In this book "linear" means all three, unless a section says otherwise.

In a linear medium the bound charge follows the free charge. With $\mathbf{P} = (\chi_\mathrm{e}/\varepsilon_\mathrm{r})\mathbf{D}$ and @eq:fim-gauss-d,
$$ \rho_\mathrm{b} = -\nabla\cdot\mathbf{P} = -\frac{\varepsilon_\mathrm{r} - 1}{\varepsilon_\mathrm{r}}\,\rho_\mathrm{f} . $$
Where there is no free charge, there is no bound charge in the volume either, and the potential obeys Laplace's equation inside each material. All the bound charge then sits on the surfaces. At a surface with no free charge, @eq:fim-boundary becomes two conditions on the potential:
$$ V_1 = V_2 , \qquad \varepsilon_1\frac{\partial V_1}{\partial n} = \varepsilon_2\frac{\partial V_2}{\partial n} . $$ {#eq:fim-potential-boundary}
These are the boundary value problems of Chapter 1, with a new condition in place of a fixed potential, and the uniqueness theorem holds for them too (@sec:bnd-uniqueness).

## A slab and a cylinder in a uniform field

A wide slab in a uniform field $E_0$ gives the two simplest cases. With the field across the slab, $D_\perp$ is continuous, so the field inside is $E_0/\varepsilon_\mathrm{r}$, the result of E1. With the field along the slab, $E_\parallel$ is continuous, so the field inside is $E_0$, and the slab does not change it at all. A body of any other shape lies between these two. Its field inside depends on how much of its bound charge faces the field.

A long cylinder across the field is the case that Chapter 1 solved for currents in water (@eq:bnd-contrast). With the permittivities in place of the conductivities, the field outside carries the factor $K = (\varepsilon_1 - \varepsilon_2)/(\varepsilon_1 + \varepsilon_2)$, for a cylinder of $\varepsilon_1$ in a medium of $\varepsilon_2$. The field inside the cylinder is uniform, $(1 - K)E_0$. For a cylinder in air this is $2E_0/(\varepsilon_\mathrm{r} + 1)$, half way in its form between the slab across the field and the slab along it.

## The dielectric sphere

::: derivation der:fim-dielectric-sphere (A dielectric sphere in a uniform field)
A sphere of radius $a$ and relative permittivity $\varepsilon_\mathrm{r}$ sits in vacuum in a field $E_0\hat{\mathbf{z}}$. Inside and outside, $V$ obeys Laplace's equation. Far away $V \to -E_0r\cos\theta$, and inside $V$ must be finite at the centre. The solutions of Chapter 1 with the same angle (@sec:bnd-spheres) are
$$ V_\text{in} = -Ar\cos\theta , \qquad V_\text{out} = -E_0r\cos\theta + \frac{B\cos\theta}{r^2} . $$
At $r = a$, $V_\text{in} = V_\text{out}$ gives $Aa = E_0a - B/a^2$. The condition on the normal derivative, $\varepsilon_\mathrm{r}\,\partial V_\text{in}/\partial r = \partial V_\text{out}/\partial r$, gives $\varepsilon_\mathrm{r}A = E_0 + 2B/a^3$. The two together give
$$ \mathbf{E}_\text{in} = \frac{3}{\varepsilon_\mathrm{r} + 2}\,\mathbf{E}_0 , \qquad \mathbf{p} = 4\pi\varepsilon_0a^3\,\frac{\varepsilon_\mathrm{r} - 1}{\varepsilon_\mathrm{r} + 2}\,\mathbf{E}_0 , $$ {#eq:fim-dielectric-sphere}
where $\mathbf{p} = 4\pi\varepsilon_0B\hat{\mathbf{z}}$ is the moment of the dipole term outside.
:::

The field inside is uniform, and so is the polarization, $\mathbf{P} = \varepsilon_0(\varepsilon_\mathrm{r} - 1)\mathbf{E}_\text{in}$. The result agrees with @sec:fim-polarization. A sphere with a uniform $\mathbf{P}$ makes the field $-\mathbf{P}/3\varepsilon_0$ inside, so the field inside is $\mathbf{E}_0 - \mathbf{P}/3\varepsilon_0$, and with $\mathbf{P} = \varepsilon_0(\varepsilon_\mathrm{r} - 1)\mathbf{E}_\text{in}$ this gives @eq:fim-dielectric-sphere again. The moment is $\tfrac43\pi a^3\mathbf{P}$, as @eq:fim-sphere-out requires.

This answers the question of the opening (@fig:fim-predict). A ball of glass with $\varepsilon_\mathrm{r} = 6$ has the field $3E_0/8$ at its centre, not $E_0/6$. A slab across the field carries all its bound charge on two faces that face the field, and cancels five sixths of it. A ball carries its bound charge as $P\cos\theta$, weaker toward its equator, and cancels less. As $\varepsilon_\mathrm{r}$ grows, the field inside falls toward zero and the moment grows toward $4\pi\varepsilon_0a^3E_0$, the polarizability of the conducting ball of @eq:bnd-polarizability (@fig:fim-dielectric-sphere). A drop of water, with $\varepsilon_\mathrm{r} = 78$, keeps less than 4 % of the field inside, and is almost a conductor for this purpose. At its poles the field outside is $3\varepsilon_\mathrm{r}E_0/(\varepsilon_\mathrm{r} + 2) = 2.93E_0$.

::: figure fig:fim-dielectric-sphere {fig=e4-03-dielectric-sphere width=1}
A dielectric sphere in a uniform field $E_0$ upward. (a) The lines of $\mathbf{E}$ for $\varepsilon_\mathrm{r} = 6$: they crowd toward the poles outside, and inside they run straight and far apart, with the field $3E_0/8$. (b) The field inside, in units of $E_0$, against $\varepsilon_\mathrm{r}$ on a log scale from 1 to 100, for the sphere, $3/(\varepsilon_\mathrm{r} + 2)$, the cylinder across the field, $2/(\varepsilon_\mathrm{r} + 1)$, and the slab across the field, $1/\varepsilon_\mathrm{r}$. Glass ($\varepsilon_\mathrm{r} = 6$) and water (78) are marked.
:::

## A cavity in a dielectric

Turn the problem inside out. A spherical hole in a large block of a linear material, with the field $\mathbf{E}_0$ in the material far from the hole, is the sphere with the roles swapped. The conditions are the same with $\varepsilon_\mathrm{r}$ replaced by $1/\varepsilon_\mathrm{r}$, which gives the field in the hole
$$ \mathbf{E}_\text{cav} = \frac{3\varepsilon_\mathrm{r}}{2\varepsilon_\mathrm{r} + 1}\,\mathbf{E}_0 . $$ {#eq:fim-cavity}
The field in the hole is larger than in the material, by up to a factor of $3/2$: 1.38 for glass and 1.49 for water. The bound charge on the wall of the hole is the reverse of the charge on a sphere. With the field upward, it is negative on the upper wall and positive on the lower wall, and its field inside adds to $\mathbf{E}_0$.

Two other holes give $\mathbf{E}$ and $\mathbf{D}$ a meaning that you could measure (@fig:fim-cavity). In a thin needle-shaped hole along the field, the walls are parallel to $\mathbf{E}$, and $E_\parallel$ is continuous, so the field in the hole is $\mathbf{E}$ of the material. In a thin flat hole across the field, the faces are normal to it, and $D_\perp$ is continuous, so the field in the hole is $\mathbf{D}/\varepsilon_0 = \varepsilon_\mathrm{r}\mathbf{E}$. Each of $\mathbf{E}$ and $\mathbf{D}/\varepsilon_0$ is the field that a small probe would feel in a hole of the right shape. The second part of this chapter uses the same two holes in a magnet.

::: figure fig:fim-cavity {fig=e4-03-cavity width=1}
Holes in a block of a dielectric with $\varepsilon_\mathrm{r} = 3$, in a uniform field $\mathbf{E}$ upward. (a) A needle along the field: the field in it is $\mathbf{E}$. (b) A sphere: the field in it is $\tfrac97\mathbf{E}$. (c) A flat disc across the field: the field in it is $\mathbf{D}/\varepsilon_0 = 3\mathbf{E}$. The bound charges on the walls are marked, none on the walls of the needle along their length.
:::

## The energy of a dielectric

To charge a system, carry small amounts of free charge $\delta\rho_\mathrm{f}$ from far away to points at the potential $V$. The work is $\delta W = \int V\,\delta\rho_\mathrm{f}\,\mathrm{d}V$. With $\delta\rho_\mathrm{f} = \nabla\cdot\delta\mathbf{D}$, an integration by parts over all space, and $-\nabla V = \mathbf{E}$, this becomes
$$ \delta W = \int \mathbf{E}\cdot\delta\mathbf{D}\,\mathrm{d}V , \qquad W = \frac12\int \mathbf{D}\cdot\mathbf{E}\,\mathrm{d}V \quad \text{(linear medium)} . $$ {#eq:fim-energy}
The second form holds when $\mathbf{D} = \varepsilon\mathbf{E}$, since then $\mathbf{E}\cdot\delta\mathbf{D} = \tfrac12\delta(\mathbf{D}\cdot\mathbf{E})$. In vacuum it is the $\tfrac12\varepsilon_0E^2$ of E1. In a dielectric it is $\varepsilon_\mathrm{r}$ times larger at the same field. The extra part is the work done to stretch the molecules or to turn them against the thermal motion, and it comes back when the field is removed.

## The pull on a dielectric

Slide a plastic sheet partway into a charged capacitor and let go. The sheet is pulled in. Let the plates have the width $w$ across the direction of motion, the gap $d$ and the length $L$, and let the sheet, of relative permittivity $\varepsilon_\mathrm{r}$, fill the gap to the depth $x$ (@fig:fim-pull). The two parts are capacitors side by side, so
$$ C(x) = \frac{\varepsilon_0w}{d}\,\bigl[\varepsilon_\mathrm{r}x + (L - x)\bigr] . $$
Held at a fixed voltage $V$ by a battery, the capacitor gains the energy $\tfrac12V^2\,\delta C$ as the sheet moves in by $\delta x$, while the battery does the work $V\,\delta Q = V^2\,\delta C$, twice as much. The rest, $\tfrac12V^2\,\delta C$, is the work done on the sheet:
$$ F = \frac12 V^2\frac{\mathrm{d}C}{\mathrm{d}x} = \frac{\varepsilon_0(\varepsilon_\mathrm{r} - 1)\,wV^2}{2d} . $$ {#eq:fim-pull}
With the charge held fixed instead, the force is $-\mathrm{d}(Q^2/2C)/\mathrm{d}x = (Q^2/2C^2)\,\mathrm{d}C/\mathrm{d}x$, the same at the same voltage.

The force does not depend on $x$, and the uniform field deep inside the capacitor cannot push the sheet sideways at all. The force acts at the edge of the plates, where the field bulges out. There the field has a part along the motion, and it pulls on the polarized sheet where the sheet passes through the bulge. The leading edge of the sheet, deep between the plates, sits in the uniform field and feels no sideways force. The bulge stays at the edge of the plates, and as the sheet slides in, the part of it in the bulge always looks the same. So the energy argument gets the force right without knowing the field there.

::: figure fig:fim-pull {fig=e4-03-pull width=1}
A sheet with $\varepsilon_\mathrm{r} = 3$ partway into a capacitor of gap $d$, seen from the side. The field lines bulge out at the right edge of the plates, and near the edge of the plates they pass at a slant through the part of the sheet just outside the plates. The bound charges there feel the part of the field along the motion, and the net force $F$ pulls the sheet in.
:::

::: example ex:fim-pull (The pull on a sheet at 100 V)
Plates \qty{10}{cm} wide sit \qty{1.0}{mm} apart at \qty{100}{V}. A sheet of plastic with $\varepsilon_\mathrm{r} = 3.0$, \qty{1.0}{mm} thick, lies partway in. Find the force that pulls it in, and compare it with the weight of a grain of salt, about \qty{0.1}{mg}.

*Estimate.* The energy density in the gap is $\tfrac12\varepsilon_0E^2$ with $E = \qty{1e5}{V/m}$, about \qty{0.04}{J/m^3}. A force is an energy per length, so over the cross-section of the gap, \qty{10}{cm} by \qty{1}{mm}, expect about $\qty{0.04}{J/m^3} \times \qty{1e-4}{m^2} = \qty{4e-6}{N}$.

*Solution.* @eq:fim-pull gives $F = \qty{8.854e-12}{F/m} \times 2.0 \times \qty{0.10}{m} \times (\qty{100}{V})^2/(2 \times \qty{1.0e-3}{m}) = \qty{8.9e-6}{N}$. The weight of \qty{0.1}{mg} is \qty{9.8e-7}{N}, so the pull is about nine grains of salt.

*Check.* @eq:fim-pull is the energy density times the cross-section $wd$ times $\varepsilon_\mathrm{r} - 1 = 2$, which is the factor that the estimate left out. The pull grows as $V^2$. At \qty{1}{kV} it would be \qty{0.89}{mN}, with a field of \qty{1}{MV/m} in the gap, a third of the field at which air breaks down.
:::

## Oil that rises between plates

A liquid behaves like the sheet. Dip two vertical plates into a dish of oil and connect them to a high voltage. The oil between the plates rises above the level outside (@fig:fim-rise). The force per width of @eq:fim-pull, spread over the gap $d$, is a pressure $\tfrac12\varepsilon_0(\varepsilon_\mathrm{r} - 1)E^2$ with $E = V/d$. It lifts a column of height $h$ until the weight of the column per area, $\rho gh$, balances it:
$$ h = \frac{\varepsilon_0(\varepsilon_\mathrm{r} - 1)E^2}{2\rho g} . $$ {#eq:fim-rise}

::: figure fig:fim-rise {fig=e4-03-rise width=1}
Two vertical plates \qty{2}{mm} apart dip into a dish of oil. (a) With no voltage, the oil stands a little higher between the plates than outside, drawn up by the surface tension. (b) At \qty{1}{kV} it rises by a further $h$; the height is drawn larger than it is. The field between the plates is the same $E$ above and below the surface of the oil. At the free surface the field lies along the surface and is the same on both sides, so it does not lift the oil there. The oil is drawn in by the bulging field at the lower edge of the plates, as the sheet is in @fig:fim-pull.
:::

::: example ex:fim-rise (Oil at 1 kV)
Two plates \qty{2.0}{mm} apart dip into cooking oil with $\varepsilon_\mathrm{r} = 3.0$ and a density of \qty{920}{kg/m^3}. How high does the oil rise at \qty{1.0}{kV}? How high could it rise before the air above it breaks down at about \qty{3}{MV/m}?

*Estimate.* The energy density $\tfrac12\varepsilon_0E^2$ at \qty{5e5}{V/m} is about \qty{1}{J/m^3}, a pressure of \qty{1}{Pa}. A column of oil \qty{0.1}{mm} high presses with \qty{0.9}{Pa}, so expect a fraction of a millimetre.

*Solution.* With $E = \qty{1.0e3}{V}/\qty{2.0e-3}{m} = \qty{5.0e5}{V/m}$, the pressure is $\tfrac12 \times \qty{8.854e-12}{F/m} \times 2.0 \times (\qty{5.0e5}{V/m})^2 = \qty{2.21}{Pa}$, and $h = \qty{2.21}{Pa}/(\qty{920}{kg/m^3} \times \qty{9.81}{m/s^2}) = \qty{0.245}{mm}$. At \qty{3}{MV/m}, six times the field, the height is 36 times larger, \qty{8.8}{mm}, at \qty{6}{kV} across the gap.

*Check.* Surface tension by itself raises oil in a gap of \qty{2}{mm} by about \qty{4}{mm}, so the electric rise at \qty{1}{kV} is a small change on top of it. It must be read as the difference between the level with the voltage on and off. The rise is in proportion to $\varepsilon_\mathrm{r} - 1$, so a measurement of $h$ and $E$ gives the permittivity of the liquid with no capacitance meter at all.
:::

::: check chk:fim-linear
1. A sphere of plastic with $\varepsilon_\mathrm{r} = 2.25$ sits in a field of \qty{1000}{V/m}. Find the field inside and the polarization.
2. A wide slab with $\varepsilon_\mathrm{r} = 4$ is tilted so that a uniform field $E_0$ outside meets it at $45°$ to its normal. Find the field inside and its angle to the normal.
3. A capacitor at fixed charge pulls a dielectric in. Does its voltage rise or fall as the dielectric enters, and where does the work on the dielectric come from?
:::
