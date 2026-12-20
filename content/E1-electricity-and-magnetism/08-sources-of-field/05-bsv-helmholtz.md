---
title: Coils for a uniform field
---

Many experiments need a magnetic field that is the same over a region: a beam of electrons that must bend on a circle, a compass that must be calibrated, a sample whose magnetic moments must all feel the same field. A long solenoid gives a uniform field, but its inside is hard to reach. Two short coils on the same axis, with a gap between them, leave the middle open. This section finds the gap that makes their field as flat as possible.

## Two coils on one axis

Put two equal coils of radius $R$ and $N$ turns on the $z$ axis, at $z = -d/2$ and $z = +d/2$, with the same current $I$ in the same direction. On the axis their fields add. By @eq:bsv-loop-axis,
$$ B(z) = \frac{\mu_0 N I R^2}{2}\left[\frac{1}{\left(R^2 + (z - d/2)^2\right)^{3/2}} + \frac{1}{\left(R^2 + (z + d/2)^2\right)^{3/2}}\right] . $$ {#eq:bsv-two-coils}
The field of each coil falls away from its own plane. When the coils are close, the two bells overlap into one bell with a peak at the centre. When they are far apart, the field has two peaks with a dip between them. Between these two cases there is a spacing at which the top is flat.

::: derivation der:bsv-helmholtz (The Helmholtz condition)
The field @eq:bsv-two-coils is even in $z$, so its Taylor series about $z = 0$ has only even powers: $B(z) = B(0) + \tfrac12 B''(0) z^2 + \tfrac1{24} B''''(0) z^4 + \dots$. The flattest field has $B''(0) = 0$. Write $f(u) = (R^2 + u^2)^{-3/2}$. Then
$$ f'(u) = -3u\,(R^2 + u^2)^{-5/2}, \qquad f''(u) = 3\,(4u^2 - R^2)\,(R^2 + u^2)^{-7/2} . $$
The two terms of @eq:bsv-two-coils are $f(z - d/2)$ and $f(z + d/2)$, and at $z = 0$ each has the second derivative $f''(d/2)$. So $B''(0) = 0$ when $4(d/2)^2 = R^2$, that is, when
$$ d = R . $$ {#eq:bsv-helmholtz}
The spacing equals the radius. The field at the centre is then
$$ B_0 = \mu_0 N I R^2 \left(R^2 + \frac{R^2}{4}\right)^{-3/2} = \left(\frac{4}{5}\right)^{3/2} \frac{\mu_0 N I}{R} = 0.7155\,\frac{\mu_0 N I}{R} . $$ {#eq:bsv-helmholtz-centre}
:::

A pair of coils at this spacing is a **Helmholtz coil**, after Hermann von Helmholtz, who used it about 1849 to make the field of a tangent galvanometer more even. Because the $z^2$ term is zero, the field differs from $B_0$ only by the $z^4$ term near the centre:
$$ \frac{B(z)}{B_0} \approx 1 - \frac{144}{125}\,\frac{z^4}{R^4} . $$
A fourth power stays small for a long way and then grows quickly. The field is within 1 percent of $B_0$ out to $z = 0.31R$ on the axis, a third of the way from the centre to each coil.

@fig:bsv-helmholtz-spacing shows @eq:bsv-two-coils for three spacings. At $d = R/2$ the field has one peak, at $d = 3R/2$ it has a dip at the centre, and at $d = R$ it is flat over the middle third. @fig:bsv-helmholtz shows the field lines of the pair and the region where the field is within 1 percent of $B_0$.

::: figure fig:bsv-helmholtz-spacing {fig=e1-08-helmholtz-spacing width=0.9 interactive=helmholtz-spacing}
The field on the axis of two coils of radius $R$, in units of $\mu_0 N I/R$, against $z/R$, for the spacings $d = R/2$, $d = R$ and $d = 3R/2$. At $d = R$ the top is flat: the band shows where the field is within 1 percent of its centre value. On the site a slider sets the spacing.
:::

::: figure fig:bsv-helmholtz {fig=e1-08-helmholtz width=1}
(a) A Helmholtz pair cut along its axis, with the field lines computed from the Biot-Savart law. Between the coils the lines are nearly straight and evenly spaced. (b) The field in the plane of the axis, as a map of the deviation from $B_0$: the region within 1 percent is a rounded box at the centre.
:::

::: example ex:bsv-helmholtz (A Helmholtz pair for the laboratory)
Two coils of radius \qty{15}{cm} with 100 turns each are set up as a Helmholtz pair and carry \qty{2.0}{A}. Find their spacing, the field at the centre, and the length of the axis over which the field is within 1 percent.

*Solution.* The spacing is $d = R = \qty{15}{cm}$. By @eq:bsv-helmholtz-centre,
$$ B_0 = 0.7155 \times \frac{\const{mu_0} \times 100 \times \qty{2.0}{A}}{\qty{0.15}{m}} = \qty{1.20e-3}{T} . $$
The field is within 1 percent for $|z| < 0.31R = \qty{4.7}{cm}$, over \qty{9.4}{cm} of the axis.

*Check.* \qty{1.2}{mT} is about 25 times the field of the Earth. With its axis along the field of the Earth and about \qty{80}{mA} in the reverse direction, the same pair cancels the field of the Earth at its centre.
:::

## The magnet of an MRI scanner

A scanner for magnetic resonance imaging (MRI) puts the body in a field of \qty{1.5}{T} or \qty{3}{T} that must be uniform to a few parts in a million over a sphere of about \qty{40}{cm}. The reason is that the protons of the body turn their spins round the field at a rate proportional to $B$, and the scanner finds where each signal comes from by its rate. A field that is not uniform would put a signal in the wrong place.

No pair of coils is flat enough. The [magnet]{.idx key="MRI magnet"} is a short, wide solenoid of wire that superconducts at \qty{4}{K}, with a current of a few hundred amperes that flows for years without a source. Its turns are not evenly spaced: like the Helmholtz pair, which cancels the $z^2$ term with two coils, a magnet with six groups of turns (three pairs) can cancel the terms in $z^2$ and $z^4$, and magnets with more groups also cancel $z^6$ and higher terms. Small extra coils, and pieces of iron set in place at the hospital, correct what is left. Inside it, [three more coils]{.idx key="MRI magnet!gradient coils"} change the field by small amounts that grow linearly along $x$, $y$ and $z$. They are pairs with opposite currents, whose fields cancel at the centre and grow in the two directions. @fig:bsv-mri shows such a magnet and its field on the axis.

::: figure fig:bsv-mri {fig=e1-08-mri width=1}
(a) The magnet of an MRI scanner cut along its axis: groups of superconducting turns at chosen places along a cylinder, and the patient on the axis. (b) The field on the axis of the six groups of turns, against $z$, with the field of one long solenoid of the same length for comparison: the groups are placed so that the field is flat over the middle.
:::

::: check chk:bsv-helmholtz
1. Two coils of radius \qty{20}{cm} make a Helmholtz pair. How far apart are they?
2. A Helmholtz pair has the field $B_0$ at the centre. The current is doubled and the radius is doubled, with the same number of turns. What is the new field at the centre?
3. Two equal coils on one axis carry equal currents in opposite directions. What is the field at the midpoint? How does it change along the axis near the midpoint?
:::
