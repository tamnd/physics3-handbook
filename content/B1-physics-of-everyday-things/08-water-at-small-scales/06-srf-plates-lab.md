---
title: "Lab: water between glass plates"
---

Two sheets of glass from old photo frames, a coin and a few playing cards can test the law of capillary rise at home. The water between the plates climbs high enough to read with a ruler, and a phone photo keeps the whole water line at once. In the first part of this lab the plates form a wedge, and the water line traces the hyperbola of @eq:srf-wedge. In the second part the plates stand parallel at four gaps, as in @eq:srf-plates. Both parts give the same product $\gamma\cos\theta_\mathrm{c}$ for water on your glass.

Clear plastic straws would test @eq:srf-jurin in round tubes. Water hardly wets most plastics, though, so the rise in a straw is small and changes from one straw to the next. Glass that you clean well gives a far steadier line.

::: lab lab:srf-plates (Water between two plates) {kind=home kit=phone}
*Goal.* Photograph the water line between two glass plates that form a wedge, and fit it with $h = k/x$. Then measure the rise between parallel plates at four gaps. Find $\gamma\cos\theta_\mathrm{c}$ from both, and compare it with the value for clean glass.

*Kit.* Two flat sheets of glass from photo frames, about $\qty{13}{cm}$ by $\qty{18}{cm}$. A coin $\qty{1.5}{mm}$ thick, a pack of playing cards and two strong paper clips or clothes pegs. A shallow tray, water with a drop of food colour, washing-up liquid and a soft cloth. A ruler marked in millimetres, a pair of callipers if you have one, and the phone with its camera.

::: safety
Handle the glass by its edges, and cover sharp edges with tape before you start. Work on a table, away from the stove and from electric sockets. Wipe up spilled water at once, so that nobody slips. If a plate cracks, stop and put the pieces in a box, not in the bin.
:::

@fig:srf-lab-setup shows the plates in the tray and the phone in front of them, seen from above.

::: figure fig:srf-lab-setup {fig=b1-08-lab-setup width=1}
Left: seen from above, two glass plates stand in a tray of coloured water. They touch along their left edge, a coin holds them apart at $x_0 = \qty{10}{cm}$, and a ruler stands behind them. The phone faces the plates from $\qty{30}{cm}$ away. Right: the same plates, seen from above, held parallel by stacks of playing cards at both edges. The drawing is to scale, except for the gaps between the plates.
:::

*Method, part 1.* @fig:srf-lab-wedge shows the readings you will compare.

1. Wash both plates with washing-up liquid, rinse them well in clean water and let them drain. From now on touch them only at the edges, since a fingerprint leaves grease.
2. Lay one plate on the other. Slip the coin between them at $\qty{10}{cm}$ from the left edge, and press the left edges together with a clip.
3. Stand the plates upright in the tray, with $\qty{1}{cm}$ of coloured water. Tape the ruler upright behind them, with its zero at the level of the water in the tray.
4. Wait a minute for the water to settle. Hold the phone level, square to the plates and $\qty{30}{cm}$ away, and take the photo.
5. On the photo, read the height $h$ of the water line above the level in the tray at several distances $x$ from the touching edge.

*Method, part 2.* @fig:srf-lab-plates shows the readings you will compare.

1. Measure a stack of 20 cards with the callipers, or with the ruler, and divide by 20 to find the thickness of one card.
2. Cut strips from spare cards. Clip the plates together with one strip at each side edge, so that they stand parallel with the gap of one card.
3. Stand them in the tray and read the height of the water in the middle of the plates, away from the strips.
4. Take the plates out, dry the strips, and repeat with stacks of 2, 3 and 4 strips at each edge.

*Analysis, part 1.* By @eq:srf-wedge the product $h x$ is the same all along the plates. Plot $h$ against $1/x$: the points should fall on a line through zero with the slope $k$. Then
$$ \gamma\cos\theta_\mathrm{c} = \frac{k\rho g d_0}{2x_0} . $$

*Analysis, part 2.* By @eq:srf-plates, $h = s/d$ with $s = 2\gamma\cos\theta_\mathrm{c}/(\rho g)$. Plot $h$ against $1/d$, find the slope $s$ of the best line through zero, and $\gamma\cos\theta_\mathrm{c} = s\rho g/2$.

*Sample readings, part 1.* The readings below are simulated, not measured. They take $\gamma\cos\theta_\mathrm{c} = \qty{0.062}{N/m}$, as for glass that is not perfectly clean. A random error of $\qty{0.1}{cm}$ is added to each height, which is then rounded to $\qty{0.1}{cm}$. The model column uses $\gamma = \qty{0.0727}{N/m}$ and $\theta_\mathrm{c} = 0$, with $k = \qty{9.90}{cm^2}$ as in @sec:srf-capillary-rise.

| $x$ (cm) | $h$, simulated (cm) | Model (cm) |
| --- | --- | --- |
| 1.5 | 5.5 | 6.60 |
| 2.0 | 4.2 | 4.95 |
| 3.0 | 2.9 | 3.30 |
| 4.0 | 2.3 | 2.47 |
| 5.0 | 1.8 | 1.98 |
| 6.0 | 1.4 | 1.65 |
| 8.0 | 1.1 | 1.24 |

A line through zero fitted to $h$ against $1/x$ has the slope $k = \qty{8.45(11)}{cm^2}$. The points scatter about it by about $\qty{0.1}{cm}$, the error put in, and show no trend. With $d_0 = \qty{1.5}{mm}$ and $x_0 = \qty{10}{cm}$ this gives
$$ \gamma\cos\theta_\mathrm{c} = \frac{\qty{8.45e-4}{m^2} \times \qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2} \times \qty{1.5e-3}{m}}{2 \times \qty{0.10}{m}} = \qty{0.0621}{N/m} , $$
with an uncertainty of $\qty{0.0008}{N/m}$ from the fit. The fitted $k$ lies 15 percent below the model, and every simulated reading lies below the model curve.

::: figure fig:srf-lab-wedge {fig=b1-08-lab-wedge width=0.85}
The height of the water line between two plates against the distance from their touching edge. The dots are seven simulated readings from a phone photo. The solid curve is the hyperbola fitted to them, with $k = \qty{8.45}{cm^2}$, and the dashed curve is the model for clean glass, with $k = \qty{9.90}{cm^2}$. The readings are simulated, not measured.
:::

*Sample readings, part 2.* These readings are also simulated, not measured, with the same $\gamma\cos\theta_\mathrm{c}$ and the same error. A stack of 20 cards is taken as $\qty{6.0}{mm}$ thick, so one card is $\qty{0.30}{mm}$.

| Cards | $d$ (mm) | $h$, simulated (cm) | Model (cm) |
| --- | --- | --- | --- |
| 1 | 0.30 | 4.2 | 4.95 |
| 2 | 0.60 | 2.0 | 2.47 |
| 3 | 0.90 | 1.4 | 1.65 |
| 4 | 1.20 | 1.1 | 1.24 |

The best line through zero has the slope $s = \qty{0.1252(16)}{cm^2}$, so
$$ \gamma\cos\theta_\mathrm{c} = \frac{\qty{1.252e-5}{m^2} \times \qty{998.2}{kg/m^3} \times \qty{9.81}{m/s^2}}{2} = \qty{0.0613}{N/m} , $$
with an uncertainty of $\qty{0.0008}{N/m}$. The two parts differ by $\qty{0.0008}{N/m}$, less than their combined uncertainty of $\qty{0.0011}{N/m}$, so they agree.

::: figure fig:srf-lab-plates {fig=b1-08-lab-plates width=0.85}
The rise of water between parallel plates against one over the gap. The dots are four simulated readings, for gaps of one to four playing cards. The solid line is the best line through zero, and the dashed line is the model for clean glass. The readings are simulated, not measured.
:::

*Model and limits.* The simulated readings cannot test the physics, because they were made from the model with $\gamma\cos\theta_\mathrm{c} = \qty{0.062}{N/m}$. They show that the method finds that value again, to about one percent, from a ruler read to $\qty{0.1}{cm}$. A real pair of plates adds errors of its own. Glass from a frame is not perfectly flat, so the gap differs a little from what the coin or the cards say. The wedge law needs a gap much narrower than $\ell_\mathrm{c}$, and at $x = \qty{8}{cm}$ the gap is $\qty{1.2}{mm}$, nearly half of it. Near the touching edge the water may reach the top of the plates, so readings closer than $\qty{1.5}{cm}$ are lost.

*Questions.* If your readings, like the simulated ones, fall below the model, what contact angle do they give? Does the error in the thickness of the coin matter more for the wedge than the error in a card does for the parallel plates?
:::

The two answers follow from the numbers. With $\gamma = \qty{0.0727}{N/m}$, a value of $\gamma\cos\theta_\mathrm{c}$ near $\qty{0.062}{N/m}$ gives $\cos\theta_\mathrm{c} = 0.85$, so the contact angle is about $\qty{32}{°}$. A trace of grease left on the glass is enough for that. The coin enters $\gamma\cos\theta_\mathrm{c}$ once, so an error of $\qty{0.1}{mm}$ in $\qty{1.5}{mm}$ shifts the result by 7 percent. The cards are measured as a stack of 20, so the same ruler error shrinks to under 2 percent. A clean pair of plates and a phone thus measure $\gamma\cos\theta_\mathrm{c}$ to a few percent.
