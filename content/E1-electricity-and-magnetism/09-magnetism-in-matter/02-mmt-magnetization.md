---
title: Magnetization and the H field
---

A piece of iron the size of a sugar cube has about $10^{23}$ atoms. We cannot follow the moment of each one, and we do not need to. As Chapter 5 does for the electric dipoles of a dielectric, we describe the matter by its moment per volume. Then we find the field of all these moments by a trick: we replace them by currents.

## Magnetization

::: definition def:mmt-magnetization (Magnetization)
Take a small volume $\Delta V$ of matter round a point, small compared with the body but large enough to hold many atoms. The **magnetization** at the point is the total magnetic moment in $\Delta V$ divided by $\Delta V$:
$$ \mathbf{M} = \frac{1}{\Delta V}\sum_{\Delta V}\mathbf{m}_i . $$ {#eq:mmt-magnetization}
Its unit is $\mathrm{A\,m^2}$ per $\mathrm{m^3}$, that is $\mathrm{A/m}$.
:::

If the moments point in random directions, their sum is zero, and so is $\mathbf{M}$. If all $n$ atoms in each cubic metre have the same moment $\mathbf{m}$ along the same direction, then $\mathbf{M} = n\mathbf{m}$. This is the largest magnetization that the atoms can give, the [saturation magnetization]{.idx}.

::: estimate est:mmt-iron-atom (The moment of an iron atom in the metal)
The density of iron is $\qty{7874}{kg/m^3}$ and its molar mass is $\qty{55.85}{g/mol}$, so with the Avogadro constant there are $n = \qty{8.49e28}{m^{-3}}$ atoms in each cubic metre. The measured saturation magnetization of iron at room temperature is $M = \qty{1.71e6}{A/m}$ [@kittel2005]. If each atom gives the same moment, it is
$$ m = \frac{M}{n} = \qty{2.01e-23}{A.m^2} , $$
which is $2.2\,\mu_\mathrm{B}$.
:::

This is about half of the $4\,\mu_\mathrm{B}$ of a free iron atom (@fig:mmt-shells). In the metal, the $3d$ electrons are shared between neighbouring atoms, and fewer of them stay unpaired. The size is right: the magnetization of a magnet is that of moments of about one Bohr magneton on each atom, all lined up.

## Bound currents

What field does a magnetized body make? We could add the dipole fields of all its atoms, but there is a simpler way. Each atom is a small current loop. Inside the body, neighbouring loops cancel each other, and only a current on the surface is left.

::: derivation der:mmt-bound-current (The bound current of a uniformly magnetized body)
Cut a slab of uniform magnetization $\mathbf{M}$, which points out of the page, into small cubes of side $a$, as in @fig:mmt-many-loops (a). Each cube has the moment $Ma^3$. Replace it by a square loop of current round its four side faces: the moment of the loop is the current times the area, $Ia^2$, so the current must be
$$ I = Ma . $$
Where two cubes touch, their loops carry the same current $I$ in opposite directions, and the two cancel. Only at the edge of the slab does a current remain, with nothing next to it to cancel it. Along the edge there is one current $I$ in each length $a$, so the current per length on the surface is
$$ K_\mathrm{b} = \frac{I}{a} = M . $$ {#eq:mmt-bound-current}
It flows round the body, at right angles to $\mathbf{M}$, in the sense given by the right-hand rule round $\mathbf{M}$. The size $a$ of the cubes has gone, as it must.
:::

::: figure fig:mmt-many-loops {fig=e1-09-many-loops width=1}
(a) A slab with a uniform magnetization out of the page, cut into small squares, each replaced by a current loop. Where two loops touch, their currents are opposite and cancel. (b) What is left: a current on the edge of the slab, with the current per length $K_\mathrm{b} = M$.
:::

This current is the **bound current**. It is not a current of free charges: no charge moves along the surface from one place to another. It is the sum of the motions of the electrons in the atoms of the surface layer. But it makes a field as any other current does, and Biot and Savart's law applies to it.

For a long rod magnetized along its axis, the bound current goes round the side of the rod, as in @fig:mmt-rod-current. That is exactly the current of a long solenoid with $N/\ell$ turns per length and the current $I$, if $(N/\ell)I = M$. @sec:bsv-ampere found the field inside a long solenoid, $\mu_0 (N/\ell) I$. So the field inside a long uniformly magnetized rod is
$$ B = \mu_0 M . $$ {#eq:mmt-rod-field}

::: figure fig:mmt-rod-current {fig=e1-09-rod-current width=1}
(a) A rod with a uniform magnetization $\mathbf{M}$ along its axis. The bound current flows round its side with the current per length $K_\mathrm{b} = M$. (b) A solenoid of the same shape whose current per length $(N/\ell)I$ equals $M$. The two make the same field everywhere.
:::

The bound current also explains @fig:mmt-loop-bar. A bar magnet is a short solenoid of bound current, so its field is the field of a short solenoid. Inside it, $\mathbf{B}$ points from the south end to the north end.

::: example ex:mmt-ndfeb (The magnetization of a neodymium magnet)
A disc magnet of [NdFeB]{.idx key="NdFeB magnet"} has the diameter $d = \qty{10}{mm}$ and the thickness $h = \qty{5.0}{mm}$. Take its moment as $m = \qty{0.40}{A.m^2}$, a typical value for a magnet of this size, along its axis. Find $M$, the bound current, and $\mu_0 M$.

*Estimate.* The volume is about $\qty{0.4}{cm^3}$, so $M$ is about $0.4/(4 \times 10^{-7}) = 10^6$ in A/m.

*Solution.* The volume of the disc is
$$ V = \frac{\pi d^2}{4}\,h = \qty{3.93e-7}{m^3} , $$
so the magnetization is
$$ M = \frac{m}{V} = \qty{1.02e6}{A/m} . $$
The bound current per length on the side is $K_\mathrm{b} = M$, and the side is $h$ high, so the total bound current round the disc is
$$ K_\mathrm{b} h = Mh = \qty{5.1e3}{A} . $$
Finally,
$$ \mu_0 M = \qty{1.28}{T} . $$

*Check.* The remanence of good NdFeB magnets, the value of $\mu_0 M$ that they keep, is about $\qty{1.3}{T}$ [@coey2010]. The moment of $\qty{0.40}{A.m^2}$ is of the right size.
:::

A current of five thousand amperes, round a disc smaller than a coin (@fig:mmt-disc-magnet). A copper wire that carried it would melt in a moment. The bound current carries it with no loss, because it is not a flow of charge along the surface. The magnetization of iron at saturation, $\qty{1.71e6}{A/m}$, is larger still, and gives $\mu_0 M = \qty{2.15}{T}$.

::: figure fig:mmt-disc-magnet {fig=e1-09-disc-magnet width=1}
(a) A disc magnet of diameter $\qty{10}{mm}$ and thickness $\qty{5}{mm}$, with $M = \qty{1.02e6}{A/m}$, and its bound current. (b) One turn of wire with the same total current, $\qty{5.1}{kA}$, which makes the same field. Both are drawn to the same scale.
:::

## The field H

In a body whose magnetization is not uniform, the loops of neighbouring cubes do not cancel exactly, and a bound current flows inside the body too. We need a rule that counts all bound current at once. @fig:mmt-ampere-m shows how.

::: derivation der:mmt-bound-loop (The bound current through a loop)
Draw a closed loop $C$, and let $I_\mathrm{b}$ be the bound current through a surface whose edge is $C$. Take first a loop that crosses the surface of a uniformly magnetized rod, as in @fig:mmt-ampere-m, with one side of length $\ell$ inside the rod along $\mathbf{M}$ and one side outside. The bound current through it is $K_\mathrm{b}\ell = M\ell$. The line integral of $\mathbf{M}$ round the loop is also $M\ell$: only the side inside the rod adds to it, because $\mathbf{M}$ is zero outside and at right angles to the two short sides. The same holds for each small piece of any loop in any body, so in general
$$ I_\mathrm{b} = \oint_C \mathbf{M}\cdot\mathrm{d}\boldsymbol{\ell} . $$ {#eq:mmt-bound-loop}
:::

::: figure fig:mmt-ampere-m {fig=e1-09-ampere-m}
A cut through the right side of a magnetized rod. The bound current flows into the page along the surface. A rectangle with one side of length $\ell$ inside the rod and one outside encloses the bound current $M\ell$, and the line integral of $\mathbf{M}$ round it is also $M\ell$.
:::

Ampère's law, @eq:bsv-ampere, holds for all currents, free and bound:
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0\left(I_\mathrm{free} + I_\mathrm{b}\right) . $$
We control the free current, in the wires, but not the bound current, which depends on the matter and on the field. So we put the bound current on the left with @eq:mmt-bound-loop:
$$ \oint_C \left(\frac{\mathbf{B}}{\mu_0} - \mathbf{M}\right)\cdot\mathrm{d}\boldsymbol{\ell} = I_\mathrm{free} . $$

::: definition def:mmt-h-field (The field H)
The **magnetic field strength** is
$$ \mathbf{H} = \frac{\mathbf{B}}{\mu_0} - \mathbf{M} . $$ {#eq:mmt-h-field}
Its unit is $\mathrm{A/m}$, the same as the unit of $\mathbf{M}$. Ampère's law for $\mathbf{H}$ is
$$ \oint_C \mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = I_\mathrm{free} . $$ {#eq:mmt-ampere-h}
:::

In empty space $\mathbf{M}$ is zero and $\mathbf{H} = \mathbf{B}/\mu_0$. Inside matter the two fields differ. @fig:mmt-bhm shows the three fields of a short bar magnet, which has no free current at all. The lines of $\mathbf{B}$ close on themselves. The lines of $\mathbf{H}$ start on the north face and end on the south face, and inside the magnet $\mathbf{H}$ points down, against $\mathbf{M}$. At the centre of this magnet, whose length is equal to its diameter, $B = 0.71\,\mu_0 M$ and $H = -0.29\,M$. A magnet with no free current does not have $\mathbf{H} = 0$ inside. @eq:mmt-ampere-h fixes only the line integral of $\mathbf{H}$, not $\mathbf{H}$ itself. Only when a symmetry fixes the direction of $\mathbf{H}$, as in a long solenoid or a ring, does Ampère's law give $\mathbf{H}$, in the same way as Gauss's law gives $\mathbf{E}$ in Chapter 3.

::: figure fig:mmt-bhm {fig=e1-09-bhm width=1}
The three fields of a short bar magnet, north end up, computed from the bound current on its side. (a) $\mathbf{B}$: closed lines that go up inside the magnet. (b) $\mathbf{H} = \mathbf{B}/\mu_0 - \mathbf{M}$: the same lines outside, but inside they point down, from the north face to the south face. (c) $\mathbf{M}$: uniform inside, zero outside.
:::

## Susceptibility and permeability

In most matter, the magnetization is caused by the field and is proportional to it, as long as the field is not too strong.

::: definition def:mmt-susceptibility (Magnetic susceptibility and relative permeability)
In a [linear material]{.idx}, the magnetization is proportional to $\mathbf{H}$:
$$ \mathbf{M} = \chi_m\mathbf{H} . $$ {#eq:mmt-susceptibility}
The number $\chi_m$ is the **magnetic susceptibility** of the material. Then $\mathbf{B} = \mu_0(\mathbf{H} + \mathbf{M}) = \mu_0(1 + \chi_m)\mathbf{H}$, and the number
$$ \mu_r = 1 + \chi_m $$ {#eq:mmt-permeability}
is the **relative permeability**, so that $\mathbf{B} = \mu_0\mu_r\mathbf{H}$.
:::

We write $\mathbf{M}$ in terms of $\mathbf{H}$ and not of $\mathbf{B}$ because $\mathbf{H}$ is the field that we set with the free current. For most materials $|\chi_m|$ is below $10^{-3}$, and $\mu_r$ differs from 1 only in the fourth decimal place or later. For iron $\mu_r$ is in the thousands, but it is not a constant: it depends on $H$ and on what was done to the iron before. The section on ferromagnetism treats this case. Here we use a typical value.

::: example ex:mmt-iron-rod (An iron rod in a solenoid)
A solenoid has $N = 500$ turns on the length $\ell = \qty{0.25}{m}$ and carries $I = \qty{0.40}{A}$. A [soft iron]{.idx} rod with $\mu_r = 1000$ fills it. Find $H$, $B$ and $M$ inside the rod, far from its ends, and compare $B$ with the field without the rod.

*Estimate.* Without the rod, the field is $\mu_0 (N/\ell) I$, about $10^{-6} \times 2000 \times 0.4 \approx 10^{-3}$ in teslas. The iron multiplies it by about a thousand, to about $\qty{1}{T}$.

*Solution.* Take a rectangle with one long side of length $s$ inside the rod, along the axis, and the other outside the solenoid, as for the field of a solenoid in @sec:bsv-ampere. By symmetry $\mathbf{H}$ is along the axis inside and nearly zero outside, so @eq:mmt-ampere-h gives $Hs = (N/\ell)\,s\,I$:
$$ H = \frac{NI}{\ell} = \qty{800}{A/m} . $$
The rod does not change $H$, because $H$ depends only on the free current. Then
$$ B = \mu_0\mu_r H = \qty{1.01}{T} , \qquad M = (\mu_r - 1)H = \qty{7.99e5}{A/m} . $$
Without the rod, $B = \mu_0 H = \qty{1.01e-3}{T}$.

*Check.* The bound current per length on the rod is $K_\mathrm{b} = M = \qty{7.99e5}{A/m}$, 999 times the free current per length $(N/\ell)I = \qty{800}{A/m}$. The total current per length is 1000 times the free one, and so is $B$. $M$ is about half the saturation magnetization of iron, so the value $\mu_r = 1000$ is still reasonable.
:::

@fig:mmt-rod-solenoid shows the result. Almost all of the field comes from the iron. A small free current lines up the atomic moments, and their bound current makes a field a thousand times larger. This is why the cores of [electromagnets]{.idx key="electromagnet!iron core of"}, transformers and motors are made of iron.

::: figure fig:mmt-rod-solenoid {fig=e1-09-rod-solenoid width=1}
A long solenoid with an iron rod, cut along its axis. The free current in the wire (the marks of the coil) and the bound current on the surface of the rod (the smaller marks) go round in the same sense. Inside the rod, $\mathbf{H}$, $\mathbf{M}$ and $\mathbf{B}$ point along the axis. The arrows are not to scale: in @ex:mmt-iron-rod, $M$ is 999 times $H$.
:::

::: check chk:mmt-magnetization
1. A cube of iron of side $\qty{1.0}{cm}$ is magnetized to $M = \qty{1.0e6}{A/m}$. What is its moment? What bound current flows round it?
2. Why do the bound currents inside a uniformly magnetized body cancel, but not on its surface?
3. A long rod has $M = \qty{5.0e5}{A/m}$ along its axis and no free current. What are $B$ and $H$ inside it, far from its ends?
4. A material has $\chi_m = -1.0 \times 10^{-5}$. Is $\mathbf{M}$ along $\mathbf{H}$ or against it? What is $\mu_r$?
:::
