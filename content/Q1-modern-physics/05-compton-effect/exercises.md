---
title: Exercises
---

Level 1 exercises use one idea of a section, and level 2 exercises join two or three. Level 3 exercises need a plan of your own. The solutions are at the end of the chapter.

## X-rays: how to make them and their spectrum

::: exercise exr:xry-dental (A dental tube) {level=1 kind=computation}
A dental X-ray tube runs at $\qty{70}{kV}$. Find the shortest wavelength of its X-rays, the largest energy of a photon, and the speed of the electrons when they reach the target.
:::

::: exercise exr:xry-kramers-change (From frequency to wavelength) {level=2 kind=derivation}
In Kramers' model the intensity per unit frequency is $I_\nu = KZ(\nu_\mathrm{max} - \nu)$ for $\nu < \nu_\mathrm{max}$, with a constant $K$. (a) Use $I_\lambda\,|\mathrm{d}\lambda| = I_\nu\,|\mathrm{d}\nu|$ to get @eq:xry-kramers. (b) Show that $I_\lambda$ has its largest value at $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. (c) Integrate $I_\nu$ over all frequencies, and show that the power in X-rays grows as $ZV^2$. The power of the beam of electrons is $IV$ for a current $I$. How does the efficiency of the tube depend on $V$ and $Z$?
:::

::: exercise exr:xry-duane-hunt-fit (Duane and Hunt's points again) {level=3 kind=data}
Use the file `duane-hunt1915/extract/duane-hunt.csv`, with the spacing $d = \qty{304}{pm}$ of calcite and $\lambda_0 = 2d\sin\theta$. (a) Compute the six $\lambda_0$ with the printed angles, and again with 2.5 minutes of arc added to each angle. (b) For both sets, fit $\lambda_0$ against $1/V_0$ with a line through the origin, and find $h$ with its standard error. (c) Fit a line with a free intercept to the corrected set. Give $h$ and the intercept with their standard errors. (d) Which of the fits agree with the exact $h$? What does this say about the error of 1.6 percent in @sec:xry-xrays?
:::

## Bragg's law

::: exercise exr:xry-kcl (Potassium chloride) {level=1 kind=computation}
Potassium chloride has the structure of rock salt, the density $\qty{1.984}{g/cm^3}$ and the molar mass $\qty{74.55}{g/mol}$. Find the side $a$ of its cubic cell and the spacing $d$ of the planes parallel to a face. Then find the glancing angle of the first-order reflection of copper K-alpha, $\qty{154.2}{pm}$.
:::

::: exercise exr:xry-separate (Separate the two K-alpha lines) {level=2 kind=computation}
A spectrometer with a crystal of rock salt, $d = \qty{281.94}{pm}$, separates two lines when their glancing angles differ by at least $\qty{0.25}{°}$. In which orders does it separate K-alpha 1 of molybdenum, $\qty{70.93}{pm}$, from K-alpha 2, $\qty{71.36}{pm}$? What is the highest order of each line?
:::

::: exercise exr:xry-three-rays (The three rays of the Braggs) {level=2 kind=data}
The peaks A, B and C of the Braggs were at the chamber settings $2\theta = \qty{27.3}{°}$, $\qty{23.1}{°}$ and $\qty{19.9}{°}$ on rock salt [@bragg1913]. (a) Find their wavelengths with $d = \qty{281.94}{pm}$, and the energies of their photons. (b) The Braggs noted that the reciprocals of the sines of the angles are nearly in an arithmetic series, so the energies are too. Test this. (c) The NIST database gives L-alpha 1 of platinum at $\qty{9442.39}{eV}$. Which peak is it, and by how much does the measured angle differ from the angle that this line gives?
:::

## Moseley's law

::: exercise exr:xry-hafnium (The lines of hafnium) {level=1 kind=computation}
Use @eq:xry-moseley to predict the energy and the wavelength of the K-alpha line of hafnium, $Z = 72$. The NIST database gives the mean of K-alpha 1 and K-alpha 2, with the weights 2 and 1, at $\qty{55.40}{keV}$. By what percent is the law off?
:::

::: exercise exr:xry-screening (How much screening?) {level=2 kind=computation}
Write the K-alpha energy as $E = \frac{3}{4}h\nu_\mathrm{R}(Z - b)^2$ with $\frac{3}{4}h\nu_\mathrm{R} = \qty{10.2043}{eV}$, and find $b$ for iron ($Z = 26$, $E = \qty{6399.7}{eV}$), copper ($Z = 29$, $E = \qty{8041.2}{eV}$) and molybdenum ($Z = 42$, $E = \qty{17444.3}{eV}$). Does the screening of one charge hold for all three? What else could change the energy at large $Z$?
:::

::: exercise exr:xry-moseley-l (Moseley's L line) {level=3 kind=data}
Use the file `moseley1914/extract/l-series.csv`. (a) Compute $\sqrt{\nu}$ of the L-alpha line for the 24 elements, and fit a line $\sqrt{\nu} = a + bZ$. (b) Find $Z_0 = -a/b$ with its standard error, with and without the covariance of $a$ and $b$. (c) Compare $b$ with $\sqrt{\frac{5}{36}\nu_\mathrm{R}}$ and $Z_0$ with Moseley's 7.4. (d) Look at the residuals. Is the line a good model of these points?
:::
