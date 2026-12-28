---
title: Solutions
---

## Check yourself

::: answer chk:fpi-ready
1. For $x = 0.9$ the sum is $1/(1 - 0.9) = 10$. For $x = 0.9e^{i\pi} = -0.9$ it is $1/1.9 = 0.526$.
2. At $\delta = 0$ it is $(1 - 0.5)^2 = 0.25$, and at $\delta = \pi$ it is $(1 + 0.5)^2 = 2.25$.
3. The extra path is $2nd = 2 \times 1.50 \times \qty{0.40}{\micro m} = \qty{1.20}{\micro m}$, two whole wavelengths. The phase is $2\pi \times 1.20/0.600 = 4\pi$.
4. $R = (0.52/2.52)^2 = 0.0426$.
5. $d = \qty{550}{nm}/(4 \times 2.35) = \qty{58.5}{nm}$.
:::

::: answer chk:fpi-many-beams
1. $F = 4 \times 0.70/0.30^2 = 31.1$, and the least transmission is $1/(1 + F) = 0.0311$.
2. At a peak all the transmitted beams leave in step and add. The light reflected at the front face cancels the light that leaks back out of the gap. So nothing is reflected, and mirrors that absorb nothing pass all the light.
3. $\varepsilon = 2 \times 0.10/\sqrt{0.90} = \qty{0.211}{rad}$, which is $12.1^\circ$.
4. $[T/(1 - R)]^2 = (0.15/0.20)^2 = 0.5625$.
:::

::: answer chk:fpi-etalon
1. $\Delta\nu_\mathrm{FSR} = \qty{2.998e8}{m/s}/(2 \times 1.52 \times \qty{2.0e-3}{m}) = \qty{49.3}{GHz}$.
2. $\mathcal{F} = \pi\sqrt{0.90}/0.10 = 29.8$.
3. Only the resolving power. The finesse depends only on the mirrors. A longer gap raises the order $m$, and with it $m\mathcal{F}$.
4. $\delta\nu = \qty{10}{GHz}/30 = \qty{0.33}{GHz}$.
5. $q = r_1^2/(f^2\lambda/d) = 1.0/4.0 = 0.25$. Then $r_3^2 = \qty{4.0}{mm^2} \times 2.25 = \qty{9.0}{mm^2}$, so $r_3 = \qty{3.0}{mm}$.
:::

::: answer chk:fpi-filters-mirrors
1. $d = \qty{1064}{nm}/(4 \times 1.46) = \qty{182}{nm}$.
2. $Y_3 = 1.52 \times 1.6096^6 = 26.4$, so $R = (25.4/27.4)^2 = 0.859$.
3. At \qty{750}{nm} the films are no longer a quarter wave thick, so the reflected beams do not leave in step. This wavelength lies outside the stop band, from 478 to \qty{647}{nm}. The ten pairs reflect only about 31 percent there.
4. To a shorter wavelength.
5. Turn both while you look at them. The colour of the shell moves towards blue at a slant, while the paint keeps its colour at every angle.
:::

## Many beams

::: answer exr:fpi-width-exact
(a) $F = 80$, and the least transmission is $1/81 = 0.0123$. (b) $\varepsilon = \qty{0.447}{rad}$. (c) $\varepsilon = \qty{0.448}{rad}$, within 0.2 percent.
:::

::: solution exr:fpi-width-exact
(a) @eq:fpi-airy gives $F = 4 \times 0.80/0.20^2 = 80$. The least transmission comes at $\sin^2(\delta/2) = 1$, and it is $1/(1 + 80) = 0.0123$.

(b) @eq:fpi-width gives $\varepsilon = 4/\sqrt{80} = \qty{0.447}{rad}$, or $25.6^\circ$.

(c) Half height needs $\sin(\delta/2) = 1/\sqrt{80} = 0.1118$, so $\delta/2 = \qty{0.1120}{rad}$. The peak reaches from $-\delta$ to $+\delta$ at half height, so the full width is $4 \times 0.1120 = \qty{0.448}{rad}$. The simple form of @eq:fpi-width replaced the sine by its angle, which is good for small angles. Even for mirrors of 80 percent it errs by only 0.2 percent.
:::

::: answer exr:fpi-reflected-sum
(b) $E_\mathrm{r} = rE_0(1 - e^{i\delta})/(1 - Re^{i\delta})$. (c) $F\sin^2(\delta/2)/[1 + F\sin^2(\delta/2)]$. (d) The sum is 1.
:::

::: solution exr:fpi-reflected-sum
(a) A beam that comes back out has crossed the first mirror inward, with the factor $t$, and outward, with the factor $t'$. Between these, it reflects once from the second mirror for each round trip. It also reflects from the inside of the first mirror once fewer than that. After one round trip it has reflected once, with the factor $r'$, and gained the phase $\delta$. Each further round trip adds two reflections, the factor $r'^2 = R$, and the phase $\delta$. So the beams are $tt'r'e^{i\delta}E_0$, $tt'r'^3e^{2i\delta}E_0$, and so on.

(b) The beams after the first one form a geometric series with the ratio $Re^{i\delta}$. Their sum is $tt'r'e^{i\delta}E_0/(1 - Re^{i\delta})$. Put in $r' = -r$ and $tt' = 1 - R$, and add the first beam:
$$ E_\mathrm{r} = rE_0\left[1 - \frac{(1 - R)e^{i\delta}}{1 - Re^{i\delta}}\right] = rE_0\,\frac{1 - Re^{i\delta} - e^{i\delta} + Re^{i\delta}}{1 - Re^{i\delta}} = rE_0\,\frac{1 - e^{i\delta}}{1 - Re^{i\delta}} . $$

(c) The top has $\lvert 1 - e^{i\delta}\rvert^2 = 2 - 2\cos\delta = 4\sin^2(\delta/2)$. The bottom has $\lvert 1 - Re^{i\delta}\rvert^2 = 1 - 2R\cos\delta + R^2 = (1 - R)^2 + 4R\sin^2(\delta/2)$. So
$$ \frac{I_\mathrm{r}}{I_0} = \frac{4R\sin^2(\delta/2)}{(1 - R)^2 + 4R\sin^2(\delta/2)} = \frac{F\sin^2(\delta/2)}{1 + F\sin^2(\delta/2)} , $$
after dividing the top and the bottom by $(1 - R)^2$.

(d) Add @eq:fpi-airy-lossless: the two parts have the same bottom, and their tops add to $1 + F\sin^2(\delta/2)$. So the sum is 1 for every $\delta$. Mirrors without loss lose no light, and what does not pass is reflected. At a peak, $\delta = 2\pi m$, the reflected field is zero, as the factor $1 - e^{i\delta}$ shows.
:::

::: answer exr:fpi-silver
(a) 0.25 and 0.49. (b) 50.8 and 29.8. (c) The second for a faint line, the first for two close lines.
:::

::: solution exr:fpi-silver
(a) The peak is $[T/(T + A)]^2$, by @sec:fpi-many-beams. The first etalon gives $(0.03/0.06)^2 = 0.25$, and the second gives $(0.07/0.10)^2 = 0.49$.

(b) @eq:fpi-finesse gives $\pi\sqrt{0.94}/0.06 = 50.8$ for the first, and $\pi\sqrt{0.90}/0.10 = 29.8$ for the second.

(c) A faint line needs as much light as possible, so the second etalon, with twice the peak, suits it. Two close lines need narrow peaks, so the first etalon, with the higher finesse, suits them. With silver, each gain in finesse costs light. Dielectric mirrors avoid this choice.
:::

::: answer exr:fpi-inside
(b) \qty{100}{mW}.
:::

::: solution exr:fpi-inside
(a) Right inside the first mirror, the first forward beam is $\sqrt{T}E_0$, since the field passes with the factor $\sqrt{T}$ between air and air. Each round trip multiplies a forward beam by $r'^2e^{i\delta} = Re^{i\delta}$. The sum is the geometric series $\sqrt{T}E_0(1 + Re^{i\delta} + \ldots) = \sqrt{T}E_0/(1 - Re^{i\delta})$.

(b) At a peak, $e^{i\delta} = 1$, so the field is $\sqrt{T}E_0/(1 - R)$. Powers go as the square of the field, so the forward wave carries $T/(1 - R)^2$ times the power that comes in. With $T = 1 - R = 0.01$ this is $1/(1 - R) = 100$, and the power is \qty{100}{mW}.

(c) Energy is still conserved. The second mirror lets through only one percent of the forward wave, which is \qty{1.0}{mW}, the power that comes in. The rest goes back and forth inside, and the light stored in the gap is what is large. A bucket with a small hole in it holds much water even when only a little flows through.

(d) The stored light is built from many beams, each one round trip behind the last. At first only a few beams have arrived, so the sum is small. The light builds up over about $1/(1 - R) = 100$ round trips. For a gap of \qty{10}{cm} each round trip takes \qty{0.67}{ns}, so the build-up takes some tens of nanoseconds.
:::

::: hint exr:fpi-inside
In (a), follow @der:fpi-airy, but stop the light right after the first mirror instead of after the second.
:::

## The Fabry-Pérot interferometer

::: answer exr:fpi-scanning
(a) \qty{3.00}{GHz}. (b) \qty{15.0}{MHz}. (c) Half a wavelength, \qty{0.317}{\micro m}.
:::

::: solution exr:fpi-scanning
(a) @eq:fpi-fsr gives $\qty{2.998e8}{m/s}/(2 \times \qty{0.0500}{m}) = \qty{3.00}{GHz}$.

(b) @eq:fpi-peak-width gives $\qty{3.00}{GHz}/200 = \qty{15.0}{MHz}$.

(c) The order of a peak along the normal is $m = 2d/\lambda$. The next order falls at the same place when $2d$ changes by one wavelength. So the mirror must move by $\lambda/2 = \qty{316.5}{nm}$, about \qty{0.317}{\micro m}. A piezo stack moves this far for a few tens of volts.
:::

::: answer exr:fpi-sodium-gap
(a) \qty{0.291}{mm}. (b) \qty{0.868}{nm} and \qty{0.0291}{nm}. (c) $m\mathcal{F} = 20\,200$, about twenty times the 987 that the doublet needs.
:::

::: solution exr:fpi-sodium-gap
(a) The free spectral range in wavelength is $\lambda^2/(2d)$. It must exceed \qty{0.597}{nm}, so $d < (\qty{589.3}{nm})^2/(2 \times \qty{0.597}{nm}) = \qty{2.91e5}{nm}$, which is \qty{0.291}{mm}.

(b) With $d = \qty{0.20}{mm}$, the range is $(\qty{589.3}{nm})^2/\qty{4.0e5}{nm} = \qty{0.868}{nm}$. The finesse for $R = 0.90$ is 29.8, so $\delta\lambda = \qty{0.868}{nm}/29.8 = \qty{0.0291}{nm}$.

(c) The order is $m = 2d/\lambda = \qty{4.0e5}{nm}/\qty{589.3}{nm} = 679$. So $m\mathcal{F} = 679 \times 29.8 = 20\,200$. The doublet needs $\lambda/\Delta\lambda = 589.3/0.597 = 987$. The etalon has twenty times more than this, and it shows the two lines well apart within one free spectral range.
:::

::: answer exr:fpi-rings-fit
(a) 1.90, 6.66, 11.36 and \qty{16.16}{mm^2}, with a mean step of \qty{4.75}{mm^2}. (b) $d = \qty{3.00}{mm}$. (c) $q = 0.40$. (d) The rings grow outward, and $q$ becomes 0.90.
:::

::: solution exr:fpi-rings-fit
(a) The squares are $1.38^2 = 1.90$, $2.58^2 = 6.66$, $3.37^2 = 11.36$ and $4.02^2 = 16.16$, in \unit{mm^2}. The steps are 4.75, 4.70 and 4.80. Their mean is $(16.16 - 1.90)/3 = \qty{4.75}{mm^2}$.

(b) The step is $f^2\lambda/d$, so
$$ d = \frac{f^2\lambda}{\text{step}} = \frac{(\qty{0.150}{m})^2 \times \qty{632.8e-9}{m}}{\qty{4.75e-6}{m^2}} = \qty{3.00e-3}{m} . $$

(c) @eq:fpi-rings with $p = 1$ gives $r_1^2 = \text{step} \times q$. So $q = 1.90/4.75 = 0.40$.

(d) The order at the centre is $m_0 = 2d/\lambda$. A quarter of a wavelength more in $d$ adds half an order, so $q$ grows from 0.40 to 0.90. Each ring has a fixed order, and its radius grows: the first one moves out to $\sqrt{4.75 \times 0.90} = \qty{2.07}{mm}$. When $q$ reaches 1, a new ring is born at the centre. Counting the rings born at the centre measures a change of the gap, as the fringes of a Michelson do.
:::

::: answer exr:fpi-thermal
(a) \qty{103}{GHz}. (b) $7.45 \times 10^{-6}$ per kelvin. (c) \qty{1.44}{GHz} per kelvin, to lower frequency. (d) About \qty{72}{K}.
:::

::: solution exr:fpi-thermal
(a) @eq:fpi-fsr gives $\qty{2.998e8}{m/s}/(2 \times 1.45 \times \qty{1.00e-3}{m}) = \qty{103}{GHz}$.

(b) The optical thickness is $nd$. Its fractional change is the sum of the fractional changes of $n$ and of $d$. For one kelvin this is $\qty{1.0e-5}{}/1.45 + 0.55 \times 10^{-6} = 7.45 \times 10^{-6}$.

(c) A peak has $\nu_m = mc/(2nd)$. A fixed order with a larger $nd$ has a lower frequency, by the same fraction. The light has $\nu = \qty{2.998e8}{m/s}/\qty{1550e-9}{m} = \qty{193.4}{THz}$. So each kelvin moves a peak down by $7.45 \times 10^{-6} \times \qty{193.4}{THz} = \qty{1.44}{GHz}$.

(d) One free spectral range needs $\qty{103}{GHz}/(\qty{1.44}{GHz/K}) = \qty{72}{K}$. A change of \qty{0.1}{K} still moves a peak by \qty{0.14}{GHz}, a large part of the width of a good peak. So an etalon used as a fixed filter sits in a small oven held steady. The same effect lets a heater tune it: warm it by a few kelvin and the peaks slide to a chosen line.
:::

::: hint exr:fpi-thermal
In (b), write $\Delta(nd)/(nd) = \Delta n/n + \Delta d/d$, from the rule for the change of a product.
:::

## Filters and mirrors

::: answer exr:fpi-pairs-needed
(a) Nine pairs. (b) Eight pairs give 0.99870 and nine give 0.99950. (c) $d_\mathrm{H} = \qty{113.2}{nm}$ and $d_\mathrm{L} = \qty{182.2}{nm}$.
:::

::: solution exr:fpi-pairs-needed
(a) We need $4/Y_N \le 0.001$, so $Y_N \ge 4000$. With $Y_N = 1.52 \times 1.6096^{2N}$ this asks for $1.6096^{2N} \ge 2632$. Take the logarithm: $2N \ge \ln 2632/\ln 1.6096 = 7.875/0.476 = 16.5$. So $N = 9$ pairs.

(b) For $N = 8$, $Y_8 = 1.52 \times 1.6096^{16} = 3086$ and $R = (3085/3087)^2 = 0.99870$, too little. For $N = 9$, $Y_9 = 7993$ and $R = (7992/7994)^2 = 0.99950$.

(c) @eq:fpi-layers gives $d_\mathrm{H} = \qty{1064}{nm}/(4 \times 2.35) = \qty{113.2}{nm}$ and $d_\mathrm{L} = \qty{1064}{nm}/(4 \times 1.46) = \qty{182.2}{nm}$. Real indices change a little with the wavelength, so a maker uses the values at \qty{1064}{nm}.
:::

::: answer exr:fpi-quarter-rule
(c) $R = 0.323$.
:::

::: solution exr:fpi-quarter-rule
(a) The glass gives $y = n_\mathrm{g}$, and the film turns it into $Y = n_\mathrm{c}^2/n_\mathrm{g}$. Then
$$ R = \left(\frac{1 - n_\mathrm{c}^2/n_\mathrm{g}}{1 + n_\mathrm{c}^2/n_\mathrm{g}}\right)^2 = \left(\frac{n_\mathrm{g} - n_\mathrm{c}^2}{n_\mathrm{g} + n_\mathrm{c}^2}\right)^2 , $$
after multiplying the top and the bottom by $n_\mathrm{g}$. This is @eq:ifr-coating-r.

(b) The first quarter turns $y$ into $n^2/y$, and the second turns this into $n^2/(n^2/y) = y$. So the half-wave film leaves $y$, and with it the reflection, as if the film were not there. A round trip through it is a whole wave, so its reflections add nothing new at $\lambda_0$. At other wavelengths it does change the reflection, and designers use such films to shape a curve.

(c) $Y = 2.35^2/1.52 = 3.633$, so $R = (2.633/4.633)^2 = 0.323$. One film of high index reflects about a third of the light and passes the rest, eight times more than bare glass reflects.
:::

::: answer exr:fpi-filter-tilt
(b) \qty{529.1}{nm}. (c) $5.0^\circ$.
:::

::: solution exr:fpi-filter-tilt
(a) Snell's law gives $\sin\theta = n_\mathrm{eff}\sin\theta'$. So $\cos\theta' = \sqrt{1 - \sin^2\theta/n_\mathrm{eff}^2}$. Along the normal the peak lies at $\lambda_0 = 2n_\mathrm{eff}d/m$. At the angle, the same order lies at $\lambda = 2n_\mathrm{eff}d\cos\theta'/m = \lambda_0\cos\theta'$, which is the formula.

(b) $\sin^2 10^\circ = 0.03015$, and $0.03015/1.67^2 = 0.01081$. So $\lambda = \qty{532}{nm} \times \sqrt{0.98919} = \qty{529.1}{nm}$.

(c) The peak must move to $\qty{532}{nm} - \qty{0.74}{nm} = \qty{531.26}{nm}$. Then $1 - \sin^2\theta/1.67^2 = (531.26/532)^2 = 0.99722$. So $\sin^2\theta = 2.789 \times 0.00278 = 0.00775$, $\sin\theta = 0.0880$ and $\theta = 5.0^\circ$.

(d) Each ray of the cone has its own angle, from $0^\circ$ to $8^\circ$. Each angle moves the peak by its own amount, up to more than one width. The filter then passes the sum of all these peaks, a band wider than \qty{0.74}{nm} and with a lower top. A narrow filter must sit in a beam that is nearly parallel.
:::

::: answer exr:fpi-beetle-angle
(a) \qty{77.9}{nm} and \qty{88.3}{nm}, and \qty{1.66}{\micro m} in all. (b) 0.81 and 0.983. (c) \qty{475}{nm} and \qty{429}{nm}.
:::

::: solution exr:fpi-beetle-angle
(a) @eq:fpi-layers gives $\qty{530}{nm}/(4 \times 1.7) = \qty{77.9}{nm}$ and $\qty{530}{nm}/(4 \times 1.5) = \qty{88.3}{nm}$. A pair is \qty{166.3}{nm} thick, and ten pairs are \qty{1.66}{\micro m}, thinner than a hair by a factor of fifty.

(b) The ratio of indices is $1.7/1.5 = 1.1333$. For ten pairs, $Y_{10} = 1.56 \times (1.7/1.5)^{20} = 19.07$ and $R = (18.07/20.07)^2 = 0.81$. For twenty pairs, $Y_{20} = 1.56 \times (1.7/1.5)^{40} = 233.0$ and $R = (232.0/234.0)^2 = 0.983$. A small contrast of index needs many pairs.

(c) At $45^\circ$, $\sin^2\theta/1.6^2 = 0.500/2.56 = 0.1953$, so $\lambda = \qty{530}{nm} \times \sqrt{0.8047} = \qty{475}{nm}$. At $70^\circ$, $0.883/2.56 = 0.3449$, so $\lambda = \qty{530}{nm} \times \sqrt{0.6551} = \qty{429}{nm}$. The full calculation of @fig:fpi-beetle gives \qty{475}{nm} at $45^\circ$ too.

(d) Seen from above, the light meets the layers along the normal, and the shell reflects green. Seen from the side, it meets them at a slant, and the peak moves to blue. A paint makes its colour by absorbing the other colours. Its absorption does not depend on the angle, so a painted beetle looks the same green from every side.
:::

::: hint exr:fpi-beetle-angle
In (c), the angle in the formula is the angle of the light in air, measured from the normal to the layers.
:::
