---
title: Solutions
---

## Check yourself

::: answer chk:itf-two-sources
1. Quiet. $\Delta = \qty{3.95}{m} - \qty{3.20}{m} = \qty{0.75}{m} = 1.5\lambda$, which is $(n + \frac{1}{2})\lambda$ with $n = 1$.
2. The wavelength is halved, so by @eq:itf-far-angles $\sin\theta$ of each quiet direction is halved. The quiet directions move toward the perpendicular bisector, and there are about twice as many of them, because $|\Delta| \le d$ now holds about twice as many half wavelengths.
3. $I/I_1 = 4\cos^2(\pi/6) = 4 \times 3/4 = 3$.
4. Near the speakers the two distances differ, so the two amplitudes differ: each falls as $1/r$. The two waves cannot cancel fully, and the smallest intensity is $(\sqrt{I_1} - \sqrt{I_2})^2$, not zero. The ground also reflects some sound.
:::

::: answer chk:itf-coherence
1. Quiet. On the perpendicular bisector $\Delta = 0$, and with $\varphi_1 - \varphi_2 = \pi$ the phase difference is $\phi = \pi$.
2. $\qty{0.5}{s}$. The pattern moves past the point $|f_2 - f_1| = \qty{2}{Hz}$ times per second, so one cycle from loud to loud takes $1/(\qty{2}{Hz}) = \qty{0.5}{s}$.
3. Incoherent: $I_1 + I_1 = 2I_1$. Coherent and in phase: $4I_1$.
4. The light of each lamp comes from many atoms, and its phase changes at random, far faster than an eye can follow. The phases of the two lamps change without any relation, so the two lamps are incoherent, and by @eq:itf-incoherent their intensities add. The card splits one beam, so both parts carry the same changes of phase, and their phase difference stays fixed.
:::

::: answer chk:itf-many-sources
1. By @eq:itf-many-width, $\sin\theta = \lambda/(Nd) = \lambda/(10 \times \lambda/2) = 0.2$, so $\theta = \qty{11.5}{°}$. There is no second main beam, because the spacing $\lambda/2$ is shorter than one wavelength.
2. Each arrow points opposite to the one before it: right, left, right, left. The four arrows end where the first one started, so the sum is zero and the intensity is zero. @eq:itf-many-intensity agrees: $\sin^2(2\pi) = 0$ while $\sin^2(\pi/2) = 1$.
3. Change the sign of the phase step $\phi_0$: delay the sources at the other end of the line most. By @eq:itf-steer, $\sin\theta_0$ then changes sign.
4. From the other directions. The mean of @eq:itf-many-intensity over one period of $\phi$ is $8 I_1$, the sum of the intensities of the eight sources. Interference takes intensity from the directions between the main peaks and puts it into the narrow main peaks.
:::

::: answer chk:itf-diffraction
1. By @eq:itf-gap-zero, $\sin\theta = \lambda/a = 1/4$, so $\theta = \qty{14.5}{°}$ on each side.
2. The wavelengths of speech are from a few centimetres to a few metres, comparable with the width of a door, so the sound spreads into the whole room. The wavelength of light, about $\qty{0.5}{\mu m}$, is about a million times smaller than the door, so light goes through in straight lines and makes a sharp shadow.
3. For small angles the central band is $2L\lambda/a$ wide, so it gets twice as wide.
4. In an infinitely wide plane wavefront, the wavelets of all the points arrive in phase only straight ahead. To the side they arrive with all phases and cancel. Their envelope is a plane that moves straight on. This is the case $a \to \infty$ of @eq:itf-gap-zero, which gives a spread $\lambda/a \to 0$.
:::

## Problems

::: answer exr:itf-ripple-speed
(a) $\lambda = \qty{2.34}{cm}$. (b) $v = \qty{0.234}{m/s}$. (c) Two on each side, at $\qty{17}{°}$ and $\qty{61}{°}$.
:::

::: solution exr:itf-ripple-speed
(a) The first still line far away has $\Delta = \lambda/2$, so by @eq:itf-far-angles $\sin\theta = \lambda/(2d)$, and $\lambda = 2d\sin\theta = 2(\qty{4.0}{cm})\sin 17^\circ = \qty{2.34}{cm}$. (b) $v = f\lambda = (\qty{10.0}{Hz})(\qty{0.0234}{m}) = \qty{0.234}{m/s}$. This is close to the speed of ripples of $\qty{10}{Hz}$ on clean water from the dispersion relation of Chapter 10, about $\qty{0.24}{m/s}$. (c) The still lines have $\sin\theta = (n + \frac{1}{2})\lambda/d$, with $\lambda/d = 0.585$. For $n = 0$, $\sin\theta = 0.292$, $\theta = \qty{17}{°}$. For $n = 1$, $\sin\theta = 0.878$, $\theta = \qty{61}{°}$. For $n = 2$, $\sin\theta = 1.46$, which no angle has. So there are two still lines on each side.
:::

::: answer exr:itf-hyperbola-equation
(d) The curve crosses $S_1 S_2$ at $(0, \Delta/2)$, where $r_1 = (d - \Delta)/2$ and $r_2 = (d + \Delta)/2$.
:::

::: solution exr:itf-hyperbola-equation
(a) $r_2^2 - r_1^2 = x^2 + (y + d/2)^2 - x^2 - (y - d/2)^2 = 2yd$. (b) With $r_2 = r_1 + \Delta$, $r_2^2 - r_1^2 = 2r_1\Delta + \Delta^2$. Set this equal to $2yd$: $r_1 = (2yd - \Delta^2)/(2\Delta)$. A distance is positive, and $\Delta > 0$, so $2yd > \Delta^2$, and $y > \Delta^2/(2d) > 0$. The curve lies on the side of $S_1$. (c) Square (b) and set it equal to $x^2 + y^2 - yd + d^2/4$:
$$ x^2 + y^2 - yd + \frac{d^2}{4} = \frac{y^2d^2}{\Delta^2} - yd + \frac{\Delta^2}{4}. $$
The terms $-yd$ cancel. Collect the terms: $y^2(d^2 - \Delta^2)/\Delta^2 - x^2 = (d^2 - \Delta^2)/4$. Divide by $(d^2 - \Delta^2)/4$ to get @eq:itf-hyperbola. (d) At $x = 0$, @eq:itf-hyperbola gives $y = \Delta/2$. Then $r_1 = d/2 - \Delta/2$ and $r_2 = d/2 + \Delta/2$, and $r_2 - r_1 = \Delta$.
:::

::: answer exr:itf-stage-seat
(a) $\Delta = \qty{1.165}{m}$. (b) $\qty{147}{Hz}$, $\qty{442}{Hz}$ and $\qty{736}{Hz}$. (c) $\qty{1.187}{m}$, $\qty{1.9}{%}$ too large. (d) $0.0030$ of the intensity of L.
:::

::: solution exr:itf-stage-seat
(a) The seat is $\qty{1.0}{m}$ across from L and $\qty{7.0}{m}$ across from R. So $r_\mathrm{L} = \sqrt{(\qty{20}{m})^2 + (\qty{1.0}{m})^2} = \qty{20.025}{m}$ and $r_\mathrm{R} = \sqrt{(\qty{20}{m})^2 + (\qty{7.0}{m})^2} = \qty{21.190}{m}$, and $\Delta = r_\mathrm{R} - r_\mathrm{L} = \qty{1.165}{m}$. (b) Quiet needs $\Delta = (n + \frac{1}{2})\lambda$, so $f = (n + \frac{1}{2})v/\Delta = (n + \frac{1}{2})(\qty{294.4}{Hz})$: $\qty{147}{Hz}$, $\qty{442}{Hz}$ and $\qty{736}{Hz}$. The next, $\qty{1030}{Hz}$, is above $\qty{800}{Hz}$. (c) The distance from the centre is $r = \sqrt{(\qty{20}{m})^2 + (\qty{3.0}{m})^2} = \qty{20.22}{m}$, so $\sin\theta = 3.0/20.22 = 0.1484$ and $d\sin\theta = \qty{1.187}{m}$. This is $\qty{1.9}{%}$ too large, as $d^2\cos^2\theta/(8r^2) = 0.019$ predicts: the seat is only $2.5d$ from the stage. (d) $A_\mathrm{R}/A_\mathrm{L} = r_\mathrm{L}/r_\mathrm{R} = 0.945$. At a quiet tone the two waves are in opposite phase, and $I/I_\mathrm{L} = (1 - 0.945)^2 = 0.0030$, about 25 dB below L by itself. The two amplitudes differ, so the waves do not cancel fully. In a real hall the echoes fill the quiet places much more.
:::

::: answer exr:itf-unequal
(a) $\qty{0.436}{Pa}$. (b) $1.46$ times. (c) $\qty{0.50}{Pa}$ and $\qty{0.10}{Pa}$.
:::

::: solution exr:itf-unequal
(a) By the steps of @eq:itf-two-general, $A^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\phi = 0.09 + 0.04 + 2(0.30)(0.20)(0.5) = \qty{0.19}{Pa^2}$, so $A = \qty{0.436}{Pa}$. (b) The ratio of intensities is the ratio of the squares: $0.19/(0.09 + 0.04) = 0.19/0.13 = 1.46$. (c) The largest is $A_1 + A_2 = \qty{0.50}{Pa}$, at $\phi = 0$. The smallest is $A_1 - A_2 = \qty{0.10}{Pa}$, at $\phi = \pi$.
:::

::: answer exr:itf-energy-sphere
(c) $1 + \sin(kd)/(kd) = 0.991$, with $kd = 12.46$. (d) Each source pushes against the pressure of the other, so the sources do more work.
:::

::: hint exr:itf-energy-sphere
(a) In space the direction makes the angle $90^\circ - \theta$ with the line $S_1 S_2$. The area of a band of a sphere between $u$ and $u + \mathrm{d}u$ is $2\pi r^2\,\mathrm{d}u$, the same for each $u$. (b) Integrate $I = 2I_1[1 + \cos(kdu)]$ over the sphere, with $4\pi r^2 I_1 = P_1$. (c) $k = 2\pi/\lambda$ with $\lambda = \qty{0.5044}{m}$ and $d = \qty{1.00}{m}$. (d) When $d \ll \lambda$, the two sources act as one source of twice the amplitude, which gives four times the power. A speaker cone that moves with a given speed does work against the pressure at its face. The wave of the other source adds to this pressure, in phase with the motion, so each amplifier sends more power into the speaker [@pierce2019].
:::

::: answer exr:itf-reversed-bass
(a) Swapped: $0$, $0.78$ and $2.52$. Right wiring: $4$, $3.22$ and $1.48$. (b) $d = 11.7\lambda$; the mean stays $2I_1$. (c) For the bass, $d < \lambda/2$, so the swap makes the sound weak in most directions.
:::

::: solution exr:itf-reversed-bass
(a) $\lambda = (\qty{343}{m/s})/(\qty{50}{Hz}) = \qty{6.86}{m}$, so $kd = 2\pi(2.0)/6.86 = 1.832$. With the wires swapped, $\phi = kd\sin\theta + \pi$, and $I/I_1 = 2 - 2\cos(kd\sin\theta)$. At $\theta = 0$, $I/I_1 = 0$. At $\qty{30}{°}$, $kd\sin\theta = 0.916$ and $I/I_1 = 2 - 2(0.609) = 0.78$. At $\qty{90}{°}$, $I/I_1 = 2 - 2\cos 1.832 = 2 + 2(0.258) = 2.52$. With the right wiring, $I/I_1 = 2 + 2\cos(kd\sin\theta)$: $4$, $3.22$ and $1.48$. (b) $\lambda = \qty{0.1715}{m}$, so $d/\lambda = 11.7$. The pattern has many loud and quiet lines. The swap moves each line by half a spacing, but over a range of directions that holds many lines the mean stays $2I_1$. (c) For the bass the listener in front of the speakers sits near $\theta = 0$, where the swapped pair cancels. The mean over all directions also falls, because $|\phi - \pi| < \qty{1.9}{rad}$ in every direction. For the treble only the place of the lines changes. A room with hard walls changes the numbers, but the loss of bass stays.
:::

::: answer exr:itf-phone-clocks
(a) $\qty{0.10}{Hz}$. (b) 50 parts per million. (c) $\qty{10}{mPa}$ and $\qty{8}{mPa}$. (e) $\qty{1}{s}$.
:::

::: solution exr:itf-phone-clocks
(a) The minima are at $4$, $14$, $24$, $34$, $44$ and $\qty{54}{s}$, $\qty{10}{s}$ apart. The phase difference grows by one turn in $\qty{10}{s}$, so by @eq:itf-two-tones $|f_2 - f_1| = 1/(\qty{10}{s}) = \qty{0.10}{Hz}$. (b) $(\qty{0.10}{Hz})/(\qty{2000}{Hz}) = 5.0 \times 10^{-5}$, or 50 parts per million. (c) The largest amplitude is $A_1 + A_2 = \qty{18}{mPa}$ and the smallest is $A_1 - A_2 = \qty{2}{mPa}$. So $A_1 = \qty{10}{mPa}$ and $A_2 = \qty{8}{mPa}$. (d) The size of the sum is $|A_1 + A_2e^{i\phi}|$. Near $\phi = 0$ it changes only as $\phi^2$, so the maxima are broad. Near $\phi = \pi$ the two arrows almost cancel, and a small turn of the second arrow changes their small sum by a large fraction, so the minima are sharp. (e) A tenth of a cycle of $\qty{10}{s}$ is $\qty{1}{s}$.
:::

::: answer exr:itf-two-fans
(a) $\qty{8.0e-6}{W/m^2}$, 2.0 dB above the louder fan. (b) $\qty{1.57e-5}{W/m^2}$ and $\qty{2.5e-7}{W/m^2}$.
:::

::: solution exr:itf-two-fans
(a) By @eq:itf-incoherent the intensities add: $\qty{3.0e-6}{W/m^2} + \qty{5.0e-6}{W/m^2} = \qty{8.0e-6}{W/m^2}$. This is $10\log_{10}(8.0/5.0) = 2.0$ dB above the louder fan. (b) By @eq:itf-two-general the largest is $(\sqrt{3.0} + \sqrt{5.0})^2 \times \qty{1e-6}{W/m^2} = \qty{1.57e-5}{W/m^2}$, and the smallest is $(\sqrt{5.0} - \sqrt{3.0})^2 \times \qty{1e-6}{W/m^2} = \qty{2.5e-7}{W/m^2}$.
:::

::: answer exr:itf-partial-coherence
(c) Contrast $0.637$; $I/I_1$ from $0.73$ to $3.27$. (d) $\chi_\mathrm{m} \to 0$: contrast 1, the coherent pattern. $\chi_\mathrm{m} = \pi$: contrast 0, the intensities add.
:::

::: hint exr:itf-partial-coherence
(a) Take the mean of $\cos(\phi_P + \chi) = \cos\phi_P\cos\chi - \sin\phi_P\sin\chi$. The mean of $\sin\chi$ over a range symmetric about zero is zero, and the mean of $\cos\chi$ is $\sin\chi_\mathrm{m}/\chi_\mathrm{m}$. (b) The largest and smallest values of $\langle I\rangle$ come at $\cos\phi_P = \pm 1$. (c) $\sin(\pi/2)/(\pi/2) = 2/\pi = 0.637$. (d) $\sin\chi_\mathrm{m}/\chi_\mathrm{m} \to 1$ as $\chi_\mathrm{m} \to 0$, and $\sin\pi = 0$.
:::

::: answer exr:itf-three-phasors
(a) $I = I_1(1 + 2\cos\phi)^2$. (b) $\phi = 2\pi/3$ and $\phi = 4\pi/3$. (c) $I = I_1$, which is $1/9$ of the main peak $9 I_1$.
:::

::: solution exr:itf-three-phasors
(a) Take the complex amplitude of the middle source as $A_1$. The first source is then ahead by $\phi$ and the third is behind by $\phi$, so the sum is $A_1(e^{i\phi} + 1 + e^{-i\phi}) = A_1(1 + 2\cos\phi)$. This is a real number: the sum points along the middle arrow, as @fig:itf-exr-three-phasors shows. The intensity is proportional to its square, so $I = I_1(1 + 2\cos\phi)^2$. (b) $I = 0$ where $\cos\phi = -1/2$, that is at $\phi = 2\pi/3$ and $\phi = 4\pi/3$. At $\phi = 2\pi/3$ the three arrows form an equilateral triangle. (c) At $\phi = \pi$, $1 + 2\cos\pi = -1$, so $I = I_1$. The main peak at $\phi = 0$ has $I = 9I_1$, so the side peak is $1/9$ of it. (d) For $N = 3$, @eq:itf-many-intensity gives $I_1\sin^2(3\phi/2)/\sin^2(\phi/2)$. With $\sin 3x = \sin x\,(3 - 4\sin^2 x)$ and $x = \phi/2$, the fraction is $(3 - 4\sin^2(\phi/2))^2$. Since $4\sin^2(\phi/2) = 2 - 2\cos\phi$, this is $(1 + 2\cos\phi)^2$.
:::

::: answer exr:itf-column-speaker
(a) $\theta = \qty{22.4}{°}$. (b) Above $\qty{2.29}{kHz}$. (c) At $\qty{34.9}{°}$ above and below the horizontal.
:::

::: solution exr:itf-column-speaker
(a) The wavelength is $\lambda = v/f = \qty{0.343}{m}$. By @eq:itf-many-width, $\sin\theta = \lambda/(Nd) = \qty{0.343}{m}/(6 \times \qty{0.15}{m}) = 0.381$, so $\theta = \qty{22.4}{°}$. (b) A second main beam needs $\lambda/d \le 1$, that is $\lambda \le d$. So $f \ge v/d = (\qty{343}{m/s})/(\qty{0.15}{m}) = \qty{2.29}{kHz}$. (c) At $\qty{4.0}{kHz}$, $\lambda = \qty{0.08575}{m}$, and the second main peak is at $\sin\theta = \lambda/d = 0.08575/0.15 = 0.572$, so $\theta = \qty{34.9}{°}$ above and below the horizontal. These beams are as strong as the main beam. They send the high notes to the ceiling and to the floor, and the echoes blur the speech. The column was built to prevent exactly this.
:::

::: answer exr:itf-five-g-panel
(a) $d = \qty{4.59}{cm}$. (b) 16 antennas.
:::

::: solution exr:itf-five-g-panel
(a) The wavelength is $\lambda = c/f = \const{c}/(\qty{3.5e9}{Hz}) = \qty{0.0857}{m}$. By @eq:itf-grating with $\theta_0 = \qty{60}{°}$, $d < \lambda/(1 + \sin\qty{60}{°}) = \qty{0.0857}{m}/1.866 = \qty{0.0459}{m}$. So the largest spacing is $\qty{4.59}{cm}$. (b) By @eq:itf-many-width, the first zero is at $\sin\theta = \lambda/(Nd)$. It is less than $\qty{7}{°}$ from the beam when $\lambda/(Nd) < \sin\qty{7}{°} = 0.1219$, that is when $N > \lambda/(d\sin\qty{7}{°}) = \qty{0.0857}{m}/(\qty{0.045}{m} \times 0.1219) = 15.6$. So the row needs 16 antennas. It is then $16 \times \qty{4.5}{cm} = \qty{72}{cm}$ long, and its first zero is at $\sin\theta = 0.0857/0.72 = 0.119$, $\theta = \qty{6.8}{°}$.
:::

::: answer exr:itf-phase-vs-delay
(a) $\phi_0 = \qty{1.766}{rad}$. (b) The beam moves to $\qty{18.7}{°}$, and a grating lobe appears at $\qty{55.3}{°}$ on the other side. (c) $\Delta t = \qty{187}{\mu s}$.
:::

::: solution exr:itf-phase-vs-delay
(a) At $\qty{1.5}{kHz}$, $\lambda = v/f = \qty{0.2287}{m}$ and $k = 2\pi/\lambda = \qty{27.48}{rad/m}$. By @eq:itf-steer, $\phi_0 = kd\sin\theta_0 = \qty{27.48}{rad/m} \times \qty{0.10}{m} \times 0.6428 = \qty{1.766}{rad}$. (b) At $\qty{3.0}{kHz}$ the wave number is twice as large, $k = \qty{54.95}{rad/m}$. With the same $\phi_0$, $\sin\theta_0 = \phi_0/(kd) = 1.766/(54.95 \times 0.10) = 0.3214$, so the beam goes to $\qty{18.7}{°}$. The wavelength is now $\lambda = \qty{0.1143}{m}$. A grating lobe is at $\sin\theta = \sin\theta_0 - \lambda/d = 0.3214 - 1.143 = -0.822$, that is at $\qty{55.3}{°}$ on the other side of the bisector. (c) By the text, $\Delta t = d\sin\theta_0/v = \qty{0.10}{m} \times 0.6428/(\qty{343}{m/s}) = \qty{187}{\mu s}$. A time delay $\Delta t$ is the phase step $\phi_0 = \omega\Delta t$ at the angular frequency $\omega$, and $k = \omega/v$. So $\sin\theta_0 = \phi_0/(kd) = v\Delta t/d$, which does not depend on $\omega$. The beam stays at $\qty{40}{°}$ for every frequency. At $\qty{3.0}{kHz}$ this array still has a grating lobe, at $\sin\theta = 0.6428 - 1.143 = -0.500$, that is $\qty{30.0}{°}$ on the other side, because $d$ is larger than $\lambda/(1 + \sin\qty{40}{°}) = \qty{0.0696}{m}$.
:::

::: answer exr:itf-array-energy
The mean is $N I_1$.
:::

::: hint exr:itf-array-energy
Write $I/I_1 = |\sum_j e^{-ij\phi}|^2$ as the product of the sum and its complex conjugate, a double sum over $j$ and $l$ of $e^{-i(j - l)\phi}$. Over one period of $\phi$, the mean of $e^{-im\phi}$ is zero for every integer $m \neq 0$, and 1 for $m = 0$. Count the terms with $j = l$. For the words: compare the total power of the $N$ sources with the power that one source sends, and say where the main peak takes its power from.
:::

::: answer exr:itf-ripple-gap
(a) $a = \qty{1.0}{cm}$: no zero. $a = \qty{3.0}{cm}$: $\qty{30.0}{°}$. $a = \qty{6.0}{cm}$: $\qty{14.5}{°}$. (b) Beyond about $\qty{0.67}{cm}$, $\qty{6.0}{cm}$ and $\qty{24}{cm}$. (c) The gap of $\qty{1.0}{cm}$.
:::

::: solution exr:itf-ripple-gap
(a) By @eq:itf-gap-zero, $\sin\theta = \lambda/a$. For $a = \qty{1.0}{cm}$, $\lambda/a = 1.5$, which is larger than 1, so there is no zero. For $a = \qty{3.0}{cm}$, $\lambda/a = 0.50$ and $\theta = \qty{30.0}{°}$. For $a = \qty{6.0}{cm}$, $\lambda/a = 0.25$ and $\theta = \qty{14.5}{°}$. (b) The far pattern forms beyond about $a^2/\lambda$: $(\qty{1.0}{cm})^2/\qty{1.5}{cm} = \qty{0.67}{cm}$, $(\qty{3.0}{cm})^2/\qty{1.5}{cm} = \qty{6.0}{cm}$ and $(\qty{6.0}{cm})^2/\qty{1.5}{cm} = \qty{24}{cm}$. (c) The gap of $\qty{1.0}{cm}$ is narrower than one wavelength. Behind it the crests are half circles centred on the gap, as if a small source sat in the gap.
:::

::: answer exr:itf-foil-slit
(a) $a = \qty{0.15}{mm}$. (b) $a^2/\lambda = \qty{3.5}{cm}$, much less than $\qty{3.0}{m}$.
:::

::: solution exr:itf-foil-slit
(a) The dark places are $\qty{13}{mm}$ on each side of the middle. So $\tan\theta = \qty{13}{mm}/\qty{3.0}{m} = 0.00433$. For this small angle $\sin\theta \approx \tan\theta$. By @eq:itf-gap-zero, $a = \lambda/\sin\theta = \qty{650}{nm}/0.00433 = \qty{0.150}{mm}$. (b) $a^2/\lambda = (\qty{0.150}{mm})^2/\qty{650}{nm} = \qty{3.5}{cm}$. The wall is about 90 times farther away than this, so it is in the far region.
:::

::: answer exr:itf-radio-hill
(a) About $\qty{80}{m}$. (b) About $\qty{13}{m}$. FM radio serves the valley better.
:::

::: solution exr:itf-radio-hill
(a) For FM radio, $\lambda = c/f = \const{c}/(\qty{100e6}{Hz}) = \qty{3.00}{m}$, and $\sqrt{\lambda L} = \sqrt{\qty{3.00}{m} \times \qty{2000}{m}} = \qty{77}{m}$. (b) For 5G, $\lambda = \const{c}/(\qty{3.5e9}{Hz}) = \qty{0.0857}{m}$, and $\sqrt{\lambda L} = \sqrt{\qty{0.0857}{m} \times \qty{2000}{m}} = \qty{13}{m}$. The FM signal still arrives some tens of metres below the straight rays, so it reaches houses low in the valley. The 5G signal fades out about $\qty{13}{m}$ below the rays, about 6 times less deep. These are estimates of the scale only: the signal falls gradually below the rays, and the ground and the buildings reflect the waves. Mobile networks use more transmitters for this reason, and FM stations cover hilly land from fewer sites.
:::

::: answer exr:itf-gap-halfwidth
(a) $\sin\theta = 0.443\,\lambda/a$. (b) $\theta = \qty{5.45}{°}$, close to $\qty{5.5}{°}$.
:::

::: hint exr:itf-gap-halfwidth
(a) Put $x = \Phi/2$. Half power means $\sin x/x = 1/\sqrt{2}$. The root between 0 and $\pi$ is $x = 1.392$. Then use $\Phi = ka\sin\theta = 2\pi(a/\lambda)\sin\theta$. (b) Use the result of (a) with $a = Nd$. For the agreement, look at the phase step near the beam: it is small, so the eight arrows lie close to a smooth arc, as the many short arrows of a gap do.
:::

::: answer exr:itf-lab-thermometer
(a) $\qty{15}{°C}$, with an uncertainty of $\qty{7}{°C}$. (b) Yes: $\qty{20}{°C}$ lies inside the range from 8 to $\qty{22}{°C}$. (c) To about $\qty{1}{mm}$. This is not enough: the positions and $L$ by themselves give about $\qty{2}{°C}$.
:::

::: solution exr:itf-lab-thermometer
(a) The speed is $\qty{9}{m/s}$ above $\qty{331}{m/s}$, and each degree adds $\qty{0.60}{m/s}$, so the temperature is $9/0.60 = 15$ degrees above $\qty{0}{°C}$, that is $\qty{15}{°C}$. The uncertainty of $\qty{4}{m/s}$ gives $4/0.60 = 6.7$ degrees, so about $\qty{7}{°C}$. (b) The range is from 8 to $\qty{22}{°C}$, and $\qty{20}{°C}$ lies inside it. The two values agree. (c) One degree is $\qty{0.60}{m/s}$, so $v$ must be known to $\qty{0.60}{m/s}$, and $\lambda = v/f$ to $\qty{0.60}{m/s}/\qty{2000}{Hz} = \qty{0.0003}{m}$. The part from $d$ is proportional to the error of $d$: $\qty{5}{mm} \times 0.0003/0.0017 = \qty{0.9}{mm}$. So $d$ must be known to about $\qty{1}{mm}$. But the positions and $L$ by themselves give $\qty{0.0006}{m}$ on $\lambda$, that is $(\qty{0.0006}{m})(\qty{2000}{Hz}) = \qty{1.2}{m/s}$ on $v$, or 2 degrees. So you must also measure the positions and $L$ better, or use more quiet places. The lab is a poor thermometer, but a good test of @eq:itf-loud-quiet.
:::

::: answer exr:itf-lab-reversed
(a) $\Delta = n\lambda$, with $n = 0, \pm 1, \pm 2$. (b) $y = 0$, $\qty{0.735}{m}$ and $\qty{1.893}{m}$. (c) Plot $\Delta$ against $n$ in place of $n + \frac{1}{2}$, with $n = 1$ and 2. The slope is again $\lambda$.
:::

::: solution exr:itf-lab-reversed
(a) Opposite phase adds $\pi$ to the phase difference of the two waves at each point. A crest of one wave then meets a trough of the other where the paths are equal, so the quiet places have $\Delta = n\lambda$ and the loud places $\Delta = (n + \frac{1}{2})\lambda$. The value of $|\Delta|$ is less than $d = 2.92\lambda$, so $n = 0, \pm 1, \pm 2$. (b) The quiet place with $n = 0$ is $O'$, at $y = 0$. For $n = 1$, $\Delta/2 = \qty{0.08575}{m}$, so $d^2/4 - \Delta^2/4 = \qty{0.0625}{m^2} - \qty{0.00735}{m^2} = \qty{0.05515}{m^2}$. With $x = L$ in @eq:itf-hyperbola,

$$ y = \frac{\Delta}{2}\sqrt{1 + \frac{L^2}{d^2/4 - \Delta^2/4}} = (\qty{0.08575}{m})\sqrt{1 + 72.53} = \qty{0.735}{m}. $$

For $n = 2$, $\Delta/2 = \qty{0.1715}{m}$, $d^2/4 - \Delta^2/4 = \qty{0.0625}{m^2} - \qty{0.02941}{m^2} = \qty{0.03309}{m^2}$, and $y = (\qty{0.1715}{m})\sqrt{1 + 120.9} = \qty{1.893}{m}$. (c) Use $n$ in place of $n + \frac{1}{2}$. The point at $O'$ has $\Delta = 0$ for every $\lambda$, so it does not help the fit. The best line through the origin has the slope $\lambda = \sum \Delta_n n/\sum n^2$, with $n = 1$ and 2.
:::

::: answer exr:itf-lab-low-tone
(a) $\qty{343}{Hz}$. (b) $\qty{393}{Hz}$. (c) $y = \qty{2.50}{m}$. The far-away rule gives $\qty{2.49}{m}$, $\qty{1}{cm}$ less.
:::

::: solution exr:itf-lab-low-tone
(a) A quiet line needs $\Delta = \lambda/2$ somewhere, and $\Delta$ is always less than $d$. So $\lambda/2 < d$, that is $f > v/(2d) = (\qty{343.0}{m/s})/(\qty{1.00}{m}) = \qty{343}{Hz}$. (b) On the rope, $\Delta$ is largest at the ends. By @eq:itf-lab-delta at $y = \qty{3.6}{m}$,

$$ \Delta = \sqrt{(\qty{2.00}{m})^2 + (\qty{3.85}{m})^2} - \sqrt{(\qty{2.00}{m})^2 + (\qty{3.35}{m})^2} = \qty{4.3385}{m} - \qty{3.9016}{m} = \qty{0.4369}{m}. $$

The quiet place reaches the end of the rope when $\lambda/2 = \qty{0.4369}{m}$, that is at $f = v/(2\Delta) = (\qty{343.0}{m/s})/(\qty{0.8738}{m}) = \qty{393}{Hz}$. (c) At $\qty{440}{Hz}$, $\lambda = \qty{0.7795}{m}$ and $\Delta = \lambda/2$, so $\Delta/2 = \qty{0.1949}{m}$ and $d^2/4 - \Delta^2/4 = \qty{0.0625}{m^2} - \qty{0.0380}{m^2} = \qty{0.0245}{m^2}$. By @eq:itf-hyperbola with $x = L$, $y = (\qty{0.1949}{m})\sqrt{1 + (\qty{4.00}{m^2})/(\qty{0.0245}{m^2})} = (\qty{0.1949}{m})(12.82) = \qty{2.50}{m}$. The far-away rule gives $\sin\theta = \lambda/(2d) = 0.7795$, so $\tan\theta = 0.7795/\sqrt{1 - 0.7795^2} = 1.245$ and $y = L\tan\theta = \qty{2.49}{m}$. The two differ by $\qty{1}{cm}$.
:::
