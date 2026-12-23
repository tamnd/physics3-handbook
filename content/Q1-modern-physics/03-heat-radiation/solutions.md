---
title: Solutions
---

## Check yourself

::: answer chk:bbr-black-body
1. The absorptance is $1 - 0.30 = 0.70$, because no light goes through. By Kirchhoff's law the emissivity at that frequency is also 0.70.
2. Light that goes into the hole meets the grey paint many times before it can find the hole again. Each time, the paint absorbs a part of it. Little of it comes out, so the absorptance of the hole is near 1 (@eq:bbr-hole).
3. $B_\nu = \lambda^2B_\lambda/c$ with $\lambda = \qty{1}{\micro m}$, which is $B_\lambda$ times $\qty{3.34e-21}{m s}$.
:::

::: answer chk:bbr-stefan-wien
1. The power grows by $2^4 = 16$. The wavelength $\lambda_\mathrm{max}$ becomes half as large.
2. $T = (M/\sigma)^{1/4} = \qty{364.4}{K}$, which is $\qty{91}{°C}$.
3. The peak of a curve depends on the variable. Per unit frequency, the same spectrum has its peak at $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times T$, which is $\qty{339.3}{THz}$ for $\qty{5772}{K}$, or light of $\qty{883}{nm}$. The factor $c/\lambda^2$ in @eq:bbr-jacobian moves the peak.
:::

::: answer chk:bbr-modes
1. By Rayleigh-Jeans the radiance grows as $T$, with no limit. By Wien it grows as $\mathrm{e}^{-c_2/(\lambda T)}$, which goes to a fixed value as $T$ grows.
2. The thermopile was at $\qty{293}{K}$, and it sent radiation back to the black body. The reading is the difference of the two radiances, which is negative when the black body is colder than the thermopile.
3. Rayleigh-Jeans fits for small $x$: within 10 percent for $x$ less than about 0.19. Wien fits for large $x$: within 10 percent for $x$ more than about 2.3.
:::

::: answer chk:bbr-planck
1. $1/(e - 1) = 0.582$.
2. For small $x = hc/(\lambda k_\mathrm{B}T)$, $e^{x} - 1 \approx x$, so $B_\lambda \approx (2hc^2/\lambda^5)(\lambda k_\mathrm{B}T/(hc)) = 2ck_\mathrm{B}T/\lambda^4$.
3. The first is the constant of Wien's displacement law of Lummer and Pringsheim, $\lambda_\mathrm{max}T = \qty{0.294}{cm K}$. The second is the constant $a$ of the energy density of the cavity, from the measurements of Kurlbaum.
:::

::: answer chk:bbr-integrals
1. By 8: $n$ grows as $T^3$ (@eq:bbr-photon-number).
2. At a fixed $T$, $B_\lambda$ is a constant times $x^5/(e^{x} - 1)$ and $B_\nu$ a constant times $x^3/(e^{x} - 1)$. The derivative of $x^m/(e^{x} - 1)$ is 0 when $m(e^{x} - 1) = xe^{x}$, or $x = m(1 - e^{-x})$, with $m = 5$ or 3.
3. $\sigma = 2\pi^5k_\mathrm{B}^4/(15h^3c^2)$. The unit is $\unit{J^4 K^-4}$ divided by $\unit{J^3 s^3}$ and by $\unit{m^2 s^-2}$, which is $\unit{J s^-1 m^-2 K^-4}$, or $\unit{W m^-2 K^-4}$.
:::

::: answer chk:bbr-cmb
1. The difference of two spectra that are nearly equal is almost free of the calibration of the detector. A measurement of only the sky would need the absolute response of the detector at each frequency, which is hard to know well.
2. The $\qty{7.6}{\micro K}$ is the statistical uncertainty of the fit on the scale of the file. The $\qty{0.57}{mK}$ includes the systematic error of the calibration of the thermometers. This error is common to all the points, so it does not show in their scatter.
3. Stretching the wavelengths and growing the volume turn a Planck spectrum at $T$ into a Planck spectrum at $T/s$ (@ex:bbr-redshift-shape). A lamp sends out its emissivity times the Planck spectrum, and the emissivity is a property of the material at each wavelength. The stretched spectrum carries the emissivity to other wavelengths, so it is not the spectrum of the same lamp at any temperature.
:::

::: answer chk:bbr-solids
1. When $k_\mathrm{B}T$ is large against the step $h\nu_\mathrm{E}$, many levels of each oscillator are filled. So the mean energy of each oscillator goes to $k_\mathrm{B}T$, as equipartition says. Then $U \to 3RT$ and $C_V \to 3R$. The value of $\Theta_\mathrm{E}$ only sets the temperature at which this happens.
2. Diamond. Its $\Theta_\mathrm{E} = \qty{1296}{K}$ puts room temperature at $T/\Theta_\mathrm{E} = 0.23$, where $C_V = 0.25 \times 3R$. Lead, with $\Theta_\mathrm{E} = \qty{50}{K}$, is at $T/\Theta_\mathrm{E} = 6$ and near $3R$. Stiff bonds and light atoms give diamond a large step $h\nu_\mathrm{E}$.
3. The formal uncertainty assumes that the residuals are random scatter about a correct curve. A pattern shows that the curve has the wrong shape, so the residuals are not independent. Then the value of $\Theta_\mathrm{E}$ depends on which points you use: $\qty{1296}{K}$ from all twelve, $\qty{1302}{K}$ without one, and $\qty{1317}{K}$ from one.
:::

## Problems

::: answer exr:bbr-metal-cavity
0.917 for $f = 0.010$ and 0.991 for $f = 0.0010$.
:::

::: solution exr:bbr-metal-cavity
In @eq:bbr-hole the absorptance of the hole is $(1 - P_\mathrm{out})$ with $P_\mathrm{out} = (1 - \alpha)f/(1 - (1 - \alpha)(1 - f))$. For $\alpha = 0.10$ and $f = 0.010$: $P_\mathrm{out} = 0.0090/0.1090 = 0.0826$, so the hole absorbs 0.917. For $f = 0.0010$: $P_\mathrm{out} = 0.00090/0.1009 = 0.0089$, and the hole absorbs 0.991. Bright metal makes a poor cavity unless the hole is small; this is why Lummer and Wien blackened the inside of their cavities.
:::

::: answer exr:bbr-exitance
$M_\nu = \pi B_\nu$.
:::

::: solution exr:bbr-exitance
From @eq:bbr-radiance the power per unit area and per unit frequency is $\int B_\nu\cos\theta\,\mathrm{d}\Omega = B_\nu\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm{d}\theta = B_\nu \times 2\pi \times \tfrac{1}{2} = \pi B_\nu$. The solid angle of the half space is $2\pi$, but the factor $\cos\theta$ makes the surface look smaller at a slant. The mean of this factor over the half space is $\tfrac{1}{2}$.
:::

::: answer exr:bbr-firas-per-length
$\nu = \qty{163.39}{GHz}$, $\lambda = \qty{1.8349}{mm}$ and $B_\lambda = \qty{3.415e-4}{W m^-2 sr^-1 m^-1}$.
:::

::: solution exr:bbr-firas-per-length
The wave number $\qty{5.45}{cm^-1}$ is $\qty{545}{m^-1}$, so $\lambda = 1/\qty{545}{m^-1} = \qty{1.8349}{mm}$ and $\nu = c/\lambda = \qty{163.39}{GHz}$. By @eq:bbr-jacobian, $B_\lambda = cB_\nu/\lambda^2 = \qty{3.415e-4}{W m^-2 sr^-1 m^-1}$, which is $\qty{3.415e-10}{W m^-2 sr^-1 \micro m^-1}$.
:::

::: answer exr:bbr-hot-glass
Clear glass absorbs little visible light, so its emissivity in the visible is small. In the infrared beyond about $\qty{5}{\micro m}$ glass absorbs strongly, and there it sends out about as much as the iron.
:::

::: solution exr:bbr-hot-glass
By Kirchhoff's law (@law:bbr-kirchhoff) a body at a temperature $T$ sends out, at each frequency, its absorptance times the radiance of a black body. Light of the visible band goes through clear glass with little loss. So the absorptance and the emissivity of the glass are small there, and the glass glows faintly. The iron absorbs most of the visible light that falls on it, and so it glows bright. In the infrared, beyond about $\qty{5}{\micro m}$, a few millimetres of glass absorb almost all the light. So the emissivity of the glass there is near 1, and it sends out as much as the iron or more. At $\qty{1300}{K}$ the peak of $B_\lambda$ is at $\qty{2.23}{\micro m}$, so a large part of the power is in this band.
:::

::: answer exr:bbr-tyndall
(a) 11.6. (b) 6.29 for $T^3$ and 27.3 for the temperature in degrees Celsius to the fourth power. Only $T^4$ fits.
:::

::: solution exr:bbr-tyndall
The absolute temperatures are $\qty{1473}{K}$ and $\qty{798}{K}$, with the ratio 1.846. Then $1.846^4 = 11.6$ and $1.846^3 = 6.29$. In degrees Celsius the ratio is $1200/525 = 2.286$, and $2.286^4 = 27.3$. The measured 11.7 agrees with the fourth power of the absolute temperature only.
:::

::: answer exr:bbr-filament
$\qty{57.5}{W}$, or $\qty{58}{W}$ to the two significant figures of the area, and $\qty{1.035}{\micro m}$.
:::

::: solution exr:bbr-filament
$P = \varepsilon\sigma AT^4 = 0.33 \times \const{sigma} \times \qty{5.0e-5}{m^2} \times (\qty{2800}{K})^4 = \qty{57.5}{W}$. By Wien's law (@law:bbr-wien), $\lambda_\mathrm{max} = b/T = \qty{1.035}{\micro m}$, in the infrared. Only about 6 percent of the radiation of a black body at this temperature is visible light (@sec:bbr-stefan-wien). Two significant figures in the area limit the power to $\qty{58}{W}$.
:::

::: answer exr:bbr-earth
(a) $\qty{255}{K}$. (b) The greenhouse effect.
:::

::: solution exr:bbr-earth
(a) The Earth absorbs $(1 - 0.30)S\pi R^2$ and sends out $\sigma T^4 \times 4\pi R^2$. These are equal when $T = ((1 - 0.30)S/(4\sigma))^{1/4} = \qty{254.6}{K}$. The radius drops out. The model takes one temperature for the whole surface, and the emissivity 1 in the infrared. (b) The air absorbs much of the infrared from the ground, mostly in water vapour and carbon dioxide. It sends part of this radiation back down. The ground is then warmer, by about $\qty{33}{K}$, than the temperature at which the Earth sends its heat out to space.
:::

::: answer exr:bbr-stars
$\qty{289.8}{nm}$ in the ultraviolet, and $\qty{827.9}{nm}$ in the near infrared. The hot star sends out 66.6 times more power per unit area.
:::

::: solution exr:bbr-stars
$\lambda_\mathrm{max} = b/T$ gives $\qty{289.8}{nm}$ for $\qty{10000}{K}$ and $\qty{827.9}{nm}$ for $\qty{3500}{K}$. The first is in the ultraviolet, below the violet end of the visible band at about $\qty{400}{nm}$. The second is beyond the red end at about $\qty{700}{nm}$. Both stars send out much visible light, because the curve is wide. The ratio of the exitances is $(10000/3500)^4 = 66.6$.
:::

::: answer exr:bbr-skin-peaks
$\lambda_\mathrm{max} = \qty{9.44}{\micro m}$, $\nu_\mathrm{max} = \qty{18.05}{THz}$, which is light of $\qty{16.6}{\micro m}$. Only the first peak is in the band of the camera.
:::

::: solution exr:bbr-skin-peaks
$\lambda_\mathrm{max} = b/T = \qty{9.439}{\micro m}$. $\nu_\mathrm{max} = \qty{5.879e10}{Hz/K} \times \qty{307}{K} = \qty{1.805e13}{Hz}$, and $c/\nu_\mathrm{max} = \qty{16.61}{\micro m}$. The camera sees the band of the peak of $B_\lambda$, but the peak of $B_\nu$ is outside it. Both curves describe the same light; the peaks differ because a band of fixed width in wavelength is wider in frequency at short wavelengths.
:::

::: answer exr:bbr-solar-fractions
(a) $\qty{1366.1}{W/m^2}$. (b) 7.8 percent, 38.8 percent and 53.4 percent. (c) The Sun sends out less ultraviolet than the black body and more in the other two bands.
:::

::: hint exr:bbr-solar-fractions
(a) For each pair of rows add the width of the step times the mean of the two irradiances. (b) A band edge falls between two rows: take the irradiance at the edge by linear interpolation, and split that step there.
:::

::: solution exr:bbr-solar-fractions
(a) The trapezoid rule over all rows, from $\qty{0.1195}{\micro m}$ to $\qty{1000}{\micro m}$, gives $\qty{1366.1}{W/m^2}$. (b) The band edges $\qty{0.4}{\micro m}$ and $\qty{0.7}{\micro m}$ fall between rows of the file. So take the irradiance at each edge by linear interpolation between the two rows next to it. The three parts are $\qty{106.6}{W/m^2}$, $\qty{530.1}{W/m^2}$ and $\qty{729.4}{W/m^2}$, or 7.8, 38.8 and 53.4 percent of the total. (c) The black body at $\qty{5772}{K}$ has 12.2 percent below $\qty{0.4}{\micro m}$, more than the Sun. In the ultraviolet many lines of the metals in the outer layers of the Sun absorb the light (@sec:bbr-stefan-wien). The same total power then shows up in the two other bands.
:::

::: answer exr:bbr-rj-divergence
(b) $2ck_\mathrm{B}T/(3\lambda_0^3)$, which grows without limit as $\lambda_0 \to 0$. (c) $\lambda T = c_2/5 = \qty{2877.6}{\micro m K}$.
:::

::: solution exr:bbr-rj-divergence
(a) With $\nu = c/\lambda$, $B_\lambda = (c/\lambda^2)B_\nu = (c/\lambda^2) \times 2c^2k_\mathrm{B}T/(c^2\lambda^2) = 2ck_\mathrm{B}T/\lambda^4$. (b) $\int_{\lambda_0}^{\infty}2ck_\mathrm{B}T\lambda^{-4}\,\mathrm{d}\lambda = 2ck_\mathrm{B}T/(3\lambda_0^3)$. When $\lambda_0$ becomes ten times smaller, the integral becomes a thousand times larger, so the total radiance has no finite value. (c) $\ln B_\lambda = \ln c_1 - 5\ln\lambda - c_2/(\lambda T)$. Its derivative with respect to $\lambda$ is $-5/\lambda + c_2/(\lambda^2T)$, which is 0 when $\lambda T = c_2/5 = \qty{2877.6}{\micro m K}$. This is 0.7 percent less than today's $b$, so Wien's law put the peak at almost the correct place.
:::

::: answer exr:bbr-wien-limit
(a) 194.5. (b) The reading 196.8 is above the largest value that Wien's law can give at any temperature.
:::

::: solution exr:bbr-wien-limit
(a) As $T \to \infty$, $\mathrm{e}^{-\theta/T} \to 1$, and @eq:bbr-isochromat for Wien's law goes to $132 \times (1 - \mathrm{e}^{-\theta/(\qty{293}{K})})/(\mathrm{e}^{-\theta/(\qty{1273}{K})} - \mathrm{e}^{-\theta/(\qty{293}{K})})$. With $\theta = \qty{281.0}{K}$ this is 194.5. (b) Wien's law gives less than 194.5 at all temperatures, and 148.2 at $\qty{1773}{K}$. The reading 196.8 is already above the limit, and the readings still grow by about 33 for each $\qty{250}{K}$. No error of a few units changes this.
:::

::: answer exr:bbr-fluorspar
(a) On this scale the Rayleigh-Jeans law gives $132(T - \qty{293}{K})/(\qty{980}{K})$ at every wavelength. (b) 165.7 against 167, 199.3 against 201.5, and $-28.0$ against $-15.5$. (c) Yes.
:::

::: solution exr:bbr-fluorspar
(a) By @eq:bbr-rj-lambda the radiance at a fixed wavelength is a constant times $T$. In @eq:bbr-isochromat the constant cancels, and the result is $132(T - \qty{293}{K})/(\qty{1273}{K} - \qty{293}{K})$, the same for every wavelength. (b) At $\qty{1523}{K}$ and $\qty{1773}{K}$ the readings are 0.8 percent and 1.1 percent above the law. At $\qty{85}{K}$ the law gives $-28.0$ and the reading is $-15.5$, a little more than half of it. (c) The rays of fluorspar are of $\qty{24.0}{\micro m}$ and $\qty{31.6}{\micro m}$, so $\theta = c_2/\lambda$ is $\qty{599.5}{K}$ and $\qty{455.3}{K}$, against $\qty{281.0}{K}$ for rock salt. At $\qty{85}{K}$, $x = \theta/T$ is between 5.4 and 7.1, against 3.3 for rock salt. The law fails more at larger $x$: it misses the rock salt reading by 36 percent and the fluorspar reading by 81 percent.
:::

::: answer exr:bbr-rubens-line
(a) The slope is $\qty{0.13290}{K^-1}$, the line gives 0 at $\qty{286.6}{K}$, and the largest residual is 0.90 at $\qty{1273}{K}$. (b) The slope is 1.3 percent less than $\qty{0.13469}{K^-1}$. (c) By 0.85, about the size of the residuals.
:::

::: hint exr:bbr-rubens-line
(a) Use the sums of $T$, $E$, $T^2$ and $TE$ over the six points; the slope is $(n\sum TE - \sum T\sum E)/(n\sum T^2 - (\sum T)^2)$. (c) A change of the zero by $\Delta T$ at the slope $s$ moves every point of the line by $s\,\Delta T$.
:::

::: solution exr:bbr-rubens-line
(a) For the six points from $\qty{523}{K}$ to $\qty{1773}{K}$, least squares gives the slope $\qty{0.13290}{K^-1}$ and the value $-38.09$ at $T = 0$. So the line gives 0 at $38.09/\qty{0.13290}{K^-1} = \qty{286.6}{K}$. The residuals, reading minus line, are $-0.42$, $-0.14$, $0.23$, $0.90$, $0.18$ and $-0.75$. (b) The Rayleigh-Jeans law has the slope $132/(\qty{980}{K}) = \qty{0.13469}{K^-1}$. The slope of the readings is 1.3 percent less. The line through the readings is straight within less than 1 unit, as the Rayleigh-Jeans law predicts, but it is a little less steep. (c) A shift of the zero by $\qty{6.4}{K}$ at the same slope changes each value of the line by $0.13290 \times 6.4 = 0.85$. This is about the size of the largest residual, so these six readings cannot tell a zero at $\qty{286.6}{K}$ from a zero at $\qty{293}{K}$.
:::

::: answer exr:bbr-mean-energy-values
0.951 for $y = 0.1$, 0.582 for $y = 1$ and $4.54 \times 10^{-4}$ for $y = 10$, against 1 for the classical oscillator.
:::

::: solution exr:bbr-mean-energy-values
By @eq:bbr-mean-energy, $\bar{\varepsilon}/(k_\mathrm{B}T) = y/(e^{y} - 1)$. For $y = 0.1$ this is $0.1/0.10517 = 0.951$, 5 percent below the classical value. For $y = 1$ it is $1/1.71828 = 0.582$. For $y = 10$ it is $10/22025 = 4.54 \times 10^{-4}$: a mode whose step is ten times $k_\mathrm{B}T$ holds almost no energy.
:::

::: answer exr:bbr-planck-limits
(b) $x = 0.1877$, which is $\lambda T = \qty{0.0767}{m K}$. (c) The series gives 0.90801, the same as the exact value to five digits.
:::

::: solution exr:bbr-planck-limits
(a) The ratio is $(2hc^2/\lambda^5)/(e^{x} - 1)$ divided by $2ck_\mathrm{B}T/\lambda^4$, which is $(hc/(\lambda k_\mathrm{B}T))/(e^{x} - 1) = x/(e^{x} - 1)$. For small $x$, $e^{x} - 1 = x(1 + x/2 + x^2/6 + \ldots)$, so $x/(e^{x} - 1) = 1/(1 + x/2 + x^2/6 + \ldots) = 1 - x/2 - x^2/6 + x^2/4 + \ldots = 1 - x/2 + x^2/12 + \ldots$. (b) The Rayleigh-Jeans law is 10 percent too high when $(e^{x} - 1)/x = 1.10$. The series gives $x/2 + x^2/6 = 0.10$, or $x = 0.188$ as a first value, and a few steps of bisection on the exact equation give $x = 0.1877$. Then $\lambda T = c_2/x = \qty{0.0767}{m K}$: at $\qty{300}{K}$ the law is good to 10 percent only beyond $\qty{256}{\micro m}$. (c) $1 - 0.095 + 0.0030083 = 0.90801$, and $0.19/(e^{0.19} - 1) = 0.90801$. The next term of the series, $-x^4/720$, is about $2 \times 10^{-6}$.
:::

::: answer exr:bbr-planck-constants
$h/k_\mathrm{B} = \qty{4.79924e-11}{s K}$, $k_\mathrm{B} = \qty{1.38065e-23}{J/K}$ and $h = \qty{6.62607e-34}{J s}$, the exact values.
:::

::: solution exr:bbr-planck-constants
From $\lambda_\mathrm{max}T = hc/(4.9651142\,k_\mathrm{B})$, $h/k_\mathrm{B} = 4.9651142\,b/c = \qty{4.79924e-11}{s K}$. @eq:bbr-sigma is $\sigma = 2\pi^5k_\mathrm{B}/(15c^2(h/k_\mathrm{B})^3)$, so $k_\mathrm{B} = 15\sigma c^2(h/k_\mathrm{B})^3/(2\pi^5) = \qty{1.38065e-23}{J/K}$, and $h = k_\mathrm{B} \times (h/k_\mathrm{B}) = \qty{6.62607e-34}{J s}$. Since 2019 the SI fixes $h$, $k_\mathrm{B}$ and $c$. The values of $b$ and $\sigma$ are computed from them by @eq:bbr-sigma and @eq:bbr-root-five. The calculation runs the same relations backward, so it gives back the exact values. In 1901 the direction was the other way: $b$ and $a$ were measured, and $h$ and $k_\mathrm{B}$ came out with the errors of the measurements.
:::

::: answer exr:bbr-rk-planck
(a) Planck's law gives $-22.47$, $-12.22$, 0, 30.21, 63.92, 97.91, 132, 166.15 and 200.33. Its residuals are 1.87, 0.42, 0, 0.79, 0.58, 0.19, 0, $-1.65$ and $-3.53$. The residuals of the Rayleigh-Jeans line are 7.42, 1.67, 0, 0.02, $-0.15$, $-0.23$, 0, $-1.17$ and $-2.55$. (b) 1.49 for Planck's law and 2.70 for the Rayleigh-Jeans line. (c) The reading at $\qty{85}{K}$: Planck's law misses it by 1.87, the line by 7.42.
:::

::: hint exr:bbr-rk-planck
(a) At a fixed wavelength, $B_\lambda(T)$ is a constant times $1/(e^{\theta/T} - 1)$, and the constant cancels in @eq:bbr-isochromat. The Rayleigh-Jeans line is $132(T - \qty{293}{K})/(\qty{980}{K})$ (@exr:bbr-fluorspar). (b) Both laws give 0 at $\qty{293}{K}$ and 132 at $\qty{1273}{K}$ by the choice of the scale. So two of the nine residuals are 0 for both.
:::

::: solution exr:bbr-rk-planck
(a) With $P(T) = 1/(e^{\theta/T} - 1)$ and $\theta = \qty{281.0}{K}$, Planck's law on the scale of @eq:bbr-isochromat is $E(T) = 132(P(T) - P(\qty{293}{K}))/(P(\qty{1273}{K}) - P(\qty{293}{K}))$. It gives the values of the answer. The Rayleigh-Jeans line gives $-28.02$, $-13.47$, 0, 30.98, 64.65, 98.33, 132, 165.67 and 199.35, and the residuals follow. (b) The sum of the squares of the nine residuals is 19.9 for Planck's law and 65.7 for the line. Divided by 9, the square roots are 1.49 and 2.70. (c) Above $\qty{293}{K}$, $x = \theta/T$ is less than 1, and the two laws differ by less than 1. Their residuals there are all less than 3.6 in size, and those of the line are a little smaller. At $\qty{85}{K}$, $x = 3.31$, and the two laws differ by 5.5. The reading $-20.6$ is 1.87 above Planck's law and 7.42 above the line. Most of the difference of the two root mean squares comes from this one reading. The largest residual of Planck's law, $-3.53$ at $\qty{1773}{K}$, is near the 3.2 that Rubens and Kurlbaum found with Planck's formula of 1900.
:::

::: answer exr:bbr-band-fraction
(c) 0.122 below $\qty{400}{nm}$ and 0.512 above $\qty{700}{nm}$, so 0.366 in the visible band. The first term gives 0.1217, against the sum 0.1218.
:::

::: solution exr:bbr-band-fraction
(a) The wavelengths below $\lambda$ are the frequencies above $c/\lambda$, which are the values of $x = h\nu/(k_\mathrm{B}T)$ above $x_0 = hc/(\lambda k_\mathrm{B}T) = c_2/(\lambda T)$. By @eq:bbr-total the exitance in this band is the same factor times $\int_{x_0}^{\infty}x^3\,\mathrm{d}x/(e^{x} - 1)$. The whole exitance has the integral $\pi^4/15$, so the part is $F(x_0)$. (b) For $x > 0$, $1/(e^{x} - 1) = \sum_{n \ge 1}e^{-nx}$, and all the terms are positive, so the sum and the integral can change places. Three integrations by parts give $\int_{x_0}^{\infty}x^3e^{-nx}\,\mathrm{d}x = e^{-nx_0}(x_0^3/n + 3x_0^2/n^2 + 6x_0/n^3 + 6/n^4)$. (c) At $\qty{400}{nm}$, $x_0 = c_2/(\qty{400e-9}{m} \times \qty{5772}{K}) = 6.232$, and the sum gives $F = 0.1218$. The term $n = 1$ gives 0.1217; the term $n = 2$ is more than 1000 times smaller. At $\qty{700}{nm}$, $x_0 = 3.561$, and $F = 0.4882$, so the part above $\qty{700}{nm}$ is 0.512. The visible band has $0.4882 - 0.1218 = 0.366$. These are the parts of the black body in @exr:bbr-solar-fractions.
:::

::: answer exr:bbr-wien-iteration
4.966310, 4.965156, 4.965116, 4.9651143 and 4.96511423: six digits are correct after four steps. Newton's method has ten digits after two steps.
:::

::: solution exr:bbr-wien-iteration
With $g(x) = 5(1 - e^{-x})$, the steps are 4.966310, 4.965156, 4.965116, 4.9651143 and 4.96511423, against the root 4.965114232. The fourth step is the first with six correct digits. Near the root $x^*$, $x_{k+1} - x^* = g(x_k) - g(x^*) \approx g'(x^*)(x_k - x^*)$, and $g'(x) = 5e^{-x}$. At the root $5e^{-x^*} = 5 - x^* = 0.0349$, since $x^* = 5 - 5e^{-x^*}$. So each step makes the error about 29 times smaller, and adds about one and a half digits. Newton's method doubles the number of correct digits at each step (@ex:bbr-newton-root), but it needs the derivative. The iteration converges because $\lvert g'(x^*)\rvert < 1$.
:::

::: answer exr:bbr-penzias
(a) $\qty{7.35}{cm}$ and $y = 0.05595$. (b) 0.9723, 2.8 percent below. (c) $\qty{205.8}{GHz}$. One point at $\qty{4.08}{GHz}$ fits a black body at some temperature, but it also fits many other spectra.
:::

::: solution exr:bbr-penzias
(a) $\lambda = c/\nu = \qty{7.35}{cm}$, and $y = h\nu/(k_\mathrm{B}T) = 0.05595$. (b) By @exr:bbr-planck-limits the ratio is $y/(e^{y} - 1) = 0.9723$, so at this frequency Planck's law is near the Rayleigh-Jeans law. (c) The peak of $B_\nu$ is at $2.821439\,k_\mathrm{B}T/h = \qty{205.8}{GHz}$, fifty times the frequency of the measurement. One point gives one number, and a black body of some temperature always passes through one point. The shape, the peak and the fall at high frequencies are what show a black body. They lie where the air absorbs, and they had to wait for measurements above the air.
:::

::: answer exr:bbr-firas-three
(a) $T = \qty{2.725019}{K}$, $\sigma_T = \qty{2.32e-5}{K}$ and $\chi^2 = 6.96$ for 2 degrees of freedom. (b) The ratio is 3.06: the three points carry 10.7 percent of the weight, not 7.0 percent. (c) A $\chi^2$ this large or larger comes by chance in 3 percent of fits.
:::

::: solution exr:bbr-firas-three
(a) The points have $\sigma_i = 18$, 18 and 16 kJy/sr. Two steps of @eq:bbr-fit-t give $T = \qty{2.725019}{K}$, with $\sigma_T = (\sum J_i^2/\sigma_i^2)^{-1/2} = \qty{2.32e-5}{K}$ and $\chi^2 = 6.96$. (b) The ratio is $2.32/0.7578 = 3.06$. The weight of the three points in $\sum J_i^2/\sigma_i^2$ is $1/3.06^2 = 0.107$ of the weight of all 43, more than $3/43 = 0.070$. These points have the smallest $\sigma_i$ of the file, and $J_i = \partial B_\nu/\partial T$ is large near the peak. (c) For 2 degrees of freedom the probability of a $\chi^2$ above $c$ is $e^{-c/2}$, which is 0.031 for $c = 6.96$. The value is high but not impossible; with three points it says little.
:::

::: answer exr:bbr-firas-chi2
(a) $(15.33/7.578)^2 = 4.09$, and $49.19 - 45.10 = 4.09$. (b) $T_\mathrm{best}$ stays the same, $\sigma_T = \qty{15.16}{\micro K}$ and $\chi^2_\mathrm{min} = 11.3$, much less than 42: the uncertainties would be too large. (c) $T = \qty{2.7250003}{K}$ and $\chi^2 = 45.02$: the temperature moves back by $\qty{15}{\micro K}$, and $\chi^2$ changes by less than 0.1.
:::

::: hint exr:bbr-firas-chi2
(a) With $\Delta = T - T_0$, $\chi^2 = \sum(r_i - J_i\Delta)^2/\sigma_i^2$ is a polynomial of degree 2 in $\Delta$. (c) The file gives the residuals in kJy/sr, and 1 MJy/sr is $\qty{1e-20}{W m^-2 sr^-1 Hz^-1}$.
:::

::: solution exr:bbr-firas-chi2
(a) With the linear model, $\chi^2(\Delta) = \sum r_i^2/\sigma_i^2 - 2\Delta\sum J_ir_i/\sigma_i^2 + \Delta^2\sum J_i^2/\sigma_i^2$. Its minimum is at $\Delta^* = \sum J_ir_i/\sigma_i^2 / \sum J_i^2/\sigma_i^2$, which is @eq:bbr-fit-t, and completing the square gives $\chi^2 = \chi^2_\mathrm{min} + (\Delta - \Delta^*)^2\sum J_i^2/\sigma_i^2$. The last sum is $1/\sigma_T^2$. At $\qty{2.725}{K}$, $(15.33/7.578)^2 = 4.09$, the same as $49.19 - 45.10$. This is the rule of @fig:bbr-firas-fit: $\chi^2$ grows by 1 at one $\sigma_T$ from the minimum. (b) Doubling every $\sigma_i$ multiplies every weight by $1/4$. The best $T$ is a ratio of two weighted sums and stays the same. $\sigma_T$ doubles to $\qty{15.16}{\micro K}$, and $\chi^2_\mathrm{min}$ becomes $45.10/4 = 11.3$. For 42 degrees of freedom, a $\chi^2$ near 11 says that the points scatter much less than their uncertainties, which are then too large. (c) The fit gives $T = \qty{2.7250003}{K}$ and $\chi^2 = 45.02$. The change of $c_2$ changes every model value as a change of $T$ by $\qty{15}{\micro K}$ does. So the fit takes the change into $T$, and the residuals stay almost the same. An error that acts as a shift of the parameter of the fit does not show in $\chi^2$. Only a comparison with an independent scale, here today's constants, finds it.
:::

::: answer exr:bbr-einstein-limits
(b) At $y = 1$: exact 0.9207, approximation 0.9167. At $y = 5$: exact 0.1707, approximation 0.1684. (c) $y = 2.983$, so $T/\Theta_\mathrm{E} = 0.3352$.
:::

::: solution exr:bbr-einstein-limits
(a) For small $u = y/2$, $\sinh u = u(1 + u^2/6 + \ldots)$, so $(u/\sinh u)^2 = (1 + u^2/6)^{-2} \approx 1 - u^2/3 = 1 - y^2/12$. For large $y$, $e^{y} - 1 \approx e^{y}$, and the first form gives $y^2e^{y}/e^{2y} = y^2e^{-y}$. (b) At $y = 1$ the exact value is $e/(e - 1)^2 = 0.9207$ and $1 - 1/12 = 0.9167$. At $y = 5$ the exact value is $25e^{5}/(e^{5} - 1)^2 = 0.1707$ and $25e^{-5} = 0.1684$, 1.3 percent low. (c) Solve $y^2e^{y}/(e^{y} - 1)^2 = 0.5$: $g(2.9) = 0.5182$ and $g(3.0) = 0.4963$ bracket the root, and Newton's method gives $y = 2.983$. So $C_V = 3R/2$ at $T = \Theta_\mathrm{E}/2.983 = 0.3352\,\Theta_\mathrm{E}$.
:::

::: answer exr:bbr-copper-theta
(a) $\Theta_\mathrm{E} = \qty{235.7}{K}$. (b) $\qty{22.25}{J/(mol.K)}$ and $\qty{23.70}{J/(mol.K)}$, 1.7 percent and 3.1 percent below JANAF.
:::

::: solution exr:bbr-copper-theta
(a) $C/3R = 16.010/24.943 = 0.6419$. With $g(y) = y^2e^{y}/(e^{y} - 1)^2$, $g(2.3) = 0.6552$ and $g(2.4) = 0.6320$. A straight line between them gives $y = 2.3574$, and Newton's method keeps it to four digits. So $\Theta_\mathrm{E} = 2.3574 \times \qty{100}{K} = \qty{235.7}{K}$. (b) At $\qty{200}{K}$, $y = 1.1787$ and $C_V = \qty{22.25}{J/(mol.K)}$; at $\qty{300}{K}$, $y = 0.7858$ and $C_V = \qty{23.70}{J/(mol.K)}$. JANAF gives $C_p$, which is larger than $C_V$ by a few percent for a metal near room temperature. Also, the one frequency of the model is not exact (@sec:bbr-solids).
:::

::: answer exr:bbr-einstein-weber
(a) $\Theta_\mathrm{E} = \qty{1296}{K}$, root-mean-square residual $\qty{0.50}{J/(mol.K)}$. (b) $\qty{1302}{K}$. (c) $\qty{15}{K}$.
:::

::: hint exr:bbr-einstein-weber
(a) Compute $S$ on a grid of $\Theta_\mathrm{E}$: $S(\qty{1250}{K}) = 5.70$, $S(\qty{1296}{K}) = 2.95$ and $S(\qty{1350}{K}) = 6.40$, in $(\mathrm{J/(mol\,K)})^2$. Then refine near the minimum. (c) With $J_i = \partial C_V(T_i)/\partial\Theta_\mathrm{E}$ and $s^2 = S_\mathrm{min}/(12 - 1)$, the standard uncertainty is $s/\sqrt{\sum J_i^2}$.
:::

::: solution exr:bbr-einstein-weber
(a) The minimum of $S$ is at $\Theta_\mathrm{E} = \qty{1296.0}{K}$, with $S_\mathrm{min} = 2.953\ (\mathrm{J/(mol\,K)})^2$. The root-mean-square residual is $\sqrt{2.953/12} = \qty{0.50}{J/(mol.K)}$. (b) Without the point at $\qty{879.7}{K}$ the minimum moves to $\qty{1301.9}{K}$. (c) The fit has $12 - 1 = 11$ degrees of freedom, so $s = \sqrt{2.953/11} = \qty{0.518}{J/(mol.K)}$. The derivatives $J_i$, computed with a small step in $\Theta_\mathrm{E}$, give $s/\sqrt{\sum J_i^2} = \qty{14.7}{K}$. This number assumes that the residuals scatter at random about a correct curve. The residuals of @fig:bbr-einstein-solid have a pattern, so the model has the wrong shape, and the result depends on which points you use. The spread of the values, $\qty{1296}{K}$, $\qty{1302}{K}$ and $\qty{1317}{K}$ from one point, shows how far the model fixes $\Theta_\mathrm{E}$.
:::

::: answer exr:bbr-filament-slope
(a) $4.784 \pm 0.019$. (b) $4.987$. (c) The slope changes by less than 0.001.
:::

::: solution exr:bbr-filament-slope
(a) With $x = \ln(T/\mathrm{K})$ and $y = \ln(P/\mathrm{W})$, the least-squares line has the slope $4.784$, and the residuals give the standard error 0.019. (b) The fit of $\ln W'$ gives the slope 4.987. The radiation goes as $\varepsilon(T)T^4$. The emissivity of tungsten grows almost in proportion to $T$, from 0.195 at $\qty{1500}{K}$ to 0.286 at $\qty{2200}{K}$. So the power goes almost as $T^5$. The slope of the lamp is smaller because the leads take a larger part of the power at low temperature. (c) With $R_{295}$ 1 percent larger, every ratio $R_\mathrm{f}/R_{295}$ is 1 percent smaller. The six temperatures become 1483.2, 1647.6, 1746.6, 1955.8, 2128.5 and $\qty{2213.0}{K}$, each about 0.8 percent lower. A change of all $T$ by nearly the same factor adds nearly the same constant to every $\ln T$. It moves the line but does not change its slope: the fit gives 4.7837 in place of 4.7838.
:::

::: answer exr:bbr-filament-size
(a) $d = \qty{39.9}{\micro m}$, $L = \qty{1.573}{cm}$. (b) $I = \qty{0.304}{A}$ and $V_\mathrm{b} = \qty{2.54}{V}$, close to the rating.
:::

::: solution exr:bbr-filament-size
(a) In centimetres, $R_\mathrm{f} = R'L/d^2$ and $W = W'Ld$. Divide the second by the first: $d^3 = (W/W')(R'/R_\mathrm{f}) = (0.750/119.5)(84.40 \times 10^{-6}/8.34) = 6.351 \times 10^{-8}\ \mathrm{cm^3}$, so $d = 3.990 \times 10^{-3}\ \mathrm{cm} = \qty{39.9}{\micro m}$. Then $L = W/(W'd) = 0.750/(119.5 \times 3.990 \times 10^{-3}) = \qty{1.573}{cm}$. (b) The electric power is $P = 0.750/0.97 = \qty{0.7732}{W}$. With $P = I^2R_\mathrm{f}$, $I = \sqrt{0.7732/8.34} = \qty{0.304}{A}$, and $V_\mathrm{b} = IR_\mathrm{f} = \qty{2.54}{V}$. The filament of the model runs near $\qty{2200}{K}$ at its rating.
:::

::: answer exr:bbr-spectrum-ratio
(a) $T_4 = \qty{1960}{K}$. (b) The response of the camera.
:::

::: solution exr:bbr-spectrum-ratio
(a) $\ln(118/65) = 0.5963$ and $\ln(970/983) = -0.0133$. With $1/\lambda = 2.2222$ and $\qty{1.5385}{\micro m^-1}$, the slope is $(0.5963 + 0.0133)/(2.2222 - 1.5385) = \qty{0.8916}{\micro m}$. Then $1/T_4 = 1/2231.5 + 0.8916/14388$, and $T_4 = \qty{1960}{K}$, near the $\qty{1963}{K}$ of the fit to five wavelengths. (b) Wien's law must hold, $c_2/(\lambda T)$ large, which is true here to 1 part in $10^4$. The emissivity at each wavelength must change between the two temperatures by the same factor, or its change must be known. The phone must not move between the photos, so that each wavelength falls on the same pixels. The response of the camera at each wavelength cancels in the ratio of two readings at the same wavelength. The exposure also drops out of the slope, because it enters only the term that does not depend on $\lambda$.
:::
