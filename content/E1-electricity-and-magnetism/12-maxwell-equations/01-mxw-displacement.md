---
title: The displacement current
---

In Chapter 8 a walk once round a wire with a steady current led us to Ampère's law (@law:bsv-ampere). For a closed loop $C$ and any surface $S$ whose edge is $C$,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} , $$ {#eq:mxw-ampere}
where $I_\text{enc}$ is the current through $S$. The direction round $C$ and the normal of $S$ go together by the right-hand rule. Now we put a capacitor into the wire and walk round it again. In this section we find where the law fails, and how [Maxwell]{.idx key="Maxwell, James Clerk"} repaired it.

## Why the surface did not matter

Take two surfaces $S_1$ and $S_2$ with the same edge $C$. Together they close a region of space, as in @fig:mxw-closed (a). Give both the normal of the right-hand rule. Then on the closed surface the normal of one of them points out and the normal of the other points in. So the current out of the closed surface is the current through $S_2$ minus the current through $S_1$.

By the conservation of charge (@law:chg-conservation), the current out of a closed surface is the rate at which the charge inside it falls. For a steady current no charge piles up anywhere. As much current comes out of the closed surface as goes in. So $S_1$ and $S_2$ carry the same current, and @eq:mxw-ampere gives the same circulation with either surface. This is the hidden condition of Ampère's law: it needs charge that does not pile up.

::: figure fig:mxw-closed {fig=e1-12-closed width=1}
Two surfaces with one edge $C$ close a region (grey). (a) A steady current in a wire. The current enters the region through $S_1$ and leaves it through $S_2$, so both surfaces carry $I$. (b) A wire that ends on the plate of a capacitor. The current enters through $S_1$, and nothing leaves through $S_2$. The charge $Q$ on the plate inside the region grows at the rate $\mathrm{d}Q/\mathrm{d}t = I$.
:::

## The charging capacitor

Now let the current $I$ charge a capacitor, @fig:mxw-closed (b). The wire crosses the surface $S_1$, but $S_2$ passes between the plates and no wire crosses it. The closed surface holds the left plate, and the charge $Q$ of this plate grows:
$$ \frac{\mathrm{d}Q}{\mathrm{d}t} = I . $$ {#eq:mxw-plate-charge}
A current $I$ goes into the region and none comes out. So charge piles up on the plate, and the two surfaces carry different currents. [Ampère's law]{.idx key="Ampère's law!for a charging capacitor"}, in the form @eq:mxw-ampere, gives two different values of one circulation. It cannot be right while the capacitor charges.

Something else does cross $S_2$: the electric field between the plates. Let $\Phi_E$ be the flux of $\mathbf{E}$ through an open surface, with the normal of the right-hand rule. On the closed surface the flux out is $\Phi_E(S_2) - \Phi_E(S_1)$, and Gauss's law (@law:gau-gauss) sets it equal to $Q/\varepsilon_0$. So the flux of the electric field grows as the charge grows, and the rate is exactly what the current lacks.

::: derivation der:mxw-same-sum (The same sum through every surface)
Gauss's law on the closed surface made of $S_1$ and $S_2$ gives
$$ \Phi_E(S_2) - \Phi_E(S_1) = \frac{Q}{\varepsilon_0} . $$
Multiply by $\varepsilon_0$ and take the rate of change in time. With @eq:mxw-plate-charge,
$$ \varepsilon_0\frac{\mathrm{d}\Phi_E(S_2)}{\mathrm{d}t} - \varepsilon_0\frac{\mathrm{d}\Phi_E(S_1)}{\mathrm{d}t} = \frac{\mathrm{d}Q}{\mathrm{d}t} = I(S_1) - I(S_2) , $$
because $I(S_1) = I$ and $I(S_2) = 0$. Put the terms of each surface on one side:
$$ I(S_1) + \varepsilon_0\frac{\mathrm{d}\Phi_E(S_1)}{\mathrm{d}t} = I(S_2) + \varepsilon_0\frac{\mathrm{d}\Phi_E(S_2)}{\mathrm{d}t} . $$ {#eq:mxw-same-sum}
We used only two laws, Gauss's law and the conservation of charge, and these hold for any region and any charges. So the sum of the current and $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t$ is the same for every surface with the edge $C$, steady or not.
:::

## The Ampère-Maxwell law

The circulation round $C$ has one value, so the right side of Ampère's law must not depend on the surface. The current of charges does depend on it, and the sum of @eq:mxw-same-sum does not. So the sum is what must stand there.

::: definition def:mxw-displacement (Displacement current)
The **displacement current** through a surface $S$ is
$$ I_d = \varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} , \qquad \Phi_E = \int_S \mathbf{E}\cdot\mathrm{d}\mathbf{A} . $$ {#eq:mxw-displacement}
Its density is $\mathbf{J}_d = \varepsilon_0\,\partial\mathbf{E}/\partial t$, so that $I_d$ is the flux of $\mathbf{J}_d$ through $S$. Its unit is the ampere: $\varepsilon_0$ in $\mathrm{C^2/(N\,m^2)}$ times a flux in $\mathrm{N\,m^2/C}$ per second gives C/s.
:::

::: law law:mxw-ampere-maxwell (The Ampère-Maxwell law) {evidence=xp:mxw-bartlett-corle lean="none: an empirical law; the evidence is the field between the plates and the waves of Chapter 13"}
For a closed loop $C$ and any surface $S$ with the edge $C$,
$$ \oint_C \mathbf{B}\cdot\mathrm{d}\boldsymbol{\ell} = \mu_0 I_\text{enc} + \mu_0\varepsilon_0\frac{\mathrm{d}\Phi_E}{\mathrm{d}t} , $$ {#eq:mxw-ampere-maxwell}
where $I_\text{enc}$ is the current of charges and $\Phi_E$ is the electric flux through $S$.
:::

This is the **Ampère-Maxwell law**. For steady fields the new term is zero, and the law is Ampère's law, @eq:bsv-ampere. Maxwell added the term in 1861 and 1862, from a [mechanical model]{.idx key="vacuum!mechanical model of"} of the vacuum as a medium whose parts are displaced by the electric field. That is where the name comes from. He kept the term in his paper of 1865 after he gave up the model [@maxwell1865]. The name stayed too, but do not let it mislead you: the displacement current is not a flow of charges. It is a changing electric field, and the law says that such a field makes a magnetic field, as a current does.

Between the plates of @fig:mxw-closed (b), with the area $A$ and the field $E = Q/(\varepsilon_0 A)$ of @eq:cap-plates, the flux is $\Phi_E = EA = Q/\varepsilon_0$. So the displacement current in the gap is $\varepsilon_0\,\mathrm{d}\Phi_E/\mathrm{d}t = \mathrm{d}Q/\mathrm{d}t = I$, the current in the wire. With $Q = CV$ for a capacitor of capacitance $C$ at the voltage $V$, it is
$$ I_d = C\frac{\mathrm{d}V}{\mathrm{d}t} . $$ {#eq:mxw-displacement-cv}
The current of charges stops at the plate, and the displacement current goes on across the gap. Their sum has no end.

## From the wire into the gap

Where does the current of charges end and the displacement current begin? We can follow the change step by step with a family of surfaces. @fig:mxw-cup shows them, all on one loop $C$ round the wire. Each one is a cup of radius $s$ that reaches into the gap. It has three parts: a flat ring from $C$ inward to the radius $s$, a tube of radius $s$ that cuts through the left plate, and a disc of radius $s$ between the plates.

::: figure fig:mxw-cup {fig=e1-12-cup width=1 interactive=two-surfaces}
(a) A cup of radius $s$ on the loop $C$: a flat ring, a tube that cuts through the left plate, and a disc in the gap. The current spreads out in the plate from the wire (arrows) and charges the plate evenly. (b) The current of charges through the cup, $I(1 - s^2/R^2)$, and the displacement current through it, $I s^2/R^2$, against $s/R$. Their sum is $I$ for every cup. On the site the reader drags the radius $s$ of the cup.
:::

The current comes in along the wire to the centre of the plate and spreads out to charge the plate evenly. Inside the radius $s$ the plate has the fraction $s^2/R^2$ of its charge, so the current that flows out through the tube of radius $s$ is $I(1 - s^2/R^2)$. The disc of radius $s$ in the gap holds the fraction $s^2/R^2$ of the flux, so the displacement current through it is $I s^2/R^2$. For $s = 0$ the cup is the wire itself, and it carries only the current of charges. For $s = R$ it holds the whole gap, and it carries only the displacement current. In between, one part falls as the other grows, and the sum stays $I$.

::: check chk:mxw-displacement-sum
1. A capacitor of \qty{10}{\mu F} is charged at the rate $\mathrm{d}V/\mathrm{d}t = \qty{200}{V/s}$. What is the displacement current between its plates?
2. In @fig:mxw-cup, what are the two currents through the cup of radius $s = R/2$ when $I = \qty{4.0}{mA}$?
3. Why does the displacement current through the flat ring of the cup vanish?
:::

## The field between the plates

If the new law is right, there is a magnetic field in the empty gap, where no charge moves. How large is it? Take a [capacitor with round plates]{.idx key="capacitor!magnetic field inside"} of radius $R$, a small gap, and a current $I$ that charges it. Far from the edges the field between the plates is uniform, $E = Q/(\varepsilon_0\pi R^2)$, and it grows in time. @fig:mxw-charging shows the field and the magnetic field that the new law predicts.

::: figure fig:mxw-charging {fig=e1-12-charging width=1 interactive=charging-capacitor}
A capacitor with round plates of radius $R$ while a current $I$ charges it. (a) From the side: the field lines of $\mathbf{E}$ between the plates, and a circle of radius $r$ in the middle plane. (b) Along the axis, in the middle plane: $\mathbf{E}$ points into the page and grows, and the lines of $\mathbf{B}$ are circles round the axis, closer together near the edge. On the site a slider sets the rate of charge, and the circles of $\mathbf{B}$ grow with it.
:::

::: derivation der:mxw-field-between (The magnetic field between the plates)
The plates and the wire are round about the axis. So the field $\mathbf{B}$ in the middle plane goes round the axis, as near a straight wire in Chapter 8, and its size $B$ depends only on the distance $r$ from the axis. Take $C$ as the circle of radius $r$ in the middle plane, and $S$ as the flat disc inside it. No charge crosses $S$, so $I_\text{enc} = 0$. The circulation is $B \cdot 2\pi r$.

For $r < R$ the disc holds the flux $\Phi_E = E\pi r^2$, and @eq:mxw-ampere-maxwell gives
$$ B \cdot 2\pi r = \mu_0\varepsilon_0\pi r^2\frac{\mathrm{d}E}{\mathrm{d}t} , \qquad B = \frac{\mu_0\varepsilon_0 r}{2}\frac{\mathrm{d}E}{\mathrm{d}t} . $$
With $\varepsilon_0\pi R^2\,\mathrm{d}E/\mathrm{d}t = \mathrm{d}Q/\mathrm{d}t = I$, this is
$$ B = \frac{\mu_0 I r}{2\pi R^2} \quad (r < R) . $$ {#eq:mxw-b-inside}
For $r > R$ the disc holds all the flux, $\Phi_E = E\pi R^2 = Q/\varepsilon_0$, and the same steps give
$$ B = \frac{\mu_0 I}{2\pi r} \quad (r > R) . $$ {#eq:mxw-b-outside}
:::

@fig:mxw-b-profile plots the result. Inside the gap the field grows in proportion to $r$, from zero on the axis to $\mu_0 I/(2\pi R)$ at the edge. Outside it falls as $1/r$. You have met this shape in Chapter 8. A thick wire of radius $R$ has the same field if it carries the current $I$ spread evenly over its cross-section. Outside the plates, @eq:mxw-b-outside is the field of the wire itself. Compare this with your prediction for @fig:mxw-predict. There is a field at $P_1$, and the fields at $P_2$ and at $P_3$ are equal. At $P_1$, half way to the edge, the field is half the field at the edge.

::: figure fig:mxw-b-profile {fig=e1-12-b-profile width=0.8}
The size of the magnetic field in the middle plane of the gap, in units of $\mu_0 I/(2\pi R)$, against the distance $r$ from the axis in units of the radius $R$ of the plates. It grows in proportion to $r$ inside the gap, and falls as $R/r$ outside. The dashed curve is the field $\mu_0 I/(2\pi r)$ of the wire at the same distance. The dots mark the points $P_1$ and $P_2$ of @fig:mxw-predict.
:::

The steps assume that the field between the plates is uniform and that the gap is small. Near the edges the field bulges out (@fig:cap-fringe), and some flux leaves through the side. For $r$ well inside the plates and a gap much smaller than $R$, the error is small.

::: example ex:mxw-one-nanofarad (A capacitor of 1 nF)
Two round plates of radius $R = \qty{10}{cm}$ are $d = \qty{0.28}{mm}$ apart in air. The voltage between them rises at the rate $\mathrm{d}V/\mathrm{d}t = \qty{1.0e6}{V/s}$, or \qty{1}{V} each microsecond. Find the displacement current and the magnetic field at the edge of the plates.

*Estimate.* The capacitance is near \qty{1}{nF}, so the current is about $\qty{1e-9}{F} \times \qty{1e6}{V/s} = \qty{1e-3}{A}$. The field at \qty{0.1}{m} from a current of a milliampere is $2 \times 10^{-7} \times 10^{-3}/0.1$ tesla, a few nanotesla.

*Solution.* By @eq:cap-plates the capacitance is $C = \varepsilon_0\pi R^2/d = \const[3]{epsilon_0} \times \qty{0.0314}{m^2}/\qty{2.8e-4}{m} = \qty{0.99}{nF}$. By @eq:mxw-displacement-cv, $I_d = C\,\mathrm{d}V/\mathrm{d}t = \qty{0.99e-9}{F} \times \qty{1.0e6}{V/s} = \qty{0.99}{mA}$. By @eq:mxw-b-outside at $r = R$,
$$ B = \frac{\mu_0 I_d}{2\pi R} = \frac{\const[3]{mu_0} \times \qty{0.99e-3}{A}}{2\pi \times \qty{0.10}{m}} = \qty{2.0e-9}{T} . $$
*Check of the units.* $\mathrm{N/A^2} \times \mathrm{A}/\mathrm{m} = \mathrm{N/(A\,m)} = \mathrm{T}$.

The field of the Earth, about \qty{50}{\mu T}, is 25 000 times larger. The field at the edge does not depend on the gap: it is the field of the current in the wire at the same distance.
:::

In a real circuit the voltage does not rise at a fixed rate. Charge the capacitor of @ex:mxw-one-nanofarad from a cell of \qty{10}{V} through a resistor of \qty{10}{k\ohm}. The time constant is $\tau = \qty{10}{k\ohm} \times \qty{0.99}{nF} = \qty{9.9}{\mu s}$, and the voltage starts to rise at $\qty{10}{V}/\qty{9.9}{\mu s} = \qty{1.0e6}{V/s}$, the rate of the example. @fig:mxw-rc shows that the displacement current in the gap equals the current in the wire at every moment. Both fall to zero as the capacitor fills, and the magnetic field between the plates falls with them.

::: figure fig:mxw-rc {fig=e1-12-rc width=1}
The capacitor of @ex:mxw-one-nanofarad, charged from a cell through a resistor. (a) The dashed tangent at the start reaches the voltage of the cell after one time constant $\tau$. (b) Look at the circles: the displacement current $C\,\mathrm{d}V/\mathrm{d}t$ in the gap lies on the curve of the current in the wire at every moment, and both fall together.
:::

A field of a few nanotesla is hard to measure beside the field of the Earth, so a direct test needs care.

::: experiment xp:mxw-bartlett-corle (The field inside a charging capacitor)
In 1985 [Bartlett]{.idx key="Bartlett, D. F."} and [Corle]{.idx key="Corle, T. R."} measured the magnetic field inside a thin, round capacitor while it charged. They found that the field grows in proportion to the distance from the axis, as @eq:mxw-b-inside says, and the measured slope agreed with the prediction within 5 percent [@bartlett1985].
:::

The strongest evidence for the displacement current came earlier and is less direct: the waves of Chapter 13, which exist only because of it.

::: check chk:mxw-field-between
1. A current of \qty{0.50}{A} charges a capacitor with round plates of radius \qty{5.0}{cm}. Find $B$ in the middle plane at \qty{2.5}{cm} and at \qty{10}{cm} from the axis.
2. You double the radius of the plates and keep the current. What happens to $B$ at the edge of the plates?
3. Does @eq:mxw-b-inside depend on the gap $d$? Why?
:::

## How large is the displacement current?

Why did nobody see the new term before Maxwell? In a metal it is there beside the current of charges, but it is tiny. A metal of conductivity $\sigma$ carries the current density $J = \sigma E$ (the law of Ohm of Chapter 6). If the field changes as $E_0\cos\omega t$, the displacement current density is $\varepsilon_0\,\partial E/\partial t$, with the amplitude $\varepsilon_0\omega E_0$. The ratio of the two amplitudes is
$$ \frac{J_d}{J} = \frac{\varepsilon_0\omega}{\sigma} . $$ {#eq:mxw-ratio}

::: estimate est:mxw-copper (The displacement current in a copper wire)
Copper has the resistivity \qty{1.68e-8}{Ω m} [@griffiths2017, Table 7.1], so $\sigma = \qty{5.95e7}{S/m}$. At the mains frequency $f = \qty{50}{Hz}$, $\omega = 2\pi f = \qty{314}{s^-1}$ and
$$ \frac{J_d}{J} = \frac{\const[3]{epsilon_0} \times \qty{314}{s^-1}}{\qty{5.95e7}{S/m}} = \qty{4.7e-17}{} . $$
At \qty{1}{GHz}, the frequency of a phone, the ratio is $\qty{9.4e-10}{}$. In a copper wire the displacement current never matters.
:::

@fig:mxw-ratio shows the ratio for copper, for sea water and for glass against the frequency. A material with the dielectric constant $\kappa$ of Chapter 5 has $\kappa\varepsilon_0$ in place of $\varepsilon_0$ in @eq:mxw-ratio, as @sec:mxw-matter shows. The two currents are equal at $f = \sigma/(2\pi\kappa\varepsilon_0)$: near \qty{1}{GHz} for sea water, at much less than \qty{1}{Hz} for glass. In vacuum and in good insulators the displacement current is all there is. Ampère worked with steady currents in metal wires, where the term is zero or far too small to see. The term becomes large where fields change quickly over large distances in empty space, as in light and in radio waves.

::: figure fig:mxw-ratio {fig=e1-12-ratio width=0.8}
The ratio of the displacement current to the current of charges, $\kappa\varepsilon_0\omega/\sigma$, against the frequency, on logarithmic scales, for copper, sea water ($\sigma$ near \qty{5}{S/m}, $\kappa = 80$) and window glass ($\sigma$ near $\qty{1e-12}{S/m}$, $\kappa = 7$). Above the line at 1 the displacement current is the larger one. The constant $\kappa$ of water falls above a few gigahertz, so the line for sea water holds only below that.
:::
