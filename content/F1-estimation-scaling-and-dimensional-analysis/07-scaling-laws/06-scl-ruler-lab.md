---
title: "Lab: a ruler that sings"
---

Can a ruler test a scaling law? Hold it flat on a table with part of it over the edge, and pluck the free end. It vibrates with a low buzz, and the shorter the free part, the higher the note. The ruler is a beam of one thickness, so by @eq:scl-beam its frequency should fall as $L^{-2}$ with the free length $L$. This lab tests that exponent.

::: lab lab:scl-singing-ruler (A ruler that sings) {kind=home kit=phone}
*Goal.* Measure the lowest frequency of a steel ruler at five free lengths from 5 cm to 10 cm. Find the exponent of $L$ from a fit on log axes, and compare it with $-2$.

*Kit.* A steel ruler of 30 cm, the thin and flat kind. A table with a firm, square edge. A heavy book. A phone with an app that shows the spectrum of the sound, such as phyphox (Audio Spectrum). A second ruler to measure the free length.

*Steps.*

1. Put the ruler flat on the table, at a right angle to the edge. Put the book on the ruler, with its edge on the edge of the table (@fig:scl-lab-setup).
2. Push the ruler out until the free length, from the edge of the table to the end of the ruler, is 5.0 cm. Press the book down with one hand.
3. Put the phone on the table, near the ruler and out of its path. Start the spectrum. In phyphox, choose the largest number of samples, so that the steps of frequency are small.
4. Pluck the free end down by about 5 mm and let it go. Read the frequency of the highest peak. Make five plucks.
5. Repeat at 6.0, 7.0, 8.0 and 10.0 cm.
6. Find the mean $\bar f$ of the five readings at each length and its standard uncertainty. Plot $\log \bar f$ against $\log L$, fit a line, and find its slope.

::: safety
The book must hold the ruler firmly. Keep your face, and the faces of others, out of the path of the free end. Do not bend the ruler by more than 1 cm. A ruler with a sharp or broken end can cut: use a ruler with a smooth end.
:::
:::

::: figure fig:scl-lab-setup {fig=f1-07-lab-setup width=0.8}
The set-up of @lab:scl-singing-ruler. A book holds the ruler on the table, and the free length $L$ is over the edge. The phone records the sound. Not to scale.
:::

## The analysis

*Simulated readings.* The readings of this section are simulated, not measured, so use your own. They come from @eq:scl-beam for a ruler of thickness 0.80 mm with a random scatter of 1 %. The length in the formula is 4 mm longer than the free length, for a reason the next part gives.

| $L$ (cm) | Five readings (Hz) | $\bar f$ (Hz) |
| --- | --- | --- |
| 5.0 | 221.3, 218.9, 224.0, 220.2, 222.6 | 221.4 ± 0.9 |
| 6.0 | 158.4, 157.0, 160.1, 156.2, 158.9 | 158.1 ± 0.7 |
| 7.0 | 118.0, 119.6, 117.2, 118.9, 120.1 | 118.8 ± 0.5 |
| 8.0 | 91.8, 92.9, 91.1, 93.4, 92.0 | 92.2 ± 0.4 |
| 10.0 | 60.4, 59.6, 61.0, 60.0, 59.3 | 60.1 ± 0.3 |

Each uncertainty is the standard uncertainty of the mean of five readings. A least-squares fit to the five points of $\log \bar f$ against $\log L$ gives the slope $-1.881 \pm 0.011$ (@fig:scl-lab-loglog). That is 11 standard uncertainties above $-2$, so something is missing.

::: figure fig:scl-lab-loglog {fig=f1-07-lab-loglog width=0.8}
The frequencies of @lab:scl-singing-ruler against the free length, on log axes, with bars of one standard uncertainty and the line of the fit. The readings are simulated. The dashed line has the slope $-2$ of @eq:scl-beam.
:::

*The condition.* @eq:scl-beam holds for a beam held rigidly at the point where its free length starts. A table and a book do not hold it rigidly. The ruler bends a little under the book, behind the edge, so it vibrates as if it were a little longer, with the length $L + \delta$. The extra length $\delta$ is the same at each $L$. So it matters most for the short lengths, and it makes the slope less steep.

*A test of the condition.* How can we find $\delta$? If $f = C/(L+\delta)^{2}$, then $1/\sqrt{f} = (L + \delta)/\sqrt{C}$, a straight line against $L$. The fit of $1/\sqrt{\bar f}$ against $L$ meets the axis at $L = -\delta$, and gives $\delta = \qty{4.3}{mm} \pm \qty{0.2}{mm}$. The slope and the intercept come from the same points, so the uncertainty uses their covariance. With $L + \delta$ in place of $L$, the fit on log axes gives the slope $-1.998 \pm 0.004$, 0.5 standard uncertainties from $-2$. But the fit for $\delta$ assumed the exponent $-2$, so this is a test of consistency only.

*What the lab shows.* The law $f \propto L^{-2}$ holds for a beam with a rigid clamp. A real clamp adds a small, fixed length, which changes the fitted exponent much more than the scatter of the readings does. A fit of the extra length tests this condition, and with that length the law holds.
