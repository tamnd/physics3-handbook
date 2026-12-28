---
title: Electrons that leave a metal
---

An electron in a metal needs some extra energy to get out. This is the work function $\phi$ of Q1, a few electronvolts. Outside a cold metal there are therefore no free electrons. But each electron near the surface has a tail in the empty space, less than a tenth of a nanometre deep. You computed it in @exr:tnl-metal-tail. Bring a second metal into this tail, and a current flows through nothing.

## A current through a gap

Two pieces of metal stand at the distance $s$ from each other. The empty gap between them is a barrier of the height $\phi$ above the electrons with the most energy, @fig:tnl-tip. The electrons tunnel both ways, equally often, and there is no net current. Now put a small voltage $V$ between the two. It lifts the electrons of one side by $eV$, and they find empty places on the other side. If $eV$ is much smaller than $\phi$, the barrier keeps its shape, and the current is
$$ I \propto V\,e^{-2\kappa s} , \qquad \kappa = \frac{\sqrt{2m\phi}}{\hbar} . $$ {#eq:tnl-gap-current}

::: figure fig:tnl-tip {fig=q2-03-tip width=1}
(a) The potential energy of an electron across a gap between two metals, with a small voltage. The grey parts are the filled levels. (b) The end of a tip above a surface. The numbers give the share of the current that flows through each atom of the tip, if the last atom carries 1.
:::

::: example ex:tnl-gap (A gap that opens by a tenth of a nanometre)
For $\phi = \qty{4.5}{eV}$, how does the current change when the gap opens by $\qty{0.10}{nm}$? And by $\qty{0.01}{nm}$?

$\kappa = 5.123 \times \sqrt{4.5} = \qty{10.87}{nm^{-1}}$. For $\qty{0.10}{nm}$ the current falls by the factor $e^{2 \times 10.87 \times 0.10} = e^{2.17} = 8.8$. For $\qty{0.01}{nm}$ the factor is $e^{0.217} = 1.24$.
:::

An atom is about $\qty{0.3}{nm}$ wide. A tenth of a nanometre more, a third of an atom, takes away nearly 90 % of the current. No ruler and no lens is so sensitive. If you can hold the current constant to 2 %, you hold the gap constant to a thousandth of a nanometre.

Gerd Binnig, Heinrich Rohrer, Christoph Gerber and Edmund Weibel in Zurich first showed this law with a gap that they could change. They held a tungsten tip above a plate of platinum. The tip hung on a crystal that gets a little longer or shorter with a voltage. The resistance of the gap grew exponentially with the distance, over four powers of ten [@binnig1982]. The slope of such a line gives the work function, @fig:tnl-gap-current. At first the slope belonged to only 0.6 to $\qty{0.7}{eV}$. After they had cleaned the surfaces again and again, it belonged to $\qty{3.2}{eV}$. For clean metals they expected about $\qty{5}{eV}$. Foreign atoms on the metal change the barrier, and the slope tells you so.

::: figure fig:tnl-gap-current {fig=q2-03-gap-current width=0.8}
The current against the distance by which the gap has opened, by @eq:tnl-gap-current. The lines belong to work functions of 0.6, 3.2 and $\qty{4.5}{eV}$. The current is given as a part of its first value.
:::

## A picture made of heights

A thin wire that is cut or etched to a point does not end in a perfect needle. But some atom is the last one. Suppose the atoms next to it are $\qty{0.2}{nm}$ farther from the surface. Each of them then carries $e^{4.35} = 77$ times less current. So almost all the current runs through one atom. Nature sharpens the tip for you.

The scanning tunnelling microscope moves such a tip over a surface, line by line. A control circuit compares the current with a fixed value. When the current grows, it draws the tip back. When it falls, it brings the tip closer. So the tip follows the surface at a constant distance, and the voltage at its crystal draws a map of the heights. The steps between two layers of atoms show at once, and on many surfaces so does each atom.

What you see is not the shape of little balls. The current counts the electrons at the energy of the tip, at the place of the tip. Two kinds of atoms at the same height can look different. With another voltage the same place can look higher or lower.

## Pull harder, and the wall gets thin

Now take the second metal far away and make the voltage large. Then the electric field $\mathcal{E}$ at the surface pulls the electrons outwards. Outside the metal the potential energy falls with the slope $e\mathcal{E}$, @fig:tnl-field. The barrier has become a triangle. It is still $\phi$ high, but its width at the energy of the electrons is only $\phi/(e\mathcal{E})$. On the far side the electron is free.

::: figure fig:tnl-field {fig=q2-03-field width=1}
(a) The barrier of $\qty{4.5}{eV}$ at a metal surface in fields of 2 and $\qty{4}{V/nm}$. (b) The Gamow factor $e^{-G}$ of @eq:tnl-field against the field.
:::

With the rule of @eq:tnl-gamow the exponent is quickly found. With $x$ from the surface, $\kappa(x) = \kappa\sqrt{1 - x/w}$, where $w = \phi/(e\mathcal{E})$ is the width. The integral of the root from 0 to $w$ is $\frac23w$. So
$$ G = \frac43\,\kappa\,\frac{\phi}{e\mathcal{E}} , \qquad \kappa = \frac{\sqrt{2m\phi}}{\hbar} . $$ {#eq:tnl-field}

::: definition def:tnl-field-emission (Field emission)
**Field emission** is the tunnelling of electrons out of a cold conductor through a barrier that a strong electric field has made thin.
:::

For $\phi = \qty{4.5}{eV}$ and a field of $\qty{4}{V/nm}$ the barrier is $\qty{1.1}{nm}$ wide, $G = 16.3$, and $e^{-G} = 8 \times 10^{-8}$. In a field of $\qty{2}{V/nm}$ the exponent is twice as large, and $e^{-G}$ is only $7 \times 10^{-15}$. Twice the field gives ten million times the current. The true currents are larger still. An electron outside the metal pulls the charges of the surface towards itself, and this rounds the top of the triangle and lowers it.

Four volts over a nanometre is 40 million volts over a centimetre. No flat plate reaches this. A sharp tip does it easily, because the field at a point is strongest where the surface is most curved. At the end of a needle with a radius of $\qty{100}{nm}$ about $\qty{2}{kV}$ is enough. Such cold tips are the brightest sources of electrons, and good electron microscopes have one at the top.

::: check chk:tnl-microscope
1. The current of the microscope falls to one half. By how much has the gap opened, for $\phi = \qty{4.0}{eV}$?
2. You double the small voltage. What happens to the current? You double the gap from 0.5 to $\qty{1.0}{nm}$ instead. What happens now, for $\phi = \qty{4.5}{eV}$?
3. A hot wire also sends out electrons. In which way is field emission different?
:::
