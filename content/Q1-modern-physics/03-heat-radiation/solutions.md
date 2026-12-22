---
title: Solutions
---

## Check yourself

::: answer chk:bbr-black-body
1. The absorptance is $1 - 0.30 = 0.70$, because no light goes through. By Kirchhoff's law the emissivity at that frequency is also 0.70.
2. Light that goes into the hole meets the grey paint many times before it can find the hole again, and each time the paint absorbs a part of it. Little of it comes out, so the absorptance of the hole is near 1 (@eq:bbr-hole).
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
From @eq:bbr-radiance the power per unit area and per unit frequency is $\int B_\nu\cos\theta\,\mathrm{d}\Omega = B_\nu\int_0^{2\pi}\mathrm{d}\phi\int_0^{\pi/2}\cos\theta\sin\theta\,\mathrm{d}\theta = B_\nu \times 2\pi \times \tfrac{1}{2} = \pi B_\nu$. The solid angle of the half space is $2\pi$, but the factor $\cos\theta$ makes the surface look smaller at a slant, and its mean over the half space is $\tfrac{1}{2}$.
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
By Kirchhoff's law (@law:bbr-kirchhoff) a body at a temperature $T$ sends out, at each frequency, its absorptance times the radiance of a black body. Light of the visible band goes through clear glass with little loss, so the absorptance and the emissivity of the glass are small there, and the glass glows faintly. The iron absorbs most of the visible light that falls on it, and so it glows bright. In the infrared, beyond about $\qty{5}{\micro m}$, a few millimetres of glass absorb almost all the light, so its emissivity there is near 1, and the glass sends out as much as the iron or more. At $\qty{1300}{K}$ the peak of $B_\lambda$ is at $\qty{2.23}{\micro m}$, so a large part of the power is in this band.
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
(a) The Earth absorbs $(1 - 0.30)S\pi R^2$ and sends out $\sigma T^4 \times 4\pi R^2$. These are equal when $T = ((1 - 0.30)S/(4\sigma))^{1/4} = \qty{254.6}{K}$. The radius drops out. The model takes one temperature for the whole surface, and the emissivity 1 in the infrared. (b) The air absorbs much of the infrared from the ground, mostly in water vapour and carbon dioxide, and sends a part of it back down. The ground is then warmer, by about $\qty{33}{K}$, than the temperature at which the Earth sends its heat out to space.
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
(a) The trapezoid rule over all rows, from $\qty{0.1195}{\micro m}$ to $\qty{1000}{\micro m}$, gives $\qty{1366.1}{W/m^2}$. (b) The band edges $\qty{0.4}{\micro m}$ and $\qty{0.7}{\micro m}$ fall between rows of the file, so take the irradiance at each edge by linear interpolation between the two rows next to it. The three parts are $\qty{106.6}{W/m^2}$, $\qty{530.1}{W/m^2}$ and $\qty{729.4}{W/m^2}$, or 7.8, 38.8 and 53.4 percent of the total. (c) The black body at $\qty{5772}{K}$ has 12.2 percent below $\qty{0.4}{\micro m}$, more than the Sun. In the ultraviolet many lines of the metals in the outer layers of the Sun absorb the light (@sec:bbr-stefan-wien). The same total power then shows up in the two other bands.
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
(a) For the six points from $\qty{523}{K}$ to $\qty{1773}{K}$, least squares gives the slope $\qty{0.13290}{K^-1}$ and the value $-38.09$ at $T = 0$, so the line gives 0 at $38.09/\qty{0.13290}{K^-1} = \qty{286.6}{K}$. The residuals, reading minus line, are $-0.42$, $-0.14$, $0.23$, $0.90$, $0.18$ and $-0.75$. (b) The Rayleigh-Jeans law has the slope $132/(\qty{980}{K}) = \qty{0.13469}{K^-1}$. The slope of the readings is 1.3 percent less. The line through the readings is straight within less than 1 unit, as the Rayleigh-Jeans law predicts, but it is a little less steep. (c) A shift of the zero by $\qty{6.4}{K}$ at the same slope changes each value of the line by $0.13290 \times 6.4 = 0.85$. This is about the size of the largest residual, so these six readings cannot tell a zero at $\qty{286.6}{K}$ from a zero at $\qty{293}{K}$.
:::
