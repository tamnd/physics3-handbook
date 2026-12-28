---
title: "Lab: the colour of carrots"
---

The opening of this chapter asked whether a wave in a box of the length of a molecule can tell the colour of a carrot. Section 6 answered no, with Kuhn's numbers. In this lab you measure the band of β-carotene yourself, in oil from grated carrots, with the phone spectrometer of Chapter 1. Then you find the box that the band asks for and compare it with the molecule.

## Absorbance

Light of the wavelength $\lambda$ falls on a glass of oil. Through clean oil the camera records the brightness $I_0$, and through oil with pigment the brightness $I$. The absorbance is
$$
A = \log_{10}\frac{I_0}{I}.
$$ {#eq:sch-absorbance}
An absorbance of 1 lets a tenth of the light through, and 2 a hundredth. Each thin layer of the oil takes away the same fraction of the light that reaches it. So for a dilute solution, light of one wavelength and no scattering, $A$ is proportional to the amount of pigment on the path of the light. This is the law of Beer and Lambert. The reference $I_0$ through clean oil in the same glass removes the oil, the glass and the lamp from the result.

## How much carrot

A raw carrot holds about $\qty{8.3}{mg}$ of β-carotene in $\qty{100}{g}$ [@usda2019sr]. Grate $\qty{50}{g}$, half a medium carrot, into $\qty{100}{mL}$ of oil. The carrot then holds $\qty{4.1}{mg}$. Say that half of it goes into the oil. A solution of $\qty{1}{g}$ of β-carotene in $\qty{100}{mL}$ has the absorbance 2592 across $\qty{1}{cm}$ at the peak [@britton2004]. Our oil, with $\qty{2.1}{mg}$ in $\qty{100}{mL}$, has $A = 5.4$ across $\qty{1}{cm}$.

Across a glass $\qty{6.5}{cm}$ wide, that is $A = 35$, and no blue light comes through at all. The camera gives readings from about 255 down to a few counts, so it needs $A$ below about 1.5. One teaspoon, $\qty{5}{mL}$, of the orange oil stirred into $\qty{250}{mL}$ of clean oil dilutes it 51 times, to $A \approx 0.7$. If less of the pigment goes into the oil, the band is weaker, and a second teaspoon helps. The second teaspoon also tests the law of Beer and Lambert. It doubles the pigment but also adds oil, $\qty{10}{mL}$ in $\qty{260}{mL}$ against $\qty{5}{mL}$ in $\qty{255}{mL}$. So $A$ should grow by $2 \times 255/260 = 1.96$, a little less than 2.

## The lab

::: lab lab:sch-carrot-colour (The colour of carrots) {kind=home kit=phone}
*Goal.* Measure the absorption band of carrot pigment in oil. Find its peak, test the law of Beer and Lambert with a second teaspoon, and find the length of the box that the peak asks for.

*Kit.* The phone spectrometer of @lab:cri-phone-spectrometer with its calibration. Half a carrot, a grater, a jam jar with a lid, and a bowl of hot tap water. A pale cooking oil such as sunflower oil, about $\qty{400}{mL}$. A coffee filter, a teaspoon, and a clear glass with straight sides, about $\qty{6.5}{cm}$ wide. A sheet of white paper and daylight from a window, or the filament lamp of Chapter 3.

*Set-up.* @fig:sch-lab-setup shows the set-up.

1. Grate $\qty{50}{g}$ of carrot into the jar and pour $\qty{100}{mL}$ of oil over it. Close the jar and stand it in the bowl of hot tap water for 30 minutes. Shake it every 5 minutes. The pigment dissolves in oil, not in water.
2. Pour the oil through the coffee filter. It comes out dark orange.
3. Fill the clean glass with $\qty{250}{mL}$ of clean oil. Stand it between the white paper, lit by the window, and the slit of the spectrometer, so that the slit sees the paper through the middle of the glass. Tape the phone and the glass so that neither can move.

::: figure fig:sch-lab-setup {fig=q1-13-lab-setup width=1 alt="A drawing seen from the side. On the left a sheet of white paper stands upright, lit by rays from a window further left. In the middle a glass of oil stands on the table. On the right the box of the spectrometer points its slit at the glass. A dashed line runs from the paper through the middle of the glass to the slit. Above, a small inset shows a jar with grated carrot in oil standing in a bowl of water."}
The set-up. Light from white paper passes through the middle of the glass, a path of $\qty{6.5}{cm}$, into the slit. The inset shows the jar of grated carrot in oil in a bowl of hot tap water.
:::

*Steps.*

1. In the camera app, turn off the flash and the high dynamic range mode. With clean oil in the glass and the paper lit, lock the focus and the exposure, as in @lab:cri-phone-spectrometer, and keep them for all four photos. Take a photo. This is the row $I_0$. Take the four photos of these steps within a few minutes, since daylight changes.
2. Stir one teaspoon of the orange oil into the glass, wait until it is even, and take a second photo, the row $I_1$.
3. Stir in a second teaspoon and take a third photo, the row $I_2$.
4. Cover the slit and take a dark photo. Subtract its row from the three rows. Read the three brightnesses every $\qty{10}{nm}$ from $\qty{410}{nm}$ to $\qty{520}{nm}$ with the calibration of Chapter 1.

*Analysis.*

1. Find $A_1 = \log_{10}(I_0/I_1)$ and $A_2 = \log_{10}(I_0/I_2)$ at each wavelength, @eq:sch-absorbance. A reading error of $\sigma$ counts gives $\sigma_A = (\sigma/\ln 10)\sqrt{1/I_0^2 + 1/I^2}$.
2. Find the peak. Take the highest reading of $A_1$ and its two neighbours, put a parabola through the three points, and find its top. Its uncertainty follows from the three values of $\sigma_A$.
3. Find $A_2/A_1$ at each wavelength from 420 to $\qty{490}{nm}$, and their mean with its standard error.
4. By @eq:sch-dye with $N = 22$, find the length $L = \sqrt{\lambda_\mathrm{peak}h(N + 1)/(8m_\mathrm{e}c)}$ of the box. Compare it with Kuhn's box for β-carotene, $\qty{3.23}{nm}$ (@sec:sch-nature).

*A sample record.* The readings in the table are simulated, not measured. The band is a model of the band of β-carotene in hexane, with its peaks at $\qty{450}{nm}$ and $\qty{477}{nm}$ [@britton2004], moved about $\qty{4}{nm}$ to the red. Bands of carotenes move to the red in liquids that bend light more strongly than hexane, as oil does. The model has the peak absorbance 0.55 for one teaspoon, and the light of the paper is drawn with the response of the camera. A reading error of 1 count was added at random. Take your own photos and use your own numbers.

| $\lambda$ (nm) | $I_0$ | $I_1$ | $I_2$ |
| --- | --- | --- | --- |
| 410 | 45 | 29 | 17 |
| 420 | 108 | 50 | 25 |
| 430 | 163 | 63 | 26 |
| 440 | 185 | 66 | 24 |
| 450 | 191 | 57 | 18 |
| 460 | 196 | 58 | 17 |
| 470 | 197 | 72 | 28 |
| 480 | 199 | 68 | 23 |
| 490 | 201 | 93 | 43 |
| 500 | 204 | 159 | 126 |
| 510 | 203 | 197 | 191 |
| 520 | 205 | 206 | 205 |

: The simulated sample record: the brightness in counts, after the dark row is subtracted, through clean oil ($I_0$), with one teaspoon of carrot oil ($I_1$) and with two ($I_2$). {#tbl:sch-lab-record}

*Results.* @fig:sch-lab-spectra shows the three rows and the absorbance. $A_1$ is highest at $\qty{460}{nm}$, 0.529, with 0.525 at $\qty{450}{nm}$ and 0.437 at $\qty{470}{nm}$. Each has $\sigma_A$ near 0.007. The parabola through the three points has its top at $\lambda_\mathrm{peak} = \qty{455.4(11)}{nm}$. The ratio $A_2/A_1$ lies between 1.90 and 2.01 at the eight wavelengths, with the mean $1.965 \pm 0.014$, where 0.014 is the standard error. This agrees with the factor 1.96 of the law of Beer and Lambert for twice the pigment in $\qty{260}{mL}$ of oil. It lies 2.4 standard errors below 2. The box that the peak asks for is $L = \qty{1.782(2)}{nm}$, 55 percent of Kuhn's box of $\qty{3.23}{nm}$. The box fails for carrots, as Section 6 found.

::: figure fig:sch-lab-spectra {fig=q1-13-lab-spectra width=1 alt="Two graphs against the wavelength from 400 to 530 nanometres. Graph a: the brightness in counts from 0 to 220. The curve for clean oil rises steeply from 45 at 410 nanometres and is nearly flat near 200 above 440. The curves for one and two teaspoons dip deeply between 420 and 500 nanometres, to about 57 and 17, and rejoin the first above 510. Graph b: the absorbance from 0 to 1.2. Two rows of dots rise from 410 nanometres, peak near 455, dip a little at 470, rise again at 480 and fall to zero at 510. The upper row is nearly twice the lower. A small parabola through the three highest dots of the lower row has its top marked with a short vertical line at 455.4 nanometres."}
The simulated sample record, from a model, not a measurement. (a) The brightness through clean oil and with one and two teaspoons of carrot oil, @tbl:sch-lab-record. (b) The absorbance $A_1$ and $A_2$ from @eq:sch-absorbance, with the parabola through the top three points of $A_1$ and its top at $\qty{455.4}{nm}$.
:::

*Doubts.* The band has two peaks, near $\qty{455}{nm}$ and $\qty{480}{nm}$, and the readings every $\qty{10}{nm}$ only hint at the second by the dip at $\qty{470}{nm}$. The peaks are about $\qty{0.15}{eV}$ apart. The jump of an electron can leave the chain vibrating, and the vibration has steps, like the oscillator of Section 7. A parabola through three points is only a rough shape for the top of such a band, and it can miss the peak by a nanometre or two. The calibration of Chapter 1 adds less than this. With two teaspoons, $I_2$ falls to 17 counts at the peak, where a wrong dark row matters most. Oil from old carrots is paler. A cloudy oil scatters light and adds to $A$ at every wavelength, so filter it well. An ordinary phone photo does not store numbers in proportion to the light. Its tone curve brightens the dark parts, roughly as the power $1/2.2$ of the light. Then every $A$ comes out too small, by nearly the same factor at all wavelengths. On the sample record a pure power $1/2.2$ gives $A_1 = 0.240$ at $\qty{460}{nm}$ in place of 0.529, and leaves the peak and $A_2/A_1$ unchanged. The standard curve sRGB, straight near black, moves the peak by $\qty{0.04}{nm}$ but raises the mean ratio from 1.965 to 2.008. That is as large as the effect of the dilution. So use a raw or linear mode if the app has one.

*Your record.* Make the same tables with your own readings. Find your peak, your ratio $A_2/A_1$ and your box. Try tomato purée in oil. Lycopene, the red pigment of tomatoes, has 11 double bonds in a row, like β-carotene. In β-carotene two of them lie in the rings at the ends, which are twisted out of the plane of the chain. In lycopene all 11 lie in one open chain. Predict whether its band lies to the red or to the blue of the band of carrots, and measure it.

::: safety
Use hot tap water, not water from a kettle, and do not heat the oil on a stove. Hot oil burns the skin and can catch fire. Grate the carrot slowly, and stop well before your fingers reach the blades. Oil stains clothes and makes a table slippery, so work on a tray and wipe up spills at once. Never look at the Sun through the box or without it. The oil stays fit for cooking.
:::
:::

You have measured the colour of carrots and found that a box with free electrons cannot explain it. The box needs to be about half as long as the chain. Kuhn's wavy potential of Section 6 fixes this, and quantum chemistry, in C1, computes the band from the full molecule.
