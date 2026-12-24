---
title: "Lab: the temperature of the universe"
---

@sec:bbg-cmb showed the FIRAS spectrum and quoted its temperature. A number quoted from a paper is worth less than one found from the data. So this lab fits a Planck curve to the 43 points of FIRAS. It finds the temperature of the universe and its uncertainty, and then asks how well the curve fits.

## The record

The final FIRAS spectrum is Table 4 of Fixsen and his colleagues [@fixsen1996], as NASA LAMBDA publishes it. The book keeps a copy in `data/A1/cobe-firas/`, in the file `extract/firas-monopole.csv`. Each line holds the wavenumber $1/\lambda$ in $\mathrm{cm^{-1}}$, the measured intensity in megajanskys per steradian, and its 1-sigma uncertainty in kilojanskys per steradian. One jansky is $\qty{1e-26}{W/(m^2 Hz)}$, so the intensity is a power for each square metre, each hertz and each steradian of sky. Two more columns give the residual from a curve at $\qty{2.725}{K}$ and the model of the dust of the galaxy that was taken away.

Six lines of the table:

| $1/\lambda$ ($\mathrm{cm^{-1}}$) | Frequency (GHz) | $I$ (MJy/sr) | $\sigma$ (kJy/sr) |
| --- | --- | --- | --- |
| 2.27 | 68.1 | 200.723 | 14 |
| 5.45 | 163.4 | 383.478 | 18 |
| 8.62 | 258.4 | 271.432 | 11 |
| 11.34 | 340.0 | 145.750 | 22 |
| 15.43 | 462.6 | 42.267 | 19 |
| 21.33 | 639.5 | 4.523 | 282 |

The uncertainties are tiny. At the peak, near $\qty{5.45}{cm^{-1}}$, the point is good to 18 parts in 383 000, or one part in 21 000. Only the last few points, where the signal is weak and the dust of the galaxy is strong, carry larger errors.

## The curve and the fit

FIRAS counts the intensity for each unit of frequency, so the lab needs the Planck curve in that form. Multiply the wavenumber by $c$ to get the frequency, $\nu = c/\lambda$, so that $\qty{1}{cm^{-1}}$ is $\qty{29.98}{GHz}$. A black body at the temperature $T$ gives
$$ I_\nu = \frac{2 h \nu^3}{c^2} \, \frac{1}{e^{h\nu/k_\mathrm{B} T} - 1} , $$ {#eq:bbg-planck-nu}
in $\mathrm{W/(m^2\,Hz)}$ for each steradian. This is the curve of @eq:spc-planck, rewritten for a band of fixed width in frequency.

How do we judge a curve against points that each have their own uncertainty? A point with a small error should count for more than a point with a large one. For each point, take the gap between the data and the curve, measured in units of that point's uncertainty, and add up the squares:
$$ \chi^2(T) = \sum_{i=1}^{43} \left( \frac{I_i - I_\nu(\nu_i, T)}{\sigma_i} \right)^2 . $$ {#eq:bbg-chi2}
The best temperature is the one that makes $\chi^2$ smallest. If the errors are right and the curve fits, each term is about 1 on average. Then $\chi^2$ comes out near the number of points less the number of fitted values. Near its lowest point $\chi^2$ is a parabola in $T$. The temperatures where it has risen by 1 above its lowest value mark the 1-sigma uncertainty of $T$.

## The lab

::: lab lab:bbg-cmb-temperature (The temperature of the cosmic microwave background) {kind=data data=cobe-firas}
*Goal.* Find the temperature of the cosmic microwave background, with its uncertainty, from the 43 points of FIRAS. Then judge the fit from the residuals.

*Kit.* A computer with a spreadsheet or Python.

*Data.* The 43 points of `data/A1/cobe-firas/extract/firas-monopole.csv` [@fixsen1996], from $\qty{2.27}{cm^{-1}}$ to $\qty{21.33}{cm^{-1}}$, with the intensity in MJy/sr and its uncertainty in kJy/sr.

*Analysis.*

1. Turn each wavenumber into a frequency in hertz, and each uncertainty into MJy/sr, by dividing by 1000. Plot the intensity against the frequency.
2. Write @eq:bbg-planck-nu as a formula in the spreadsheet or program, with the result in MJy/sr. One MJy/sr is $\qty{1e-20}{W/(m^2 Hz)}$ for each steradian.
3. Compute $\chi^2$ of @eq:bbg-chi2 for temperatures from $\qty{2.70}{K}$ to $\qty{2.75}{K}$ in steps of $\qty{0.001}{K}$. Find the step with the smallest value.
4. Repeat near that step with a step of $\qty{1e-6}{K}$. Find the best temperature, the lowest $\chi^2$, and the two temperatures where $\chi^2$ is larger by 1.
5. For each point, compute the residual $(I_i - I_\nu)/\sigma_i$ at the best temperature, and plot it against the frequency. Count the points beyond 1 and beyond 2.

*Results.* @fig:bbg-lab-fit shows the points and the curve at the best temperature, $T = \qty{2.725015}{K}$. On the scale of the figure the curve passes through the middle of every dot. @fig:bbg-lab-chi2 shows the parabola of $\chi^2$, with its lowest value of 45.1. It rises by 1 at $\qty{2.725008}{K}$ and at $\qty{2.725023}{K}$, so the fit gives
$$ T = \qty{2.725015}{K} \pm \qty{0.000008}{K} . $$
With 43 points and one fitted value there are 42 degrees of freedom, and 45.1 is close to 42. The curve fits as well as the errors allow.

@fig:bbg-lab-residuals shows the residuals in units of the error. They scatter around zero with no trend. Twelve of the 43 lie beyond one sigma, where about 14 are expected, and three lie beyond two sigma, where about 2 are expected. The spectrum of the universe is a black body to within its errors.

::: figure fig:bbg-lab-fit {fig=a1-12-lab-fit width=1 interactive=bbg-firas-fit}
The 43 points of FIRAS [@fixsen1996] and the Planck curve that fits them best, at $\qty{2.725015}{K}$. The error bars are drawn 100 times longer than they are; at their true length they would be hidden by the dots. In the moving version you set the temperature and watch the curve slide over the points and $\chi^2$ change.
:::

::: figure fig:bbg-lab-residuals {fig=a1-12-lab-residuals width=1}
The residuals of the fit, data less curve, in units of each point's uncertainty, against the frequency. The dashed lines mark one and two sigma. Twelve points lie beyond one sigma and three beyond two, close to what chance gives.
:::

::: figure fig:bbg-lab-chi2 {fig=a1-12-lab-chi2 width=0.8}
$\chi^2$ against the temperature near its lowest value of 45.1, for 42 degrees of freedom. Where it has risen by 1, at $\qty{2.725008}{K}$ and $\qty{2.725023}{K}$, it marks the 1-sigma uncertainty of $\qty{0.000008}{K}$.
:::

*What the method cannot do.* The uncertainty of 8 microkelvins is the scatter of the points only. FIRAS compared the sky with a black body inside the instrument, so every point depends on the thermometer of that body. Its calibration is good to about 1 millikelvin, and that error moves all the points together, so no fit can reduce it. The data were also published as a curve at $\qty{2.725}{K}$ plus a residual, so the fit finds that value again to within its scatter. The best value today, $\qty{2.72548}{K} \pm \qty{0.00057}{K}$, combines FIRAS with other instruments [@fixsen2009].
:::

The fit also tests the hot past. A universe heated in steps, or with warm dust mixed into its light, would bend the residuals into a wave across the frequencies. Fixsen and his colleagues found no such wave. Any energy added after the first few months is less than about one part in 10 000 of the energy of the background [@fixsen1996].
