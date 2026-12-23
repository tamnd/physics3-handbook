---
title: Problems
---

Give each answer with the number of significant figures of the data. Take $\sigma = \const{sigma}$, $b = \const{b}$ and $c_2 = hc/k_\mathrm{B} = \qty{1.4388e-2}{m K}$. The data of Rubens and Kurlbaum are in `data/Q1/rubens-kurlbaum1901/`, and the spectrum of the Sun is in `data/Q1/solar-am0/`. The spectrum of FIRAS is in `data/Q1/cobe-firas/`, and Weber's diamond is in `data/Q1/weber1875-diamond/`. The table of tungsten of Forsythe and Worthing is in `data/Q1/forsythe-worthing1925/`.

## Black bodies and cavities

::: exercise exr:bbr-metal-cavity (A cavity of bright metal) {level=1 kind=computation}
The walls of a cavity are of bright metal with the absorptance $\alpha = 0.10$ and reflect the light in all directions. Find the absorptance of a hole that takes up the part $f = 0.010$ of the inside surface, and of a hole with $f = 0.0010$.
:::

::: exercise exr:bbr-exitance (The factor pi) {level=2 kind=derivation}
A flat black surface has the radiance $B_\nu$, the same in all directions. With $\mathrm{d}\Omega = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$, integrate $B_\nu\cos\theta$ over the half space above the surface, $0 \le \theta \le \pi/2$ and $0 \le \phi < 2\pi$, and show that the exitance is $\pi B_\nu$. Why is it not $2\pi B_\nu$, the solid angle of the half space times $B_\nu$?
:::

::: exercise exr:bbr-firas-per-length (The peak of FIRAS per unit wavelength) {level=2 kind=computation}
The FIRAS point at the wave number $\qty{5.45}{cm^-1}$ has the radiance $B_\nu = \qty{3.83478e-18}{W m^-2 sr^-1 Hz^-1}$ (the file gives it as 383.478 MJy/sr). Find the frequency, the wavelength and the radiance per unit wavelength $B_\lambda$ at this point, in $\unit{W m^-2 sr^-1 m^-1}$.
:::

::: exercise exr:bbr-hot-glass (Hot glass) {level=2 kind=context}
A glass blower heats clear glass to $\qty{1300}{K}$, and a piece of iron lies in the same flame at the same temperature. The iron glows bright orange, and the glass glows much less. Use Kirchhoff's law to explain this. In which band of wavelengths does the glass send out about as much as the iron?
:::

## The laws of Stefan and Wien

::: exercise exr:bbr-tyndall (Tyndall's wire) {level=1 kind=computation}
Tyndall's platinum wire sent out 11.7 times more radiation at $\qty{1200}{°C}$ than at $\qty{525}{°C}$. (a) What ratio does the law $\sigma T^4$ give? (b) What ratio would a law in $T^3$ give, and a law in the temperature in degrees Celsius to the fourth power? Which of the three fits?
:::

::: exercise exr:bbr-filament (A lamp filament) {level=1 kind=computation}
The filament of a lamp has the area $\qty{5.0e-5}{m^2}$, the temperature $\qty{2800}{K}$ and the emissivity 0.33. Find the power that it sends out and the wavelength of the peak of $B_\lambda$ of a black body at the same temperature.
:::

::: exercise exr:bbr-earth (The temperature of the Earth) {level=2 kind=computation}
The Earth takes in sunlight on its cross section $\pi R^2$ and sends out heat radiation from its whole surface $4\pi R^2$. It reflects the part 0.30 of the sunlight, and sends out as a black body in the infrared. (a) With $S = \qty{1361}{W/m^2}$, find the temperature at which the Earth sends out as much as it absorbs. (b) The mean temperature of the surface is about $\qty{288}{K}$. Name the effect that this simple model leaves out.
:::

::: exercise exr:bbr-stars (The peaks of two stars) {level=1 kind=computation}
Take two stars as black bodies at $\qty{10000}{K}$ and $\qty{3500}{K}$. Find $\lambda_\mathrm{max}$ of each, and say in which band of light each peak lies. Which star sends out more power per unit area, and by what factor?
:::

::: exercise exr:bbr-skin-peaks (Two peaks of the skin) {level=2 kind=computation}
For the skin at $\qty{307}{K}$, taken as a black body, find $\lambda_\mathrm{max}$ of $B_\lambda$ and the frequency $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times T$ of the peak of $B_\nu$. Also find the wavelength of light of the frequency $\nu_\mathrm{max}$. A camera for heat works from $\qty{8}{\micro m}$ to $\qty{14}{\micro m}$. Are both peaks inside its band?
:::

::: exercise exr:bbr-solar-fractions (Where the power of the Sun is) {level=3 kind=data}
Use the file `solar-am0/extract/e490.csv`. (a) Integrate the irradiance with the trapezoid rule and get the total. (b) Find the part of the total below $\qty{0.4}{\micro m}$, from $\qty{0.4}{\micro m}$ to $\qty{0.7}{\micro m}$, and above $\qty{0.7}{\micro m}$. (c) Compare with a black body at $\qty{5772}{K}$, which has 12.2 percent, 36.6 percent and 51.2 percent in the same bands.
:::

## Counting modes again

::: exercise exr:bbr-rj-divergence (The classical law per unit wavelength) {level=2 kind=derivation}
(a) Start from $B_\nu = 2\nu^2k_\mathrm{B}T/c^2$ and use @eq:bbr-jacobian to get @eq:bbr-rj-lambda. (b) Integrate $B_\lambda$ from $\lambda_0$ to infinity, and show that the result grows without limit as $\lambda_0 \to 0$. (c) Show that Wien's law @eq:bbr-wien-law has its peak at $\lambda T = c_2/5$, and compute this product with today's $c_2$.
:::

::: exercise exr:bbr-wien-limit (The ceiling of Wien's law) {level=2 kind=computation}
(a) For the residual rays of rock salt, $\theta = c_2/\lambda = \qty{281.0}{K}$. Find the limit of @eq:bbr-isochromat for Wien's law as $T \to \infty$. (b) Why does the measured 196.8 at $\qty{1773}{K}$ rule out Wien's law at this wavelength, with no need to know the error of the reading?
:::

::: exercise exr:bbr-fluorspar (The residual rays of fluorspar) {level=2 kind=data}
Use `rubens-kurlbaum1901/extract/fluorspar.csv`. (a) Show that on the scale of @eq:bbr-isochromat the Rayleigh-Jeans law gives the same values at every wavelength. (b) Compare these values with the readings for fluorspar at $\qty{1523}{K}$, $\qty{1773}{K}$ and $\qty{85}{K}$. (c) The rays of fluorspar have shorter wavelengths than those of rock salt. Do the readings at $\qty{85}{K}$ fit the idea that the Rayleigh-Jeans law fails when $x = c_2/(\lambda T)$ is large?
:::

::: exercise exr:bbr-rubens-line (A straight line through the hot readings) {level=3 kind=data}
Use `rubens-kurlbaum1901/extract/rocksalt.csv`. (a) Fit a straight line by least squares to the six readings from $\qty{523}{K}$ to $\qty{1773}{K}$, with equal weights. Give the slope, the temperature at which the line gives 0, and the largest residual. (b) Compare the slope with the slope $132/(\qty{980}{K})$ of the Rayleigh-Jeans law. (c) The line gives 0 at a temperature a few kelvin below $\qty{293}{K}$. By how much does a shift of the zero to $\qty{293}{K}$, with the same slope, change the line? Compare this with the residuals.
:::

## Planck's quanta

::: exercise exr:bbr-mean-energy-values (The mean energy at three sizes of step) {level=1 kind=computation}
Find the mean energy @eq:bbr-mean-energy of an oscillator, in units of $k_\mathrm{B}T$, for $y = h\nu/(k_\mathrm{B}T) = 0.1$, 1 and 10. Compare each value with the classical value.
:::

::: exercise exr:bbr-planck-limits (How fast the classical limit comes) {level=2 kind=derivation}
(a) Show that @eq:bbr-planck-lambda divided by @eq:bbr-rj-lambda is $x/(e^{x} - 1)$ with $x = c_2/(\lambda T)$, and that $x/(e^{x} - 1) = 1 - x/2 + x^2/12 + \ldots$ for small $x$. (b) Find the value of $x$ at which the Rayleigh-Jeans law is 10 percent too high, and the product $\lambda T$ there. (c) Compare the three terms of the series in (a) at $x = 0.19$ with the exact value.
:::

::: exercise exr:bbr-planck-constants (Planck's calculation with today's numbers) {level=2 kind=computation}
Do the calculation of @ex:bbr-planck-numbers with $b = \const{b}$, $\sigma = \const{sigma}$ and the root $4.9651142$ of @eq:bbr-root-five. Use @eq:bbr-sigma in place of the constant $a$. Give $h/k_\mathrm{B}$, $k_\mathrm{B}$ and $h$ to six digits, and explain why you get the exact values of $h$ and $k_\mathrm{B}$ back.
:::

::: exercise exr:bbr-rk-planck (Planck's law against the readings of rock salt) {level=3 kind=data}
Use `rubens-kurlbaum1901/extract/rocksalt.csv` and $\theta = c_2/\lambda = \qty{281.0}{K}$. (a) Compute Planck's law on the scale of @eq:bbr-isochromat at the nine temperatures of the readings, and the residuals, reading minus law. Do the same for the Rayleigh-Jeans line. (b) Give the root mean square of the nine residuals of each law. (c) Which reading tells the two laws apart, and by how much does each law miss it?
:::

## Stefan's constant from Planck's law

::: exercise exr:bbr-band-fraction (The part of the power below a wavelength) {level=2 kind=derivation}
(a) Show that the part of the exitance of a black body at the wavelengths below $\lambda$ is $F(x_0) = (15/\pi^4)\int_{x_0}^{\infty}x^3\,\mathrm{d}x/(e^{x} - 1)$ with $x_0 = c_2/(\lambda T)$. (b) Expand $1/(e^{x} - 1)$ as in @der:bbr-zeta-four, and show that $F(x_0) = (15/\pi^4)\sum_{n=1}^{\infty}e^{-nx_0}(x_0^3/n + 3x_0^2/n^2 + 6x_0/n^3 + 6/n^4)$. (c) For a black body at $\qty{5772}{K}$, find the parts of the power below $\qty{400}{nm}$ and above $\qty{700}{nm}$. How close to the sum is the first term at $\qty{400}{nm}$?
:::

::: exercise exr:bbr-wien-iteration (A root with no derivative) {level=2 kind=computation}
Solve @eq:bbr-root-five by the iteration $x_{k+1} = 5(1 - e^{-x_k})$ from $x_0 = 5$. After how many steps are six digits correct? Show that the error becomes smaller by the factor $5e^{-x}$ at the root, about 0.035, at each step, and compare with Newton's method in @ex:bbr-newton-root.
:::

## The cosmic microwave background

::: exercise exr:bbr-penzias (The point of Penzias and Wilson) {level=1 kind=computation}
Penzias and Wilson measured $\qty{3.5}{K}$ at $\qty{4.08}{GHz}$. Take the sky as a black body at $\qty{3.5}{K}$. (a) Find the wavelength and $y = h\nu/(k_\mathrm{B}T)$ at this frequency. (b) By what factor is Planck's law below the Rayleigh-Jeans law there? (c) Find the frequency of the peak of $B_\nu$. Why could their one point not show that the radiation has the spectrum of a black body?
:::

::: exercise exr:bbr-firas-three (Three points near the peak) {level=2 kind=data}
Use the three points of `cobe-firas/extract/firas-monopole.csv` at $\qty{4.99}{cm^-1}$, $\qty{5.45}{cm^-1}$ and $\qty{5.90}{cm^-1}$. (a) Fit $T$ with @eq:bbr-fit-t from $T_0 = \qty{2.725}{K}$, and give $\sigma_T$ and $\chi^2$. (b) The 43 points give $\sigma_T = \qty{7.578e-6}{K}$. If all the points had the same weight, three points would give a $\sigma_T$ larger by $\sqrt{43/3} = 3.79$. Why is the ratio smaller? (c) Is the $\chi^2$ of the three points reasonable?
:::

::: exercise exr:bbr-firas-chi2 (What chi squared shows and what it does not show) {level=3 kind=data}
(a) Use the linear model of @lab:bbr-firas-fit to show that $\chi^2(T) = \chi^2_\mathrm{min} + ((T - T_\mathrm{best})/\sigma_T)^2$ near the minimum. Check it at $T = \qty{2.725}{K}$, with $T_\mathrm{best} - \qty{2.725}{K} = \qty{15.33}{\micro K}$, $\sigma_T = \qty{7.578}{\micro K}$, $\chi^2_\mathrm{min} = 45.10$ and $\chi^2(\qty{2.725}{K}) = 49.19$. (b) If every $\sigma_i$ were twice as large, what would $T_\mathrm{best}$, $\sigma_T$ and $\chi^2_\mathrm{min}$ be, and what would you conclude from this $\chi^2$? (c) Make the intensities again as $B_\nu(\nu_i, \qty{2.725}{K})$ with today's $h$ and $k_\mathrm{B}$, plus the residuals of the file, and fit them. Compare $T$ and $\chi^2$ with the lab, and explain why $\chi^2$ did not show the shift of $\qty{15}{\micro K}$.
:::

## Quanta in solids

::: exercise exr:bbr-einstein-limits (The two limits of Einstein's heat capacity) {level=2 kind=derivation}
(a) From the second form of @eq:bbr-einstein, show that $C_V/3R \approx 1 - y^2/12$ when $y = \Theta_\mathrm{E}/T$ is small, and $C_V/3R \approx y^2e^{-y}$ when $y$ is large. (b) Compare each approximation with the exact value at $y = 1$ and at $y = 5$. (c) Find $T/\Theta_\mathrm{E}$ at which $C_V = 3R/2$.
:::

::: exercise exr:bbr-copper-theta (The Einstein temperature of copper) {level=1 kind=computation}
JANAF gives copper $C_p = \qty{16.010}{J/(mol.K)}$ at $\qty{100}{K}$ [@chase1998]. (a) Find the Einstein temperature for which @eq:bbr-einstein passes through this point, with $3R = \qty{24.943}{J/(mol.K)}$. (b) Use it to predict the heat capacity at $\qty{200}{K}$ and $\qty{300}{K}$, and compare with the values of JANAF, $\qty{22.631}{J/(mol.K)}$ and $\qty{24.462}{J/(mol.K)}$.
:::

::: exercise exr:bbr-einstein-weber (A least-squares Einstein temperature) {level=3 kind=data}
Use the twelve points of `weber1875-diamond/extract/diamond.csv`, $T$ and $C$ in J/(mol K). (a) Find the $\Theta_\mathrm{E}$ that makes the sum $S(\Theta_\mathrm{E}) = \sum_i (C_i - C_V(T_i))^2$ smallest, and the root-mean-square residual. (b) Do the fit again without the point at $\qty{879.7}{K}$. (c) Find the formal standard uncertainty of $\Theta_\mathrm{E}$ from the linear model of the fit. Why is the change of $\Theta_\mathrm{E}$ in (b), and the difference from the one-point value of @ex:bbr-diamond-theta, a better measure of the uncertainty?
:::

## Lab: the temperature of a torch filament

::: exercise exr:bbr-filament-slope (The slope of the power) {level=2 kind=data}
(a) For the six settings of the sample record of @lab:bbr-filament, fit a straight line to $\ln P$ against $\ln T$. Give the slope with its standard error. (b) Fit $\ln W'$ against $\ln T$ for the eight rows of the table of Forsythe and Worthing from $\qty{1500}{K}$ to $\qty{2200}{K}$ (`forsythe-worthing1925/extract/tungsten.csv`). Why is this slope near 5? (c) Make $R_{295}$ 1 percent larger, find the six temperatures again, and fit again. Explain why the slope does not change.
:::

::: exercise exr:bbr-filament-size (The size of a filament from two readings) {level=2 kind=computation}
At $\qty{2200}{K}$ a filament has the resistance $R_\mathrm{f} = 8.34\ \Omega$ and sends out $\qty{0.750}{W}$ as radiation. The table of Forsythe and Worthing gives $R' = 84.40 \times 10^{-6}\ \Omega$ and $W' = \qty{119.5}{W}$ at $\qty{2200}{K}$ for a wire $\qty{1}{cm}$ long and $\qty{1}{cm}$ thick. (a) Find the diameter $d$ and the length $L$ of the filament. (b) The leads take another 3 percent of the electric power. Find the current and the voltage at $\qty{2200}{K}$, and compare with the rating of the bulb, $\qty{2.5}{V}$ and $\qty{0.3}{A}$.
:::

::: exercise exr:bbr-spectrum-ratio (A temperature from two colours) {level=2 kind=computation}
A pyrometer of two colours uses only two wavelengths. Take the readings of the sample record of @lab:bbr-filament at $\qty{450}{nm}$ and $\qty{650}{nm}$ for the settings 4 and 6: $N_6/N_4 = 118/65$ and $970/983$. (a) With $T_6 = \qty{2231.5}{K}$, find $T_4$ from @eq:bbr-filament-spectra. (b) Which conditions must hold for the result to be correct, and which property of the camera do you not need to know?
:::
