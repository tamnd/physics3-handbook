---
title: "Lab: a CD as a crystal"
---

In Section 2 a crystal of known spacing measured the wavelength of X-rays (@sec:xry-bragg). Here the roles swap, one size up: a red laser of known wavelength measures the spacing of the tracks on a CD. The disc is a grating, and its tracks play the part of the planes. The tracks are $\qty{1.6}{\micro m}$ apart, and the light has $\lambda = \qty{0.65}{\micro m}$. So the ratio $\lambda/d$ is of the same size as for the X-rays and crystals of Section 2. With a ruler and a card you measure the track pitch of a CD and a DVD, and compare it with the standard.

## The tracks as a grating

Tilt a CD under a lamp, and it shines in colours. The reason is on its data side, which carries one spiral track of pits, from the inside out. Its turns are $\qty{1.6}{\micro m}$ apart, and the standard of the disc allows $\pm\qty{0.1}{\micro m}$ [@ecma130]. A DVD packs its turns closer, $(0.74 \pm 0.03)\ \mathrm{\mu m}$ apart [@ecma267]. Over the width of a laser beam, about a millimetre, the turns are straight and parallel. So a small patch of the disc is a reflection grating with the line spacing $d$.

When the beam falls at right angles on such a grating, each line sends back a wavelet. In the direction $\theta$ from the normal, the wavelets of two neighbouring lines differ in path by $d\sin\theta$. They add where this difference is a whole number of wavelengths. This is the grating condition of the phone spectrometer, @eq:cri-grating: $d\sin\theta_n = n\lambda$. The spots of the orders $n = \pm 1, \pm 2, \ldots$ lie along the radius of the disc, at right angles to the tracks. The order $n = 0$ goes straight back along the beam.

The tracks lie inside the plastic, about $\qty{1.2}{mm}$ under the face of a CD and $\qty{0.6}{mm}$ under that of a DVD. The light bends as it leaves the plastic, but this does not change the angles of the orders. Inside the plastic of index $n_\mathrm{p}$ the wavelength is $\lambda/n_\mathrm{p}$, so the order leaves the tracks at $\sin\theta_\mathrm{in} = n\lambda/(n_\mathrm{p}d)$. At the flat face Snell's law gives $\sin\theta_n = n_\mathrm{p}\sin\theta_\mathrm{in} = n\lambda/d$, and $n_\mathrm{p}$ drops out.

A protractor reads these angles to a degree at best, so we measure two lengths instead. A card with a small hole stands parallel to the disc, at the distance $L$, and the beam passes through the hole (@fig:xry-cd-setup). The two spots of order $n$ fall on the card at the distance $D_n$ apart, so $\tan\theta_n = D_n/(2L)$. With $\sin\theta_n = D_n/\sqrt{D_n^2 + 4L^2}$ the grating condition gives the spacing:

$$ d = n\lambda\,\frac{\sqrt{D_n^2 + 4L^2}}{D_n} . $$ {#eq:xry-cd-spacing}

This holds when the beam meets the disc at right angles and the card is parallel to the disc. Measure the distance between the two spots of an order, not from the hole to one spot. A small tilt of the disc moves the two spots the same way, and the distance between them changes much less.

::: figure fig:xry-cd-setup {fig=q1-05-cd-setup width=1 alt="A view from above. A horizontal line labelled card has a small gap at its middle. Below the gap a small box labelled laser sends a beam straight up through the gap to a thick horizontal bar labelled CD, a distance L above the card. From the point where the beam meets the bar, four rays go down to the card and end in dots: one at a small angle and one at a larger angle on each side of the beam. The two dots on the right are labelled n = 1 and n = 2. The angle between the beam and the inner ray on the right is labelled theta 1. Below the card, double arrows mark D 1 between the two inner dots and D 2 between the two outer dots."}
The lab seen from above, to scale for a CD with $d = \qty{1.6}{\micro m}$, a laser of $\qty{650}{nm}$ and $L = \qty{80}{mm}$. The beam passes through a hole in the card and meets the disc at right angles. The orders $n = \pm 1$ and $\pm 2$ come back to the card, where the spots of order $n$ lie $D_n$ apart; the order $n = 0$ goes back through the hole.
:::

::: example ex:xry-cd-spots (Where the spots fall)
A red laser of $\qty{650}{nm}$ falls at right angles on a CD with $d = \qty{1.6}{\micro m}$, and the card stands at $L = \qty{80}{mm}$. Find $D_1$ and $D_2$. Is there a third order?

*Solution.* For $n = 1$, $\sin\theta_1 = 0.650/1.6 = 0.40625$, so $\theta_1 = \qty{23.97}{°}$ and $D_1 = 2L\tan\theta_1 = \qty{71.1}{mm}$. For $n = 2$, $\sin\theta_2 = 0.8125$, $\theta_2 = \qty{54.34}{°}$ and $D_2 = \qty{223.0}{mm}$. The third order would need $\sin\theta_3 = 1.219$, which no angle has, so the CD shows two orders on each side. A DVD with $d = \qty{0.74}{\micro m}$ shows only the first, at $\theta_1 = \qty{61.45}{°}$.
:::

The uncertainty of $d$ comes from the three readings $D_n$, $L$ and $\lambda$. A small change of each one changes $d$ by the fraction

$$ \left(\frac{u_d}{d}\right)^2 = \cos^4\theta_n\left[\left(\frac{u_D}{D_n}\right)^2 + \left(\frac{u_L}{L}\right)^2\right] + \left(\frac{u_\lambda}{\lambda}\right)^2 . $$ {#eq:xry-cd-uncertainty}

The factor $\cos^4\theta_n$ makes the large angles forgiving. At $\theta = \qty{55}{°}$ an error of 1 percent in $D_n$ or $L$ gives only 0.33 percent in $d$. But the wavelength enters in full, and no choice of angle reduces its share.

## The lab

::: lab lab:xry-cd-grating (The track pitch of a CD and a DVD) {kind=home kit=optics}
*Goal.* Measure the track spacing of a CD and a DVD from the angles of their orders, and compare it with the standards.

*Kit.* A red laser pointer, class 2, below $\qty{1}{mW}$, with its wavelength on the label. A CD and a DVD that you no longer need. A sheet of white card of size A4, a pencil and a ruler of $\qty{30}{cm}$ with millimetres. Some books to hold the parts upright, and tape.

*Steps.*

1. Make a hole of about $\qty{3}{mm}$ with the pencil in the middle of the card, $\qty{6}{cm}$ from its long edge. Stand the card upright on the table against a book, with its long edge down.
2. Lay the laser on books behind the card, so that the beam passes through the hole parallel to the table, $\qty{6}{cm}$ above it. Tape the button down, or use a rubber band.
3. Stand the CD on its edge, shiny side to the card. Tape it to a book so that it stays upright and parallel to the card. Its centre is now at the height of the beam. Move it so that the beam hits the disc about $\qty{4}{cm}$ to the side of its centre. Then the radius of the disc at the spot is horizontal, and the orders spread along the card.
4. Set the distance from the card to the face of the disc to $L = \qty{80}{mm}$. Turn the disc until the order $n = 0$ goes back into the hole and the two spots of each order lie at equal distances from it.
5. Mark the centre of each spot on the card with the pencil. Switch the laser off, and measure $D_1$ and $D_2$ between the marks of each order.
6. Do the same with the DVD at $L = \qty{60}{mm}$, where its first order falls on the card.

*Analysis.*

1. For each order, find $\theta_n$ from $\tan\theta_n = D_n/(2L)$ and $d$ from @eq:xry-cd-spacing.
2. Find $u_d$ from @eq:xry-cd-uncertainty. Take $u_D = u_L = \qty{1}{mm}$ for the reading of the ruler. The label of a red pointer gives $\qty{650}{nm}$, and diodes of the same kind differ by several nanometres, so take $u_\lambda = \qty{10}{nm}$.
3. Compare each $d$ with the value of the standard. The difference should be less than about twice the combined uncertainty.

*A sample record.* The readings below are simulated, not measured. They come from a model with a laser of $\qty{655}{nm}$, a CD with $d = \qty{1.600}{\micro m}$ and a DVD with $d = \qty{0.740}{\micro m}$. Each spot has a random reading error of $\qty{0.7}{mm}$, and each $D_n$ is rounded to $\qty{0.5}{mm}$. The analysis uses the label value, $\lambda = \qty{650}{nm}$.

| Disc | Order $n$ | $L$ (mm) | $D_n$ (mm) | $\theta_n$ | $d$ (µm) | $u_d$ (µm) |
| --- | --- | --- | --- | --- | --- | --- |
| CD | 1 | 80.0 | 71.0 | $\qty{23.93}{°}$ | 1.603 | 0.035 |
| CD | 2 | 80.0 | 228.5 | $\qty{55.00}{°}$ | 1.587 | 0.025 |
| DVD | 1 | 60.0 | 229.0 | $\qty{62.34}{°}$ | 0.734 | 0.012 |

*Results.* For the second order of the CD, @eq:xry-cd-uncertainty has three parts. They are $\qty{0.002}{\micro m}$ from $D_2$, $\qty{0.007}{\micro m}$ from $L$ and $\qty{0.024}{\micro m}$ from $\lambda$, so $d = (1.587 \pm 0.025)\ \mathrm{\mu m}$. This lies $\qty{0.013}{\micro m}$ below the $\qty{1.6}{\micro m}$ of the standard, inside its tolerance of $\pm\qty{0.1}{\micro m}$ [@ecma130]. The DVD gives $d = (0.734 \pm 0.012)\ \mathrm{\mu m}$, against $(0.74 \pm 0.03)\ \mathrm{\mu m}$ [@ecma267]. @fig:xry-cd-result shows the three readings with the lines of the two standards.

*Doubts.* The first and the second order of the CD share $L$ and $\lambda$, so their errors are correlated, with a coefficient of 0.80. Their mean has $u_d = \qty{0.029}{\micro m}$, more than the second order by itself, because the share of $\lambda$ does not average down. Their difference is almost free of $\lambda$: $(0.016 \pm 0.022)\ \mathrm{\mu m}$, so the two orders agree. The wavelength is the largest error, and the record shows it. In the model the laser has $\qty{655}{nm}$, so every $d$ above is 0.8 percent low. This is less than its uncertainty, and nothing in the readings reveals it. The depth of the tracks under the plastic moves each spot outwards by less than $\qty{1}{mm}$, which is inside $u_D$.

*Your record.* Make the same table with your readings. If you built the phone spectrometer of @lab:cri-phone-spectrometer, measure the wavelength of your laser with it to about $\qty{1}{nm}$, and see how $u_d$ falls. A green pointer at $\qty{532}{nm}$ has a third order on the CD. But it leaves at $\qty{85.95}{°}$, almost along the disc, and misses the card.

::: safety
Use only a laser pointer of class 2, below $\qty{1}{mW}$, with a label. Never point it at an eye, at a person or at an animal. Never look along the beam or at its reflection from the disc. Keep the beam a few centimetres above the table, and keep your eyes above the level of the beam and its orders. Switch the laser off before you move the disc or the card, and before you bend down to the table.
:::
:::

::: figure fig:xry-cd-result {fig=q1-05-cd-result width=0.8 alt="A plot of the sine of the angle, from 0 to 1, against n times lambda in micrometres, from 0 to 1.5. A dotted horizontal line at 1 is labelled sine theta = 1. A thin shaded wedge from the origin rises to the right across the plot, with a solid line in its middle labelled CD 1.6 micrometres; two dots lie on it, at 0.65 and 0.41 and at 1.30 and 0.82. A steeper thin wedge from the origin, with a dashed line in its middle labelled DVD 0.74 micrometres, ends at the dotted line near 0.74; one open circle lies on it at 0.65 and 0.89."}
The simulated sample record, not a measurement: $\sin\theta_n$ from the spots against $n\lambda$ with $\lambda = \qty{650}{nm}$. The dots are the CD and the open circle is the DVD. Each line has the slope $1/d$ of the standard, and its shaded wedge covers the tolerance [@ecma130; @ecma267]. An order exists only below the dotted line $\sin\theta = 1$, so the DVD has one order for red light. The errors of $\sin\theta_n$ are smaller than the dots; the error of $\lambda$ moves all three points sideways together.
:::

## A CD and a crystal

The CD and the rock salt both sort waves by their paths, but the geometry differs. The tracks of a CD lie in one surface, so the waves of the lines need to agree only along the surface. For each wavelength shorter than $d$ there is an angle, and white light spreads into colours. A crystal has its planes stacked in depth as well, and the waves of all the planes must agree too. This happens only at the glancing angle of Bragg's law, @eq:xry-bragg. So a crystal turned at a random angle sends back almost nothing, and a CD always sends back a spectrum.

The angles are also counted differently. The grating angle $\theta_n$ is measured from the normal of the disc. The Bragg angle is the glancing angle from the planes, and the beam turns by $2\theta$ (@fig:xry-bragg-angle).

The ratio $\lambda/d$ sets where the orders fall. The red laser on a CD has $\lambda/d = 0.41$, and on a DVD $0.88$. The K-alpha line of molybdenum on rock salt, $\qty{71.07}{pm}$ on $d = \qty{281.94}{pm}$, has $0.25$. All three ratios lie between 0.1 and 1, so the orders leave at angles that a ruler or a spectrometer can measure. Visible light on rock salt has a ratio near 1800, and then no order exists. X-rays on a CD have a ratio near $4 \times 10^{-5}$, and their orders leave within a hundredth of a degree of the beam.
