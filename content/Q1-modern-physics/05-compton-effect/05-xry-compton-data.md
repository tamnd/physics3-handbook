---
title: "Compton's data and single events"
---

A formula with no free constant is easy to test and easy to break. @eq:xry-compton fixes the slope of the shift against $1 - \cos\theta$ at $h/(m_\mathrm{e}c)$, with nothing to adjust. This section reads the shifts from Compton's own figure and fits that slope. Then it turns to the experiments of 1925, which showed that each single collision conserves energy and momentum, not only the average of many.

## Compton's spectra

Compton had to measure a weak ray with a spectrometer of high resolution. A finer resolution means narrower slits, and narrower slits let through even less of a ray that was already weak. He solved it with a tube of his own design.

::: experiment xp:xry-compton1923 (The spectrum of scattered X-rays, 1923)
Arthur Compton put the water-cooled molybdenum target of a narrow tube about $\qty{2}{cm}$ from a block of graphite [@compton1923]. At $\qty{1.5}{kW}$ the rays on the graphite were 125 times as intense as with a standard Coolidge tube. The scattered rays passed two slits about $\qty{18}{cm}$ apart and $\qty{0.01}{cm}$ wide. A calcite crystal reflected them in the first order into an ionization chamber. His Fig. 4 shows the K-alpha line of the tube and the rays scattered at $45°$, $90°$ and $135°$. Even with this tube the scattered rays were about $25\,000$ times weaker than the primary beam. Compton drew a line P through the primary peak and a line T where his formula puts the shifted peak. Within less than 1 minute of arc, or about $\qty{0.1}{pm}$, the unshifted peaks fall on P and the shifted peaks on T. The extract of the figure is the data set `data/Q1/compton1923`.
:::

He did not print a table, because the agreement with the lines P and T was the point of the figure. To fit the shift you need numbers, and the next part reads them from the figure.

## The fit

The spectrometer measures angles, not wavelengths. Bragg's law turns them into wavelengths, and a ratio of two angles needs no spacing of the crystal at all.

::: lab lab:xry-compton-fit (Find the Compton wavelength from Compton's spectra) {kind=data data=compton1923}
*Goal.* Compton's spectra should give the slope $h/(m_\mathrm{e}c)$ of @eq:xry-compton. Find the shift at each angle from his figure, fit a line through the origin, and compare its slope with $\lambda_\mathrm{C}$.

*Data.* The file `data/Q1/compton1923/extract/compton-fig4.csv` gives the tops of the peaks, read by eye from Fig. 4 of the paper [@compton1923]. Each reading is in minutes of arc after $6°30'$ on the scale of the calcite crystal. A top can be read to about 0.3 minute of arc.

| Scattering angle $\theta$ | $45°$ | $90°$ | $135°$ |
| --- | --- | --- | --- |
| Unshifted peak (minutes of arc) | 12.0 | 12.2 | 11.8 |
| Shifted peak (minutes of arc) | 15.1 | 25.9 | 35.4 |

*Analysis.*

1. Let the unshifted peak be at the glancing angle $\theta_\mathrm{B}$ and the shifted peak at $\theta_\mathrm{B}'$. Bragg's law with the same spacing and the order 1 gives
$$
\lambda' = \lambda\,\frac{\sin\theta_\mathrm{B}'}{\sin\theta_\mathrm{B}}.
$$ {#eq:xry-ratio}
Take $\lambda = \qty{71.07}{pm}$, the mean K-alpha line of molybdenum from @sec:xry-xrays. The spacing of calcite drops out, and so does its error.
2. Find $\Delta\lambda = \lambda' - \lambda$ and $x = 1 - \cos\theta$ at each angle.
3. Fit $\Delta\lambda = \lambda_\mathrm{C}x$, a line through the origin, by least squares (math3:P2, Chapter 10). The slope is $\sum x_i\Delta\lambda_i / \sum x_i^2$, and here $\sum x_i^2 = 4$ exactly. Its standard error is $s/\sqrt{\sum x_i^2}$, where $s^2$ is the sum of the squared residuals divided by $N - 1 = 2$.
4. Find the mass of the electron from $m_\mathrm{e} = h/(\lambda_\mathrm{C}c)$.

*Results.* The shifts are $\qty{0.546}{pm}$, $\qty{2.409}{pm}$ and $\qty{4.154}{pm}$; @eq:xry-compton gives $\qty{0.711}{pm}$, $\qty{2.426}{pm}$ and $\qty{4.142}{pm}$. The fit gives $\lambda_\mathrm{C} = \qty{2.415}{pm}$, with $s = \qty{0.117}{pm}$ and the standard error $\qty{0.058}{pm}$, @fig:xry-compton-fit. The reading error by itself gives less. A difference of two tops has the error $0.3\sqrt{2} = 0.42$ minute of arc, which is $\qty{0.075}{pm}$ at this angle, so $\qty{0.037}{pm}$ for the slope. We keep the larger error: $\lambda_\mathrm{C} = (2.415 \pm 0.058)\ \mathrm{pm}$. This is $\qty{0.011}{pm}$ below the CODATA value $\qty{2.42631}{pm}$ [@mohr2025], 0.2 standard errors. Then $m_\mathrm{e} = (9.15 \pm 0.22) \times 10^{-31}\ \mathrm{kg}$, against $\qty{9.109e-31}{kg}$. Compton himself gave $h/(mc) = \qty{2.42}{pm}$ [@compton1923].

*Doubts.* The residuals are $\qty{-0.162}{pm}$, $\qty{-0.006}{pm}$ and $\qty{0.031}{pm}$, so the point at $45°$ lies far below the line. At this angle the two peaks overlap, and each top is pulled towards the other, so the shift is read too small. The two other points by themselves give $\lambda_\mathrm{C} = \qty{2.427}{pm}$. The scale of the figure may also have an offset of its zero. Such an offset moves both tops of a panel by the same angle, so it cancels in their difference. It acts only through the factor $\cot\theta_\mathrm{B}$ that turns an angle into a wavelength. An offset of 2 minutes of arc changes every shift by about 0.5 percent. This error is the same at all three angles, so it does not shrink in the fit. For 2 minutes of arc it moves the slope by $\qty{0.012}{pm}$, far less than the scatter. The wavelength $\lambda$ is a common factor of all three shifts too. An error of $\qty{0.1}{pm}$ in it changes the slope by only 0.14 percent.
:::

::: figure fig:xry-compton-fit {fig=q1-05-compton-fit width=0.8 alt="A plot of the shift of the wavelength in picometres, from 0 to 5, against one minus the cosine of the scattering angle, from 0 to 2. Three dots with short vertical error bars are at 0.29, 1 and 1.71, at the heights 0.55, 2.41 and 4.15. A solid line from the origin, labelled fit 2.415 pm, passes close to the two upper dots, and the lowest dot lies below it. A dashed line from the origin, labelled CODATA 2.426 pm, lies almost on the solid line."}
The three shifts of Compton's spectra (@lab:xry-compton-fit) against $1 - \cos\theta$, with error bars of $\qty{0.075}{pm}$ from the reading of the figure [@compton1923]. The solid line is the fit through the origin, and the dashed line has the slope $\lambda_\mathrm{C}$ of today.
:::

## One event at a time

Compton's spectra show the average of millions of collisions. A theory could explain that average and still deny that each collision conserves energy and momentum. In 1924 Bohr, Kramers and Slater proposed such a theory to keep the waves of light. In their picture energy and momentum are conserved only on average, so a recoil electron and a scattered ray need not appear together [@bohr1924].

Bothe and Geiger tested this in 1925 with two point counters beside a scatterer, one for the recoil electrons and one for the scattered X-rays. The pulses of both were recorded side by side on a moving strip. The two counters fired together far more often than chance allows, so the electron and the photon leave in the same event [@bothe1925]. In the same year Compton and Simon photographed recoil electrons in a cloud chamber. Where the scattered photon was absorbed it freed a second electron, and that short track showed the direction of the photon. The angles of the electron and the photon agreed with one collision of one photon and one electron [@compton1925].

So the theory of Bohr, Kramers and Slater failed, and the collision of @der:xry-compton holds event by event. The light that Bragg reflects as a wave is the light that collides as a particle.

::: check chk:xry-data
1. At $90°$ the unshifted peak is at $6°42.2'$ and the shifted peak at $6°55.9'$. Use @eq:xry-ratio with $\lambda = \qty{71.07}{pm}$ to find $\lambda'$.
2. Why does an error of the spacing of calcite not change the shifts of @lab:xry-compton-fit?
3. What would the theory of Bohr, Kramers and Slater predict for the counters of Bothe and Geiger?
:::
