---
title: The Fabry-Pérot interferometer
---

The sharp peaks of @sec:fpi-many-beams make a fine tool for measuring light. In the 1890s Charles Fabry and Alfred Pérot held two silvered plates of glass parallel, a fixed distance apart. They looked at lamps through them. Each line of a lamp gave a set of thin bright rings, and two lines close in wavelength gave two sets [@fabry1899]. This section finds where the peaks fall, how narrow they are, and how close two lines may be before their rings merge.

A pair of parallel mirrors used in this way is a **Fabry-Pérot interferometer**. When the gap is fixed, by a spacer or by the two faces of one plate, it is often called an etalon. When one mirror moves, the instrument sweeps its peaks across a spectrum.

## The free spectral range

A peak lies where $\delta$ is a whole number of turns, $\delta = 2\pi m$. By @eq:fpi-delta this is the condition
$$ 2nd\cos\theta = m\lambda , $$ {#eq:fpi-peaks}
where the whole number $m$ is the order of the peak. Take the light along the normal, with $\theta = 0$, and write it with the frequency $\nu = c/\lambda$. The peaks then lie at $\nu_m = mc/(2nd)$, evenly spaced in frequency. The distance from one peak to the next is the **free spectral range**,
$$ \Delta\nu_\mathrm{FSR} = \frac{c}{2nd} . $$ {#eq:fpi-fsr}
It is the inverse of the time that light takes for one round trip in the gap. In wavelength the peaks are $\Delta\lambda_\mathrm{FSR} = \lambda^2/(2nd)$ apart, from $\Delta\lambda = \lambda^2\,\Delta\nu/c$.

Why is the range called free? Two lines that differ in frequency by exactly $\Delta\nu_\mathrm{FSR}$ give peaks at the same places, one order apart. An etalon cannot tell them apart. So it measures a spectrum without confusion only within one free spectral range.

::: example ex:fpi-etalon-5mm (An etalon of 5 mm)
Two mirrors stand \qty{5.00}{mm} apart in air. Find the free spectral range in frequency, and in wavelength near the yellow line of sodium at \qty{589.0}{nm}. Find also the order of the peak along the normal.

*Estimate.* A round trip of \qty{1}{cm} takes about \qty{33}{ps}, and the inverse of this is about \qty{30}{GHz}.

*Solution.* @eq:fpi-fsr with $n = 1$ gives
$$ \Delta\nu_\mathrm{FSR} = \frac{\qty{2.998e8}{m/s}}{2 \times \qty{5.00e-3}{m}} = \qty{30.0}{GHz} . $$
In wavelength, $\Delta\lambda_\mathrm{FSR} = (\qty{589.0e-9}{m})^2/\qty{0.0100}{m} = \qty{3.47e-11}{m}$, which is \qty{0.0347}{nm}. The order is $m = 2d/\lambda = \qty{0.0100}{m}/\qty{589.0e-9}{m} = 16\,978$.

*Check.* The light has the frequency $c/\lambda = \qty{509}{THz}$, and $16\,978 \times \qty{30.0}{GHz} = \qty{509}{THz}$.
:::

## The finesse

The peaks are $2\pi$ apart in $\delta$, and each is $\varepsilon = 4/\sqrt{F}$ wide (@eq:fpi-width). Their ratio is the **finesse**,
$$ \mathcal{F} = \frac{2\pi}{\varepsilon} = \frac{\pi\sqrt{F}}{2} = \frac{\pi\sqrt{R}}{1 - R} . $$ {#eq:fpi-finesse}
The finesse tells how many peak widths fit into one free spectral range. So in frequency each peak has the full width
$$ \delta\nu = \frac{\Delta\nu_\mathrm{FSR}}{\mathcal{F}} . $$ {#eq:fpi-peak-width}
The finesse also counts the beams. For $R$ near 1, $\mathcal{F}/\pi$ is close to $1/(1 - R)$, the number of beams that count in the spiral of @fig:fpi-phasors. The finesse depends only on the mirrors. A longer gap gives narrower peaks, but they also come closer together, by the same factor.

::: example ex:fpi-finesse-95 (Mirrors of 95 percent)
The mirrors of the etalon of @ex:fpi-etalon-5mm reflect 95 percent and absorb nothing. Find the coefficient of finesse, the finesse, and the width of a peak in frequency.

*Estimate.* One beam in twenty is lost at each round trip, so about twenty beams count, and the finesse is near $20\pi \approx 60$.

*Solution.* @eq:fpi-airy gives $F = 4 \times 0.95/0.05^2 = 1520$. @eq:fpi-finesse gives
$$ \mathcal{F} = \frac{\pi\sqrt{0.95}}{1 - 0.95} = 61.2 . $$
The width of a peak is $\delta\nu = \qty{30.0}{GHz}/61.2 = \qty{0.49}{GHz}$.

*Check.* The form $\pi\sqrt{F}/2 = \pi \times 38.99/2 = 61.2$ agrees.
:::

@fig:fpi-fsr-width draws the transmission of this etalon against the frequency. Real plates are never perfectly flat. A bump changes the gap, so the peaks of different parts of the plate fall at slightly different places. Plates flat to a hundredth of a wavelength limit the finesse to about 50, whatever the coating. So good etalons are polished flat to a few nanometres.

::: figure fig:fpi-fsr-width {fig=e3-09-fsr-width width=1}
The transmission of the etalon of @ex:fpi-finesse-95, with $d = \qty{5.00}{mm}$ and $R = 0.95$, against the frequency measured from one peak. (a) Three peaks, \qty{30.0}{GHz} apart. (b) One peak, drawn ten times wider: its full width at half height is \qty{0.49}{GHz}, a 61st of the free spectral range.
:::

## Resolving power

Two lines of nearly equal wavelength each make their own peaks. Their irradiances add, since light of two frequencies does not interfere on the average (@sec:coh-temporal). When are the two peaks seen as two? A common rule asks that their centres be at least one peak width apart. @fig:fpi-resolved (a) shows that the sum then has a dip between them.

Two lines of the same order $m$ have their peaks at $\nu = m\,\Delta\nu_\mathrm{FSR}$. So the smallest difference of frequency that the etalon resolves, compared with the frequency itself, is
$$ \frac{\delta\nu}{\nu} = \frac{\Delta\nu_\mathrm{FSR}/\mathcal{F}}{m\,\Delta\nu_\mathrm{FSR}} = \frac{1}{m\mathcal{F}} . $$
The same ratio holds in wavelength. The resolving power is
$$ \frac{\lambda}{\delta\lambda} = m\mathcal{F} . $$ {#eq:fpi-resolving}
A wide gap gives a high order, and good mirrors give a high finesse. Both raise the resolving power.

::: figure fig:fpi-resolved {fig=e3-09-resolved width=1}
Two close lines through the etalon of @ex:fpi-finesse-95. (a) Two equal lines, half a peak width apart and one peak width apart. Each line is drawn dashed, and their sum solid. At half a width the sum shows one hump, and at one width it shows a dip between two peaks. (b) The red line of cadmium at \qty{643.8}{nm} in a magnetic field of \qty{0.50}{T}. It splits into three lines \qty{7.0}{GHz} apart, seen across the field, with the middle one twice as strong as the outer ones. The dashed curve is the line with no field.
:::

::: example ex:fpi-zeeman (Splitting a line in a magnetic field)
In a magnetic field $B$, the red line of cadmium splits into three. The outer two move by $\Delta\nu = eB/(4\pi m_\mathrm{e})$ in frequency, which is \qty{14.0}{GHz} for each tesla. Find the resolving power of the etalon of @ex:fpi-finesse-95 near this line, and the smallest $\delta\lambda$ that it resolves. Decide whether it shows the split of the line in a field of \qty{0.50}{T}.

*Estimate.* The order is near $16\,000$ and the finesse near 60, so the resolving power is about one million.

*Solution.* At \qty{643.8}{nm} the order is $m = \qty{0.0100}{m}/\qty{643.8e-9}{m} = 15\,533$. @eq:fpi-resolving gives $m\mathcal{F} = 15\,533 \times 61.2 = 9.5 \times 10^5$, so $\delta\lambda = \qty{643.8}{nm}/(9.5 \times 10^5) = \qty{0.68}{pm}$. In the field the lines are $\Delta\nu = \qty{14.0}{GHz/T} \times \qty{0.50}{T} = \qty{7.0}{GHz}$ apart. In wavelength this is
$$ \Delta\lambda = \frac{\lambda^2\,\Delta\nu}{c} = \frac{(\qty{643.8e-9}{m})^2 \times \qty{7.0e9}{Hz}}{\qty{2.998e8}{m/s}} = \qty{9.7}{pm} , $$
fourteen times the smallest $\delta\lambda$. The three lines span \qty{14}{GHz}, less than the free spectral range of \qty{30.0}{GHz}, so they do not overlap with the next order. The etalon shows them as three separate peaks, as in @fig:fpi-resolved (b).

*Check.* The ratio $\lambda/\Delta\lambda = 643.8/0.0097 = 66\,500$. A spectrometer needs at least this resolving power to see the split. The etalon has about fourteen times more.
:::

The free spectral range also sets a limit. The two yellow lines of sodium are \qty{0.597}{nm} apart (@sec:coh-fourier-spectroscopy), more than 17 free spectral ranges of the \qty{5}{mm} etalon. Their peaks interleave, and the etalon gives their difference only up to a whole number of free spectral ranges. A coarser instrument, such as the grating of Chapter 12, must give the rough value first.

## Rings

A lamp sends light through the etalon at many angles. A lens of focal length $f$ stands behind the etalon. It brings all the light that leaves at the angle $\theta$ to one circle of its focal plane, of radius $r = f\theta$ (@fig:fpi-rings (a)). By @eq:fpi-peaks each order $m$ is bright on its own circle. So a lamp that fills many angles gives a set of thin bright rings, the rings that Fabry and Pérot saw.

::: figure fig:fpi-rings {fig=e3-09-rings width=1}
The rings of an etalon. (a) The set-up: light from a broad lamp crosses the etalon at many angles. A lens of focal length $f$ brings the light that leaves at the angle $\theta$ to a circle of radius $f\theta$ on a screen. (b) The rings computed for one line at \qty{589.0}{nm}, with $d = \qty{5.00}{mm}$, $R = 0.90$ and $f = \qty{200}{mm}$. The centre has the excess $q = 0.30$ of an order.
:::

::: derivation der:fpi-rings (The radii of the rings)
Take an air gap, $n = 1$, so the angle in the gap is the angle outside. At the centre, $\theta = 0$, the order is $m_0 = 2d/\lambda$, which is in general not a whole number. Write $m_0 = m_1 + q$, where $m_1$ is the largest whole number below $m_0$ and $q$ is the excess, from 0 to 1. The order falls as $\theta$ grows, so the first bright ring has the order $m_1$, the second $m_1 - 1$, and the $p$-th the order $m_p = m_1 - (p - 1)$.

The angles are small, so $\cos\theta \approx 1 - \theta^2/2$. @eq:fpi-peaks becomes $m_0(1 - \theta_p^2/2) = m_p$. So $\theta_p^2 = 2(m_0 - m_p)/m_0 = 2(p - 1 + q)/m_0$. With $2/m_0 = \lambda/d$ and $r_p = f\theta_p$,
$$ r_p^2 = \frac{f^2\lambda}{d}\,(p - 1 + q) , \qquad p = 1, 2, 3, \ldots $$ {#eq:fpi-rings}
:::

The square of the radius grows by the same step $f^2\lambda/d$ from each ring to the next. So the rings crowd together farther out, as Newton's rings do (@eq:ifr-newton-rings). A plot of $r_p^2$ against $p$ is a straight line. Its slope gives $\lambda/d$, and the point where it meets $p = 1$ gives the excess $q$ at the centre. A Michelson interferometer also makes rings (@sec:ifr-michelson). Its rings follow two-beam fringes, wide and soft, while those of a good etalon are thin lines on a dark ground.

The step is $(\qty{0.200}{m})^2 \times \qty{589.0e-9}{m}/\qty{5.00e-3}{m} = \qty{4.71}{mm^2}$. With $q = 0.30$ the first three rings have the radii 1.19, 2.47 and \qty{3.29}{mm}. A second line of a slightly different wavelength has another excess, so its rings fall between these. Comparing the two sets of rings is how Fabry and Pérot measured the ratio of two wavelengths.

::: check chk:fpi-etalon
1. Find the free spectral range of a solid etalon of glass, \qty{2.0}{mm} thick with $n = 1.52$, in frequency.
2. Mirrors that absorb nothing reflect 90 percent. Find the finesse.
3. Does a longer gap raise the finesse, the resolving power, both or neither?
4. An etalon has a finesse of 30, and its peaks are \qty{10}{GHz} apart. Find the width of a peak.
5. In @eq:fpi-rings, the step $f^2\lambda/d$ is \qty{4.0}{mm^2}. The first ring has $r_1^2 = \qty{1.0}{mm^2}$. Find $q$ and the radius of the third ring.
:::
