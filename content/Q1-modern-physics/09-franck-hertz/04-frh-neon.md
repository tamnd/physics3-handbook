---
title: Neon and its glow bands
---

Mercury needs an oven, because its vapour is thin at room temperature. Neon is a gas already, so a tube of neon works on a table. It also shows what the mercury tube hides: the places where the atoms are excited glow, and you can count them by eye.

## The levels of neon

A neon atom has ten electrons, and its outer shell 2p is full. To lift one of them takes far more energy than in mercury. The lowest excited levels form two groups, @fig:frh-ne-levels. In the first group one electron has moved from 2p to 3s, written $2p^5\,3s$. Its four levels lie between 16.619 and $\qty{16.848}{eV}$. In the second group the electron has moved to 3p, written $2p^5\,3p$, with ten levels between 18.382 and $\qty{18.966}{eV}$ [@kramida2026]. The ionization limit lies at $\qty{21.565}{eV}$. Below $\qty{16.6}{eV}$ an electron can only bounce off a neon atom.

::: figure fig:frh-ne-levels {fig=q1-09-ne-levels width=1}
The lowest levels of the neon atom, from the NIST Atomic Spectra Database [@kramida2026]. (a) A collision lifts the atom to a 3p level (dashed arrow). The atom falls to a 3s level with visible light, and from 3s to the ground with ultraviolet light of $\qty{73.6}{nm}$. (b) The two groups enlarged, with three of the visible lines. Their wavelengths are in nanometres in air.
:::

A neon atom in a 3p level falls to a 3s level and gives a photon of 1.8 to $\qty{2.1}{eV}$. These are the red, orange and yellow lines of neon, the light of a neon sign. The strongest of them in the NIST list lies at $\qty{692.95}{nm}$ in air. The brightest in the yellow lies at $\qty{585.25}{nm}$ and comes from the top 3p level at $\qty{18.966}{eV}$ to the top 3s level at $\qty{16.848}{eV}$. Each level carries a number $J$, which Volume Q2 explains as a measure of its angular momentum. Two of the 3s levels, those with $J = 1$, fall on to the ground state and give ultraviolet light of 73.59 and $\qty{74.37}{nm}$. Air and glass absorb such light at once. The other two 3s levels cannot reach the ground state with one photon, by the same rules of Q2 that hold $6^3P_0$ of mercury. An atom in one of them keeps its energy until a collision takes it away.

The ultraviolet photons hardly leave the gas. Another neon atom in the ground state soon absorbs a photon of $\qty{73.59}{nm}$, since the photon fits its step exactly. It then gives out a new photon in a random direction. The light passes from atom to atom and leaves the gas slowly. Light that a substance gives out at once after it absorbs light is called **fluorescence**. The coating of a fluorescent lamp does the same with a change of colour. It absorbs the ultraviolet line of mercury and gives out visible light. Fluorescence stops almost as soon as the light that drives it stops, @fig:frh-fluor-phos (a).

## The Franck-Hertz tube with neon

A school tube of neon holds the gas at about $\qty{10}{hPa}$ at room temperature [@lddidactic2013]. Its electrons leave a heated cathode, pass a first grid that controls the current, and speed up towards a second grid. The accelerating voltage $V_\mathrm{a}$ goes up to $\qty{80}{V}$, and a small retarding voltage keeps the slow electrons from the collector, as with mercury. The current shows maxima about $\qty{19}{V}$ apart. The two curves of the maker's leaflet give the spacings $\qty{18.5}{V}$ and $\qty{18.2}{V}$, at two settings of the control and retarding voltages.

::: experiment xp:frh-neon (The current curve and the glow of a neon tube)
A neon tube at about $\qty{10}{hPa}$ and room temperature has an accelerating voltage up to $\qty{80}{V}$. It gives current maxima $\qty{18.5}{V}$ apart in one run and $\qty{18.2}{V}$ apart in another. Red and yellow glowing layers form between the grids, one more for each rise of about $\qty{19}{V}$. There is one layer at $\qty{30}{V}$, two at $\qty{48}{V}$ and three at $\qty{68}{V}$ [@lddidactic2013].
:::

The spacings lie near the 3p group, from 18.38 to $\qty{18.97}{eV}$, and well above the 3s group. So the collisions in neon reach mostly the 3p levels, and the 3s levels less often. The faint side structure of each maximum comes from the 3s levels, which a collision reaches about $\qty{2}{eV}$ earlier [@lddidactic2013]. The spacing of $\qty{18.2}{V}$ lies a little below the lowest 3p level. Collisions with the 3s levels lower the mean loss, and the maxima of neon are broad. So the curves give the group of levels, not one level.

## Layers of light

In neon the light shows where the collisions happen. An atom lifted to a 3p level falls to 3s within some tens of nanoseconds. So the orange glow marks the places where electrons reach about $\qty{19}{eV}$. Near the first maximum the electrons reach that energy only close to the second grid, and a thin layer glows there. As $V_\mathrm{a}$ rises, the electrons reach the energy sooner, and the layer moves towards the cathode, @fig:frh-neon-bands (a). After the first collision an electron starts again nearly from rest and gains energy anew. When $V_\mathrm{a}$ has grown by about one more spacing, it reaches $\qty{19}{eV}$ a second time before the grid, and a second layer appears. Each layer is the same step as one maximum of the current, seen in light.

::: figure fig:frh-neon-bands {fig=q1-09-neon-bands width=1}
(a) The glowing layers between the grids in a simple model, at three accelerating voltages. The field between the grids is taken as uniform, and the layers follow from the line of (b). (b) The voltage at which $k$ layers are seen, from the leaflet of LD Didactic [@lddidactic2013], with the least-squares line. The dashed line at $\qty{80}{V}$ meets it at $k = 3.65$.
:::

::: example ex:frh-neon-layers (How many layers at 80 V?)
The leaflet sees one layer at $\qty{30}{V}$, two at $\qty{48}{V}$ and three at $\qty{68}{V}$. Fit a line through these points, and find how many layers glow at $\qty{80}{V}$, the top of the supply.

Write the voltage at which $k$ layers are seen as $V_k = V_0 + k\,\Delta V$. The mean of $k$ is 2, and the mean voltage is $\qty{48.667}{V}$. The least-squares slope is $\Delta V = [(-1)(30 - 48.667) + (1)(68 - 48.667)]\ \mathrm{V}/2 = \qty{19.00}{V}$, and the intercept is $V_0 = (48.667 - 2 \times 19.00)\ \mathrm{V} = \qty{10.67}{V}$. At $\qty{80}{V}$ the line gives $k = (80 - 10.67)/19.00 = 3.65$, so three layers glow, and a fourth would need $(10.67 + 4 \times 19.00)\ \mathrm{V} = \qty{86.67}{V}$.
:::

The slope of $\qty{19.0}{V}$ agrees with the spacing of the current maxima and with the 3p group. The intercept of $\qty{10.67}{V}$ is not an energy of neon. It holds the contact potential of the electrodes. It also holds the fact that a new layer is faint, so it is seen only some volts after it forms. Like the offset $V_\mathrm{c}$ of mercury, it drops out of the slope. Three points give no uncertainty worth quoting: they lie within $\qty{0.7}{V}$ of the line, and each reading is a judgement of the eye.

::: check chk:frh-neon
1. An electron of $\qty{17.5}{eV}$ hits a neon atom in the ground state. Which group of levels can it excite, and how much kinetic energy does it keep at the least?
2. The line at $\qty{640.22}{nm}$ in air ends on the 3s level at $\qty{16.6191}{eV}$. Take the refractive index of air as 1.00028. On which level does it start?
3. Why does a neon tube glow between the grids, while a mercury tube at $\qty{180}{°C}$ shows almost no light there?
:::
