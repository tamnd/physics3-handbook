---
title: "Lab: sunlight and a salted candle"
---

Kirchhoff's test of 1859 needs no more than the phone spectrometer of Chapter 1. Sunlight from white paper shows H$\beta$, H$\alpha$ and the D lines as dark dips, and a candle flame with salt shows the D lines bright. You measure all four, compare them with NIST, and test whether the bright and the dark D lines lie at one place. The new step is a calibration that reaches the red.

## A calibration that reaches the red

The calibration of Chapter 1 ends at the yellow mercury line, $\qty{579.07}{nm}$. In the sample record below, H$\alpha$ lands at $X = 2642\ \mathrm{px}$, $568\ \mathrm{px}$ beyond the last mercury line. The quadratic of @eq:cri-calibration gives $\qty{667.0}{nm}$ there, $\qty{10.7}{nm}$ too long, because a fit only holds between its lines. Lines in the red come from a neon glow lamp, the small orange lamp in the switch of some power strips and night lights. Of its many orange and red lines, four are easy to name [@kramida2026]. The line at $\qty{585.25}{nm}$ is the brightest in the yellow, $\qty{640.22}{nm}$ is the brightest red line, and the other two are $\qty{650.65}{nm}$ and $\qty{659.90}{nm}$.

Nine lines from $\qty{404.66}{nm}$ to $\qty{659.90}{nm}$ span a wider range, and over it the quadratic bends too little. Fitted to the nine lines of the sample record below, it leaves residuals up to $\qty{1.33}{nm}$, with $s = \qty{0.87}{nm}$. A cubic fits them well:
$$
\lambda = b_0 + b_1 x + b_2 x^2 + b_3 x^3, \qquad x = X - X_\mathrm{c}.
$$ {#eq:bhr-cubic}
It has $9 - 4 = 5$ degrees of freedom, and its value of $s$ is $\qty{0.26}{nm}$. Like the quadratic, it holds only between its first and its last line.

## The lab

::: lab lab:bhr-sun-and-flame (Sunlight and a salted candle) {kind=home kit=phone}
*Goal.* Measure H$\beta$, H$\alpha$ and the D lines as dark lines in sunlight. Measure the D lines as bright lines in a candle flame with salt. Compare the wavelengths with NIST, and test whether the bright and the dark D lines lie at one place.

*Kit.* The phone spectrometer of @lab:cri-phone-spectrometer and its fluorescent lamp. A neon glow lamp, in the switch of a power strip or in a night light. A sheet of white paper and a sunny day. A candle in a firm holder on a plate, kitchen salt, a wooden skewer and a glass of water. An adult must be present while the candle burns.

*Set-up.* @fig:bhr-lab-setup shows the two set-ups.

1. Tape the phone into the box so that it cannot move during the whole lab. All the photos then share one calibration.
2. Lay the paper flat in full sunlight. Stand in the shade beside it, and aim the slit down at the paper from about $\qty{20}{cm}$. The Sun stays behind the box.
3. For the flame, use a dark room. Wet the tip of the skewer, dip it in salt, and keep it beside the plate. Set the slit about $\qty{25}{cm}$ from the candle, at the height of the flame.

::: figure fig:bhr-lab-setup {fig=q1-08-lab-setup width=1 alt="Two panels. Panel a: a sheet of paper labelled white paper lies flat on the ground in sunlight, with parallel rays coming down onto it from the upper left. A box, drawn as a long rectangle with a slit at its lower end, stands in a grey area labelled shade to the right and points down at the paper. Panel b: a candle on a plate with its flame. A skewer comes in from the right and its tip touches the edge of the flame. The box points at the flame from the left at a distance labelled 25 cm. A glass labelled water stands beside the plate."}
The two set-ups. (a) Sunlight from white paper, with the box in the shade and the Sun behind it. (b) A candle flame with a salted skewer at its edge, seen from $\qty{25}{cm}$, with water at hand.
:::

*Steps.*

1. Take a photo of the fluorescent lamp and one of the neon lamp. Read the positions $X$ of the five mercury lines and of the four neon lines. Count the neon lines from the brightest red one, $\qty{640.22}{nm}$.
2. Take a photo of the sunlit paper. Find the dips of H$\beta$, of the D lines and of H$\alpha$, and read the lowest point of each. The dip of the magnesium lines near $\qty{517}{nm}$ shows too.
3. Take a photo of the candle without salt. Then hold the salted tip at the edge of the flame, so that the flame flares yellow, and take a second photo. Read the peak of the yellow line.
4. At the end take a second photo of each lamp. If its lines have moved, the phone has moved, and the readings of the Sun and the flame need a new calibration.

*Analysis.*

1. Fit @eq:bhr-cubic to the nine lines with $X_\mathrm{c} = 1600\ \mathrm{px}$. As in Chapter 1, the covariance matrix is $\mathbf{C} = s^2(\mathbf{A}^\mathsf{T}\mathbf{A})^{-1}$, now with the rows $(1, x_i, x_i^2, x_i^3)$ in $\mathbf{A}$.
2. For each reading find $\lambda$, and $\sigma_\mathrm{fit}^2 = \mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ with $\mathbf{J} = (1, x, x^2, x^3)$. Add the reading error times the slope $\mathrm{d}\lambda/\mathrm{d}X = b_1 + 2b_2x + 3b_3x^2$ in quadrature. A broad shallow dip is harder to read than a bright line, so take $2\ \mathrm{px}$ for the dips and $1.5\ \mathrm{px}$ for the flame.
3. Compare H$\beta$ and H$\alpha$ with NIST, $\qty{486.135}{nm}$ and $\qty{656.279}{nm}$ in air [@kramida2026]. The spectrometer cannot split the D pair, so compare the D readings with its centre. In a thin flame D2 is twice as bright as D1, and the centre is $\qty{589.194}{nm}$. In the Sun the dips of D2 and D1 take out $\qty{105.8}{pm}$ and $\qty{77.0}{pm}$ of the spectrum [@kurucz2005]. With these weights the centre is $\qty{589.247}{nm}$.
4. Find the difference of the flame and the Sun. The two readings use the same coefficients, so their errors from the fit are correlated. The fit part of the difference is $(\mathbf{J}_1 - \mathbf{J}_2)\mathbf{C}(\mathbf{J}_1 - \mathbf{J}_2)^\mathsf{T}$, and the two reading errors add to it.
5. Turn H$\alpha$ into the wavelength in vacuum with @eq:bhr-edlen, and find $R_\mathrm{H} = 36/(5\lambda_\mathrm{vac})$ from @eq:bhr-rydberg.

*A sample record.* The readings in the table are simulated, not measured. The lines of the lamps come from the model of the spectrometer of Chapter 1, with a reading error of $1.5\ \mathrm{px}$ added at random. The sunlight is the Kitt Peak atlas [@kurucz2005], seen through the model camera with a resolution of $6\ \mathrm{px}$. The flame is a glow of soot at $\qty{1700}{K}$ with the two D lines on it. Take your own photos and use your own numbers.

| Light | Line | $X$ (px) |
| --- | --- | --- |
| mercury | $\qty{404.66}{nm}$, $\qty{435.83}{nm}$, $\qty{546.08}{nm}$ | 1120, 1282, 1876 |
| mercury | $\qty{576.96}{nm}$, $\qty{579.07}{nm}$ | 2063, 2074 |
| neon | $\qty{585.25}{nm}$, $\qty{640.22}{nm}$ | 2116, 2508 |
| neon | $\qty{650.65}{nm}$, $\qty{659.90}{nm}$ | 2592, 2677 |
| sunlit paper | dip of H$\beta$ | 1544 |
| sunlit paper | dip of the D lines | 2142 |
| sunlit paper | dip of H$\alpha$ | 2642 |
| candle with salt | peak of the D lines | 2141 |

: The simulated sample record of the lab. {#tbl:bhr-lab-record}

*Results.* The cubic fit gives $b_0 = \qty{496.51(28)}{nm}$, $b_1 = (0.18513 \pm 0.00037)\ \mathrm{nm/px}$, $b_2 = (-1.90 \pm 0.15) \times 10^{-5}\ \mathrm{nm/px^2}$ and $b_3 = (-1.12 \pm 0.14) \times 10^{-8}\ \mathrm{nm/px^3}$, @fig:bhr-lab-calibration. Its nine residuals lie between $\qty{-0.31}{nm}$ and $\qty{+0.27}{nm}$, and $s = \qty{0.26}{nm}$. The coefficients are strongly correlated; for $b_2$ and $b_3$ the correlation is $-0.97$.

::: figure fig:bhr-lab-calibration {fig=q1-08-lab-calibration width=1 alt="Two panels. Panel a: the wavelength from 380 to 720 nm against the pixel position from 1000 to 3000 px. Five mercury points from 1120 to 2074 px and four neon points from 2116 to 2677 px lie on a gently bending fitted curve. A dashed curve, the quadratic through the mercury points only, leaves it beyond 2074 px and lies about 11 nm higher at 2642 px, where a vertical line is labelled H alpha. Panel b: the residuals of the nine points from the cubic, between minus 0.31 and plus 0.27 nm, around a zero line, inside a shaded band of plus and minus 0.26 nm."}
The calibration of the sample record, from simulated readings, not a measurement. (a) The mercury lines (dots), the neon lines (rings) and the cubic fit @eq:bhr-cubic. The dashed curve is the quadratic of Chapter 1 through the mercury lines only; at the pixel of H$\alpha$ it is $\qty{10.7}{nm}$ too long. (b) The residuals of the cubic, with the band $\pm s = \pm\qty{0.26}{nm}$.
:::

@fig:bhr-lab-spectra shows the two simulated spectra, and @tbl:bhr-lab-results lists the four wavelengths. For H$\alpha$ the four terms on the diagonal of $\mathbf{J}\mathbf{C}\mathbf{J}^\mathsf{T}$ add up to $\qty{5.41}{nm^2}$. The terms off the diagonal take nearly all of it away and leave $\qty{0.030}{nm^2}$. Without them $\sigma_\mathrm{fit}$ would be $\qty{2.33}{nm}$ instead of $\qty{0.17}{nm}$.

::: figure fig:bhr-lab-spectra {fig=q1-08-lab-spectra width=1 alt="Two panels against the wavelength from 420 to 680 nm. Panel a: the brightness of the sunlit paper, a broad hump that rises steeply from the left, is highest near 480 nm, falls slowly to 600 nm and steeply above 640 nm. Four shallow dips are marked: H beta at 486 nm, Mg b at 517 nm, Na D at 589 nm and H alpha at 656 nm. Panel b: the brightness of the candle flame with salt, a low curve that rises towards the red and falls above 640 nm, with one tall narrow peak at 589 nm labelled Na D."}
Simulated spectra, not measurements, as the model camera of the sample record sees them. (a) Sunlight from white paper: the Kitt Peak atlas [@kurucz2005] times a black body at $\qty{5772}{K}$ and the camera response, at a resolution of $\qty{1}{nm}$. (b) A candle flame with salt: the glow of soot at $\qty{1700}{K}$ and the two D lines, which the spectrometer shows as one peak. Both rows are scaled to 1 at their highest point.
:::

| Line | $\lambda$ (nm) | $\sigma_\mathrm{fit}$ (nm) | reading (nm) | $\sigma$ (nm) | reference (nm) | difference (nm) |
| --- | --- | --- | --- | --- | --- | --- |
| H$\beta$, Sun | 486.085 | 0.29 | 0.37 | 0.47 | 486.135 | $-0.05$ |
| D, Sun | 589.476 | 0.14 | 0.31 | 0.34 | 589.247 | $+0.23$ |
| H$\alpha$, Sun | 656.079 | 0.17 | 0.22 | 0.28 | 656.279 | $-0.20$ |
| D, flame | 589.322 | 0.14 | 0.23 | 0.27 | 589.194 | $+0.13$ |

: The wavelengths of the simulated sample record and their uncertainties: from the fit, from the reading and in total. The references are the NIST lines in air [@kramida2026] and the centres of the D pair. {#tbl:bhr-lab-results}

All four differences are smaller than their uncertainties, @fig:bhr-lab-results. The bright D line of the flame and the dark D line of the Sun differ by $\qty{-0.15(39)}{nm}$, so they lie at one place. In this difference the part from the fit is only $\qty{0.0006}{nm}$, because the two pixels are one apart and share the error of the calibration. If you treated the two readings as independent, you would get $\qty{0.44}{nm}$ instead of $\qty{0.39}{nm}$.

::: figure fig:bhr-lab-results {fig=q1-08-lab-results width=0.85 alt="A plot with four rows, labelled H beta Sun, D Sun, H alpha Sun and D flame. Each row has a dot with a horizontal error bar for the measured minus the reference wavelength, on an axis from minus 1 to plus 1 nm. The dots lie at minus 0.05, plus 0.23, minus 0.20 and plus 0.13 nm, with bars of 0.47, 0.34, 0.28 and 0.27 nm on each side. A vertical dashed line marks zero, and every bar crosses it."}
The wavelengths of the simulated sample record, not a measurement, less the NIST lines in air [@kramida2026] and the centres of the D pair. The bars are one standard deviation.
:::

The two hydrogen lines also test Balmer's formula without any constant. By @eq:bhr-rydberg the ratio of the wavelengths of H$\alpha$ and H$\beta$ is $(\frac{1}{4} - \frac{1}{16})/(\frac{1}{4} - \frac{1}{9}) = 1.35$ in vacuum, and 1.3500 in air. The record gives $1.3497 \pm 0.0014$. From H$\alpha$ in vacuum, $\qty{656.260}{nm}$, you get $R_\mathrm{H} = \qty{1.09713(47)e7}{m^{-1}}$. It agrees with the value of Section 4 within its uncertainty.

*Doubts.* At a resolution of $\qty{1}{nm}$ the solar dips are shallow. In the model, H$\alpha$ keeps 0.72 of the light around it, and the D lines 0.86. So use several photos and average the readings. The response of the camera falls fast above $\qty{650}{nm}$, so the row slopes under H$\alpha$ and its lowest point shifts a little to the blue. Read it on the row divided by a smooth curve through the surroundings of the dip. A candle often shows a weak D line even without salt, from the sodium in dust and in the wax. The salted flame flickers, so take the photo while it is bright. Some power strips have an LED in the switch instead of a neon lamp; an LED gives a broad band and no lines.

*Your record.* Make the same tables with your own readings and the same fit. Find your ratio of H$\alpha$ to H$\beta$ and your $R_\mathrm{H}$, and decide whether your spectrometer can tell $R_\mathrm{H}$ from $R_\infty$ (@exr:bhr-lab-rydberg). Try a salt substitute with potassium chloride in the flame, and look for the violet pair of potassium near $\qty{404}{nm}$.

::: safety
Never look at the Sun, through the box or without it, and never point the camera at the Sun. Use only the light from white paper in the sun. An adult must be present while the candle burns. Put the candle on a plate on a firm table, away from paper and curtains, and tie back long hair. Keep the glass of water at hand. Hold the skewer by its far end, and put it into the water when you have finished. Use the neon lamp only in its closed switch or night light, and never open it. Use the fluorescent lamp only in its fitting, with the rules of Chapter 1.
:::
:::

With a spectrometer that cost almost nothing you have repeated the test that put sodium in the Sun. Kirchhoff and Bunsen went on with the same reasoning to find iron, magnesium and calcium there [@kirchhoff1860b]. The next chapter turns from light to electrons. Franck and Hertz fired electrons into a gas, and found that the atoms take energy only in the steps of these levels.
