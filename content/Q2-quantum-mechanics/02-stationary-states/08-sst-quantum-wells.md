---
title: Wells made of crystal
---

The chapter began with the light that thin layers of gallium arsenide absorb. Now you have the tools to compute its lines. It is a hard test, because nothing in the calculation is fitted to the lines.

## A sandwich with two wells

A layer of gallium arsenide, GaAs, lies between two layers of a crystal in which a part of the gallium is replaced by aluminium. The atoms of the two crystals sit on nearly the same grid, so one grows on the other without a break.

In a crystal at rest and in the dark, all electrons sit in bonds. To lift one of them out of its bond, so that it can travel, takes a fixed energy $E_\mathrm{g}$. For GaAs at $\qty{2}{K}$ it is $\qty{1.519}{eV}$. In the crystal with aluminium it is about $\qty{0.25}{eV}$ more. So a free electron has less energy inside the thin layer than outside. The layer is a well for it, $\qty{0.155}{eV}$ deep (@fig:sst-sandwich). Such a layer is called a **quantum well**.

The electron leaves an empty place behind, a hole. The other electrons move up into it one after the other, so the hole travels too, like a particle with a positive charge. For the hole the layer is a second well, with the remaining $\qty{0.095}{eV}$ of depth.

One more thing changes. The atoms of the crystal act on an electron at every step. To a good approximation all this can be put into one number: the electron answers to a force as if it had another mass. In GaAs this *effective mass* is $0.067\,m_\mathrm{e}$ for the electron and about $0.38\,m_\mathrm{e}$ for the hole, across the layer. The volumes on solids explain why. Here we take the two masses from other measurements.

::: figure fig:sst-sandwich {fig=q2-02-sandwich width=1}
The energies across a layer of $\qty{14}{nm}$. The upper line is the lowest energy of a free electron, the lower line the highest energy of an electron in a bond. Light lifts an electron from a level of the lower well to the level with the same number in the upper well. The lower well stands upside down: the deeper the empty place, the more energy it took to make it.
:::

## From the levels to the light

A photon that is absorbed must pay for three things: for the bond, for the level of the electron and for the level of the hole. So
$$ hf = E_\mathrm{g} + E_n^\mathrm{e} + E_n^\mathrm{h} . $$ {#eq:sst-photon}
The number $n$ is the same for both. The light only lifts the electron, it does not push it along $x$. So the new shape must overlap with the old one. Two states of a box with different numbers do not overlap, as you found in @eq:sst-orthonormal. For the finite wells here this holds nearly.

::: example ex:sst-gaas (A layer of ten nanometres)
A layer of GaAs is $\qty{10}{nm}$ thick. Find the lowest energy of an electron in it, and compare with a box with hard walls.

The mass is $m = 0.067\,m_\mathrm{e} = \qty{6.10e-32}{kg}$ and the depth $U_0 = \qty{0.155}{eV}$. By @eq:sst-circle the radius of the circle is $z_0 = 2.61$. The loop of @eq:sst-iterate gives for the first state $z_1 = 1.125$. So
$$ E_1 = U_0\left(\frac{z_1}{z_0}\right)^2 = \qty{28.8}{meV} . $$
Hard walls would give $\qty{56.1}{meV}$, nearly twice as much. The tails reach $\qty{2.1}{nm}$ into the walls, so the electron has far more room than the layer is thick. For such a well the hard box is a poor model.
:::

@tbl:sst-dingle and @fig:sst-dingle-model compare the lines of the two thin layers with @eq:sst-photon.

| Layer | $n$ | Computed | Measured | Computed, from line 1 | Measured, from line 1 |
| --- | --- | --- | --- | --- | --- |
| $\qty{14}{nm}$ | 1 | 1540 | 1529 | 0 | 0 |
| | 2 | 1602 | 1588 | 62 | 59 |
| | 3 | 1692 | 1679 | 152 | 150 |
| $\qty{21}{nm}$ | 1 | 1530 | 1517 | 0 | 0 |
| | 2 | 1562 | 1546 | 32 | 29 |
| | 3 | 1615 | 1592 | 85 | 75 |
| | 4 | 1682 | 1651 | 152 | 134 |

: Lines of two layers in meV, computed with @eq:sst-photon and measured by Dingle and others [@dingle1974]. The measured values are read from a redrawn copy of the figure, to about $\qty{2}{meV}$. {#tbl:sst-dingle}

::: figure fig:sst-dingle-model {fig=q2-02-dingle-model width=1}
The measured lines (dots) and the computed ones (short bars) for the two layers, counted from the first line of each layer.
:::

## What the model leaves out

The computed lines are all too high, by 11 to $\qty{31}{meV}$. Look at the first lines first. They are 11 and $\qty{13}{meV}$ too high in both layers. The model treats the electron and the hole as strangers. But they have opposite charges, and they pull each other. The pair has less energy than two particles far apart. In thin layers of GaAs other experiments find about $\qty{10}{meV}$ for this. That is most of the difference, and it is nearly the same for each line.

It drops out when you count from the first line, as in the last two columns. Then the layer of $\qty{14}{nm}$ agrees to $\qty{3}{meV}$. This is a real success for a square well with two numbers for the masses.

The layer of $\qty{21}{nm}$ is worse. Its computed distances are 10 to 13 percent too large. Energies in a well go nearly as $1/L^2$. So a layer that was 6 percent thicker than stated would remove the difference. That may be the reason, but we cannot know it from here. High up in the well the model also has faults of its own. The effective mass is not the same at all energies, and it is different in the walls. An honest comparison says this and does not hide it by a new choice of the numbers.

Today such layers are in the lasers of bar code scanners, and in those that send light through the glass fibres of the internet. The maker chooses the colour of the light with the thickness of the layer. The atoms stay the same, and only the width of the box changes.

::: check chk:sst-quantum-wells
1. A maker wants light of a longer wavelength from a GaAs well. Should the layer be thicker or thinner?
2. Why does the electron raise the energy of the photon more than the hole does?
3. A layer is $\qty{400}{nm}$ thick. How far apart are its first two electron levels, about? Why did Dingle see no separate lines there?
:::
