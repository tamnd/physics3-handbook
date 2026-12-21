---
title: Dielectrics
---

In 1837 [Michael Faraday]{.idx key="Faraday, Michael"} built two equal capacitors, each a metal ball inside a metal shell. He filled the gap of one with shellac, glass or sulphur and left air in the other. Then he shared a charge between them. The one with the insulator always took more charge at the same voltage [@faraday1838]. An insulator in a capacitor is called a **dielectric**.

::: definition def:cap-kappa (Dielectric constant)
A dielectric that fills the space between the conductors multiplies the capacitance by a number $\kappa$, its **dielectric constant**:
$$ C = \kappa C_0 , $$ {#eq:cap-kappa}
where $C_0$ is the capacitance with vacuum between the conductors. $\kappa$ has no unit. It is also called the [relative permittivity]{.idx}.
:::

For air $\kappa$ is 1.0006, so air acts almost like vacuum, and for most plastics it is between 2 and 4. With the charge fixed, @eq:cap-kappa says that the voltage falls by $\kappa$, so the field in the dielectric falls by $\kappa$ too. Why does an insulator weaken the field? The answer is in its molecules.

## Molecules in a field

A molecule is neutral, but it has positive nuclei and negative electrons, and a field pushes them in opposite directions (@fig:cap-molecules). In a **non-polar molecule**, such as $\mathrm{CCl_4}$ or benzene, the centre of the electrons and the centre of the nuclei are at the same point. A field pulls the cloud of electrons a little against the field and pushes the nuclei a little along it. The molecule becomes a small dipole along the field, with a moment in proportion to $E$.

A **polar molecule**, such as water, has a dipole moment of its own, $p = \qty{6.2e-30}{C m}$ for water. With no field the molecules point in all directions, and their moments cancel. A field turns each one toward $\mathbf{E}$ with the torque $\mathbf{p}\times\mathbf{E}$ (@eq:efl-dipole-torque), but the collisions of the [thermal motion]{.idx} turn them back.

::: figure fig:cap-molecules {fig=e1-05-molecules width=1 interactive=molecules-align}
(a) A non-polar molecule, with no field and in a field $\mathbf{E}$. The field moves the cloud of electrons (tint) against $\mathbf{E}$ and the nucleus along $\mathbf{E}$, and the molecule gets a small dipole moment $\mathbf{p}$ along $\mathbf{E}$ (the shift is drawn much larger than it is). (b) Polar molecules, each with its own moment, with no field and in a field. The field turns them toward $\mathbf{E}$, but the thermal motion keeps most of them far from it; on average the moments add to a small part along $\mathbf{E}$.
:::

::: estimate est:cap-alignment (How well a field lines up water molecules)
A water molecule that turns from across the field to along it lowers its energy by $pE$ (@eq:efl-dipole-energy). In a field of \qty{1e6}{V/m} this is $\qty{6.2e-30}{C m} \times \qty{1e6}{V/m} = \qty{6.2e-24}{J}$. The energy of the thermal motion at room temperature is of the order of $k_\mathrm{B}T = \const[3]{k_B} \times \qty{293}{K} = \qty{4.0e-21}{J}$, about 650 times larger. So even a field of a third of the breakdown field of air turns the molecules only a little, and the mean moment along the field is a small part of $p$. It grows in proportion to $E$, and it falls when the temperature rises.
:::

Both kinds of molecule give a dipole moment along $\mathbf{E}$ that is in proportion to $E$. A polar molecule gives much more than a non-polar one. @fig:cap-kappa-liquids shows this in the data. The three liquids with non-polar molecules have $\kappa$ near 2. The liquids with polar molecules have $\kappa$ from 5.6 to 79. The thermal motion shows too. From 20 °C to 25 °C, $\kappa$ of water falls from 80.37 to 78.54, by 2.3 %, and $\kappa$ of benzene only from 2.284 to 2.274, by 0.4 % [@maryott1951].

::: figure fig:cap-kappa-liquids {fig=e1-05-kappa-liquids width=1}
The dielectric constant of eleven pure liquids at 25 °C, on a log scale, from the tables of the US National Bureau of Standards [@maryott1951]. Grey bars: liquids of non-polar molecules. Coloured bars: liquids of polar molecules.
:::

[Water]{.idx key="water" sub="dielectric constant of"} has $\kappa = 78.5$ at 25 °C. Two ions in water attract each other with a force $\kappa$ times smaller than in vacuum, because the water molecules around each ion turn toward it and cover part of its charge. This is why [salt dissolves]{.idx key="salt!dissolving in water"} in water and not in petrol.

## Polarization and bound charge

The field in a dielectric makes many small dipoles that point along $\mathbf{E}$. We describe them by their sum in a small volume.

::: definition def:cap-polarization (Polarization)
<!-- phb:allow U003 the p_i are the dipole moments of the molecules, not momenta -->
The **polarization density** $\mathbf{P}$ of a material, or its polarization for short, is its dipole moment per volume. If a small volume $\Delta V$ holds molecules with the moments $\mathbf{p}_i$, then $\mathbf{P} = \sum \mathbf{p}_i/\Delta V$. Its SI unit is $\mathrm{C\,m/m^3} = \mathrm{C/m^2}$.
:::

::: derivation der:cap-bound-charge (The bound charge on the face of a slab)
<!-- phb:allow U003 delta is the small shift of the charges, a length, and n the number of molecules per volume -->
Model each molecule as a charge $+q$ and a charge $-q$. Let the field move the positive charges a distance $\delta$ along $\mathbf{E}$ relative to the negative ones. With $n$ molecules per volume, $\mathbf{P} = nq\boldsymbol{\delta}$. Inside the slab the shifted charges still cancel. At the face toward which $\mathbf{P}$ points, a thin layer of thickness $\delta$ holds positive charges with no negative partners: the charge $nq\delta$ per area. The opposite face has a layer of negative charge. So a uniform polarization gives each face of the slab the **bound charge** per area
$$ \sigma_\mathrm{b} = \mathbf{P}\cdot\hat{\mathbf{n}} , $$ {#eq:cap-bound}
where $\hat{\mathbf{n}}$ is the outward normal of the face.
:::

::: lean der:cap-bound-charge
Lean checks the last step of this derivation for any vectors $\boldsymbol{\delta}$ and $\hat{\mathbf{n}}$, with the dot product of Mathlib: $nq(\boldsymbol{\delta}\cdot\hat{\mathbf{n}}) = (nq\boldsymbol{\delta})\cdot\hat{\mathbf{n}} = \mathbf{P}\cdot\hat{\mathbf{n}}$, which is @eq:cap-bound. Lean also checks @der:cap-slab-field for $\varepsilon_0 \ne 0$ and $1 + \chi_e \ne 0$: from $E = (\sigma - \varepsilon_0\chi_e E)/\varepsilon_0$ it shows @eq:cap-slab-field.
:::

The bound charge cannot leave the molecules, and the dielectric stays neutral as a whole. It is still a real charge, and it makes a field like any other charge (@fig:cap-bound-charge). If $\mathbf{P}$ is not uniform, bound charge can collect inside the material too. In this chapter $\mathbf{P}$ is uniform.

::: figure fig:cap-bound-charge {fig=e1-05-bound-charge width=1}
A dielectric slab between the plates of a capacitor, with the free charges $+\sigma$ and $-\sigma$ on the plates. The molecules are dipoles along the field. Inside the slab each $+$ end sits next to the $-$ end of the next molecule, and their charges cancel. At the faces they do not cancel: the face near the negative plate carries the bound charge $+\sigma_\mathrm{b}$, and the face near the positive plate carries $-\sigma_\mathrm{b}$.
:::

## The field in a dielectric

::: derivation der:cap-slab-field (The field in a dielectric that fills a capacitor)
Plates with the free charges $\pm\sigma$ have the field $E_0 = \sigma/\varepsilon_0$ between them with no dielectric. A dielectric that fills the gap has the bound charges $\mp\sigma_\mathrm{b}$ on its faces, next to the plates. These are two more sheets of charge, opposite to the free ones, and they give the field $\sigma_\mathrm{b}/\varepsilon_0$ against $E_0$. In the dielectric the field is
$$ E = \frac{\sigma - \sigma_\mathrm{b}}{\varepsilon_0} . $$
For most materials, $\mathbf{P}$ is in proportion to $\mathbf{E}$ while the field is not too strong:
$$ \mathbf{P} = \varepsilon_0\chi_e\mathbf{E} , $$ {#eq:cap-chi}
where the **electric susceptibility** $\chi_e$ is a number with no unit. Then $\sigma_\mathrm{b} = P = \varepsilon_0\chi_e E$, and $E = \sigma/\varepsilon_0 - \chi_e E$, so
$$ E = \frac{E_0}{1 + \chi_e} , \qquad \kappa = 1 + \chi_e . $$ {#eq:cap-slab-field}
At fixed charge the voltage $Ed$ falls by $1 + \chi_e$, so the capacitance grows by this factor: $\kappa = 1 + \chi_e$.
:::

A dielectric slab that fills only part of the gap shows the parts of the field separately (@fig:cap-slab-field). In the air between the plates and the slab the field is $E_0$. Inside the slab the field of the bound charge, $E_\mathrm{b} = \sigma_\mathrm{b}/\varepsilon_0$, points against $E_0$, and the sum is $E_0/\kappa$. The bound charge does not change the field outside the slab: its two sheets have opposite charges, and outside a pair of opposite sheets their fields cancel.

::: figure fig:cap-slab-field {fig=e1-05-slab-field width=1 interactive=dielectric-slide}
A slab with $\kappa = 3$ that fills two thirds of the gap. (a) The free charges on the plates and the bound charges on the faces of the slab. (b) The field along a line across the gap, positive downwards. The field $E_0$ of the free charges is dashed, and the field $-E_\mathrm{b}$ of the bound charges, only in the slab, is dotted. Their sum (solid) falls to $E_0/3$ in the slab.
:::

::: example ex:cap-glass (The field and the bound charge in a glass slab)
Two plates \qty{3.0}{mm} apart carry $\pm\qty{5.0}{µC/m^2}$. A glass slab with $\kappa = 6.0$ and a thickness of \qty{2.0}{mm} lies on the lower plate. Find the field in the air and in the glass, the bound charge and the voltage. By what factor did the slab raise the capacitance?

In the air, $E_0 = \sigma/\varepsilon_0 = \qty{5.0e-6}{C/m^2}/\const[4]{epsilon_0} = \qty{5.647e5}{V/m}$. In the glass, $E = E_0/\kappa = \qty{9.41e4}{V/m}$. The bound charge is $\sigma_\mathrm{b} = \varepsilon_0(\kappa - 1)E = (1 - 1/\kappa)\sigma = \qty{4.17}{µC/m^2}$, so the glass cancels five sixths of the free charge. The voltage is $V = E_0 \times \qty{1.0}{mm} + E \times \qty{2.0}{mm} = \qty{565}{V} + \qty{188}{V} = \qty{753}{V}$. With no slab it would be $E_0 \times \qty{3.0}{mm} = \qty{1694}{V}$. The charge is the same, so the capacitance grew by $1694/753 = 2.25$.
:::

The example is a case of two layers in series. A layer of thickness $d_i$ and dielectric constant $\kappa_i$ has the voltage $Ed_i = \sigma d_i/(\kappa_i\varepsilon_0)$, and the voltages of the layers add. So
$$ C = \frac{\varepsilon_0 A}{d_1/\kappa_1 + d_2/\kappa_2} , $$ {#eq:cap-layers}
the rule for capacitors in series (@eq:cap-series), with one capacitor for each layer.

::: example ex:cap-predict (The plastic sheet of the opening)
In @fig:cap-predict a plastic sheet with $\kappa = 2.3$ fills the lower half of the gap $d$. Answer the questions of the opening.

By @eq:cap-layers with $d_1 = d_2 = d/2$, $C = \varepsilon_0 A/(d/2 + d/4.6) = 1.39\,C_0$. With the battery connected, $V$ stays fixed, so the charge grows by 39 %. The field in the air is $\sigma/\varepsilon_0$, so it grows by 39 % too, and the field in the plastic is that value divided by 2.3. With the battery disconnected, $Q$ stays fixed, the field in the air does not change, and the voltage falls to $1/1.39 = 0.72$ of its value.
:::

## The displacement field

In a dielectric two kinds of charge make the field: the free charge, which we put on the conductors and can measure, and the bound charge, which depends on the field itself. Gauss's law counts both: $\oint \varepsilon_0\mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q_\text{free} + q_\text{b}$. The polarization pushes the charge $\oint\mathbf{P}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$ out through a closed surface. The bound charge left inside is therefore $q_\text{b} = -\oint\mathbf{P}\cdot\hat{\mathbf{n}}\,\mathrm{d}A$.

::: definition def:cap-displacement (The displacement field)
The **electric displacement** is
$$ \mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P} , $$ {#eq:cap-displacement}
in $\mathrm{C/m^2}$. Gauss's law becomes
$$ \oint_S \mathbf{D}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = q_\text{free} . $$ {#eq:cap-gauss-d}
In a material with @eq:cap-chi, $\mathbf{D} = \kappa\varepsilon_0\mathbf{E}$.
:::

The lines of $\mathbf{D}$ start and end only on free charge. In the capacitor of @fig:cap-slab-field, $D = \sigma$ in the air and in the slab, the same on both sides of each face. The lines of $\mathbf{E}$ start and end on all charge, so some of them end on the bound charge of the slab. The lines of $\mathbf{P}$ are only in the slab. @fig:cap-dep-lines shows the three.

::: figure fig:cap-dep-lines {fig=e1-05-dep-lines width=1}
The same slab, with $\kappa = 3$, between charged plates. (a) The lines of $\mathbf{D}$ run from plate to plate, with the same density in the air and in the slab. (b) The lines of $\mathbf{E}$: one line in three goes through the slab, and the other two end on its bound charge. (c) The lines of $\mathbf{P}$ are only in the slab, two for each three lines of $\mathbf{D}$, and run from the $-\sigma_\mathrm{b}$ face to the $+\sigma_\mathrm{b}$ face.
:::

The energy of a capacitor with a dielectric is $\tfrac12 CV^2$ with the larger $C$. Per volume of the dielectric this is $\tfrac12\kappa\varepsilon_0E^2 = \tfrac12 DE$. A slab near the edge of a charged capacitor is pulled in. At fixed charge, the energy $Q^2/(2C)$ falls as the slab goes in and $C$ grows, so the slab moves the way that lowers the energy. With the battery connected the slab is pulled in too: the force depends only on the charges and the field at that moment, and the battery gives twice the energy that the capacitor gains. The force comes from the field at the edge of the plates, which acts on the bound charges of the slab.

## Breakdown

A dielectric is an insulator only up to a field, its **dielectric strength**. Above it, a spark crosses the material. In a gas, the few free electrons gain enough energy between collisions to free more electrons. For dry air at sea level and a gap of a centimetre or more, the field is near \qty{3e6}{V/m}, the $E_\mathrm{b}$ of @eq:pot-sphere-limit; a narrower gap holds a somewhat larger field. Air heals after a spark. A solid keeps the damage. So a capacitor has a [rated voltage]{.idx key="capacitor!rated voltage of"} on its case, below the voltage at which its film breaks down. An [electrolytic capacitor]{.idx} connected the wrong way round can fail too.

@est:pot-storm-energy found that the field of air at breakdown holds at most about \qty{40}{J/m^3}. A solid film often holds a field many times larger than air does, and it lets the plates come closer. A dielectric holds $\tfrac12\kappa\varepsilon_0E^2$ per volume, so a film with both a large $\kappa$ and a large dielectric strength stores the most energy in a given volume.

::: check chk:cap-dielectrics
1. A capacitor of \qty{100}{pF} with air is filled with a liquid of $\kappa = 20.7$ (acetone). What is its capacitance?
2. The field in a dielectric with $\chi_e = 4.0$ is \qty{2.0e4}{V/m}. Find $P$ and $D$.
3. Why does $\kappa$ of water fall when it warms, while $\kappa$ of benzene hardly changes?
4. A slab of $\kappa = 4.0$, half as thick as the gap, lies on one plate of a capacitor $C_0$ and covers the whole plate. By what factor does the capacitance grow?
:::
