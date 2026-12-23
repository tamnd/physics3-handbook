---
title: Solutions
---

## Check yourself

::: answer chk:xry-xrays
1. By @eq:xry-lmin-pm, $\lambda_\mathrm{min} = \qty{1239.84}{pm}/50 = \qty{24.80}{pm}$. Kramers' model puts the peak at $\frac{3}{2}\lambda_\mathrm{min} = \qty{37.20}{pm}$. A real tube has its peak a little shorter, because the target and the window absorb the long wavelengths.
2. The copper tube has the K lines of copper: the electrons bring $\qty{20}{keV}$, more than the $\qty{8.98}{keV}$ of the K edge. The molybdenum tube has no K lines, because its K edge is at $\qty{20.0}{keV}$, and an electron needs more than that energy.
3. The electron that fills the hole comes from the L shell, where it was bound too. The photon takes the difference $E_\mathrm{L} - E_\mathrm{K}$, which is less than the energy $0 - E_\mathrm{K}$ that removes a K electron from the atom.
:::

::: answer chk:xry-bragg
1. $\sin\theta = 0.154/(2 \times 0.200) = 0.385$, so $\theta = \qty{22.64}{°}$, and the beam turns through $2\theta = \qty{45.29}{°}$.
2. She puts $90° - \theta$ in place of $\theta$. For a reflection with $\theta < 45°$, which is the usual case, $\sin(90° - \theta) = \cos\theta$ is larger than $\sin\theta$, so her wavelength is too long. For $\theta > 45°$ it is too short.
3. Bragg's law needs $n\lambda \leq 2d$, about $\qty{0.56}{nm}$ for rock salt. Red light, near $\qty{650}{nm}$, is more than a thousand times longer, so no angle obeys the law.
:::

::: answer chk:xry-moseley
1. $E = \qty{10.2043}{eV} \times 27^2 = \qty{7439}{eV}$, which is $\qty{7.44}{keV}$. The NIST mean is $\qty{7.47}{keV}$.
2. $(Z - 1)^2 = 17440/10.2043 = 1709.1$, so $Z - 1 = 41.34$ and $Z = 42.3$. The nearest whole number is 42, molybdenum. The fraction 0.3 is larger than for chromium in @ex:xry-identify, because the law is less good at large $Z$.
3. With the order of the weights, $\sqrt{\nu}$ would step down from one element to the next. Every other step goes up by the same amount. In the order of the chemistry, every step is regular. The spectrum follows a whole number that the weight does not give: the charge of the nucleus.
:::

::: answer chk:xry-shift
1. By @eq:xry-compton, $\Delta\lambda = \qty{2.4263}{pm} \times (1 - 0.5) = \qty{1.2132}{pm}$ at $60°$, and $\qty{2.4263}{pm} \times 2 = \qty{4.8526}{pm}$ at $180°$.
2. Here $\varepsilon = 100/510.999 = 0.19570$ and $1 - \cos 90° = 1$. By @eq:xry-recoil, $K = \qty{100}{keV} \times 0.19570/1.19570 = \qty{16.37}{keV}$.
3. The shift comes from the balance of energy and momentum with the electron. It holds the mass of the electron and the angle, not the wavelength. A shorter wavelength has the same shift added, so the shift is a larger part of it.
:::

::: answer chk:xry-data
1. $\theta_\mathrm{B} = 6.7033°$ and $\theta_\mathrm{B}' = 6.9317°$, so $\lambda' = \qty{71.07}{pm} \times \sin(6.9317°)/\sin(6.7033°) = \qty{73.479}{pm}$, a shift of $\qty{2.409}{pm}$.
2. Both peaks reflect from the same crystal in the same order, so @eq:xry-ratio holds only the ratio of the two sines, and $d$ cancels.
3. In that theory the recoil electron and the scattered ray are not produced together. The two counters would fire only together by chance, as often as two independent counters do.
:::

::: answer chk:xry-pair
1. A photon has $E = pc$. A pair with the same momentum has at least the energy $\sqrt{(pc)^2 + (2m_\mathrm{e}c^2)^2}$, more than $pc$, at any photon energy. A nucleus must take a part of the momentum.
2. $\qty{5}{MeV} - \qty{1.022}{MeV} = \qty{3.978}{MeV}$.
3. By @eq:xry-pet, $\Delta x = c\Delta t/2 = (\qty{2.998e8}{m/s} \times \qty{0.2e-9}{s})/2 = \qty{3.0}{cm}$, on the side of the detector that fired first.
:::

## Problems

::: answer exr:xry-dental
$\lambda_\mathrm{min} = \qty{17.71}{pm}$, $E_\mathrm{max} = \qty{70}{keV}$, and $v = 0.476c = \qty{1.43e8}{m/s}$.
:::

::: solution exr:xry-dental
By @eq:xry-lmin-pm, $\lambda_\mathrm{min} = \qty{1239.84}{pm}/70 = \qty{17.71}{pm}$. The largest photon takes the whole kinetic energy of one electron, $eV = \qty{70}{keV}$. With @eq:fst-kinetic, $\gamma = 1 + 70/510.999 = 1.1370$, and $\beta = \sqrt{1 - 1/\gamma^2} = 0.4759$, so $v = \qty{1.43e8}{m/s}$.
:::

::: answer exr:xry-kramers-change
(a) @eq:xry-kramers with the constant $Kc$. (b) The derivative is zero at $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. (c) The power is $KZ\nu_\mathrm{max}^2/2$ with $\nu_\mathrm{max} = eV/h$, so it grows as $ZV^2$; the efficiency grows as $ZV$.
:::

::: solution exr:xry-kramers-change
(a) With $\nu = c/\lambda$, $|\mathrm{d}\nu/\mathrm{d}\lambda| = c/\lambda^2$, so $I_\lambda = I_\nu\,c/\lambda^2 = KZ(c/\lambda_\mathrm{min} - c/\lambda)c/\lambda^2 = Kc^2Z(1/\lambda_\mathrm{min} - 1/\lambda)/\lambda^2$, which is @eq:xry-kramers. (b) Write $I_\lambda \propto \lambda^{-2}/\lambda_\mathrm{min} - \lambda^{-3}$. The derivative is $-2\lambda^{-3}/\lambda_\mathrm{min} + 3\lambda^{-4}$, which is zero where $\lambda = \frac{3}{2}\lambda_\mathrm{min}$. It is positive below this value and negative above, so this is the largest value. (c) $\int_0^{\nu_\mathrm{max}} KZ(\nu_\mathrm{max} - \nu)\,\mathrm{d}\nu = KZ\nu_\mathrm{max}^2/2 = KZe^2V^2/(2h^2)$. For a fixed current, the power of the beam grows as $V$, so the fraction that leaves as X-rays grows as $ZV$. So tubes with targets of large $Z$ at high voltage give the most X-rays for the power. Even so, the fraction stays at a percent or less.
:::

::: answer exr:xry-duane-hunt-fit
(b) Printed angles: $h = (6.452 \pm 0.018) \times 10^{-34}\ \mathrm{J\,s}$; corrected angles: $h = (6.526 \pm 0.016) \times 10^{-34}\ \mathrm{J\,s}$. (c) $h = (6.61 \pm 0.10) \times 10^{-34}\ \mathrm{J\,s}$ and the intercept $\qty{-0.48}{pm} \pm \qty{0.59}{pm}$. (d) Only the fit with a free intercept agrees with the exact $h$.
:::

::: hint exr:xry-duane-hunt-fit
For a line through the origin $y = bx$, the least-squares slope is $b = \sum x_iy_i/\sum x_i^2$, and its standard error is $s/\sqrt{\sum x_i^2}$, with $s^2 = \sum(y_i - bx_i)^2/(n - 1)$. With $\lambda_0$ in pm and $V_0$ in kV, the slope is in $\mathrm{kV\,pm}$, and $h = e \times \text{slope}/c$.
:::

::: solution exr:xry-duane-hunt-fit
(a) With the printed angles, $\lambda_0 = 30.76$, 31.82, 34.47, 37.12, 42.41 and $\qty{48.76}{pm}$. With the correction, 31.20, 32.26, 34.91, 37.56, 42.85 and $\qty{49.20}{pm}$. Each grows by about $\qty{0.44}{pm}$, since $2d$ times 2.5 minutes of arc in radians is $608 \times 0.000727 = \qty{0.442}{pm}$. (b) Through the origin, the printed set gives the slope $\qty{1207.3}{kV.pm} \pm \qty{3.4}{kV.pm}$, and $h = e \times \qty{1207.3e-21}{V.m}/c = (6.452 \pm 0.018) \times 10^{-34}\ \mathrm{J\,s}$. The corrected set gives $\qty{1221.1}{kV.pm} \pm \qty{2.9}{kV.pm}$ and $h = (6.526 \pm 0.016) \times 10^{-34}\ \mathrm{J\,s}$, close to the mean of the six values in @sec:xry-xrays. (c) A free line gives the slope $\qty{1236}{kV.pm} \pm \qty{19}{kV.pm}$, so $h = (6.61 \pm 0.10) \times 10^{-34}\ \mathrm{J\,s}$, and the intercept $\qty{-0.48}{pm} \pm \qty{0.59}{pm}$. (d) The fits through the origin are 10 and 6 standard errors below the exact $\qty{6.626e-34}{J.s}$. The free fit is 0.2 standard errors from it, and its intercept is 0.8 standard errors from zero. An error in the zero of the angle scale shifts every $\lambda_0$ by about the same amount, and a free intercept takes it up. An offset of $\qty{-0.5}{pm}$, a further $\qty{0.05}{°}$ in the angles, would explain the whole 1.6 percent. But the six points span too short a range of $1/V_0$ to tell this offset from an error of scale. So the error of 1.6 percent is systematic, and these data cannot say which.
:::

::: answer exr:xry-kcl
$a = \qty{0.6296}{nm}$, $d = \qty{0.3148}{nm}$, and $\theta = \qty{14.18}{°}$.
:::

::: solution exr:xry-kcl
The cell holds four formula units, so $a^3 = 4M/(\rho N_\mathrm{A}) = 4 \times 74.55/(1.984 \times 6.02214 \times 10^{23})\ \mathrm{cm^3} = \qty{2.4958e-22}{cm^3}$, and $a = \qty{6.296e-8}{cm} = \qty{0.6296}{nm}$. The spacing is $d = a/2 = \qty{0.3148}{nm}$. Then $\sin\theta = 0.1542/(2 \times 0.3148) = 0.2449$ and $\theta = \qty{14.18}{°}$.
:::

::: answer exr:xry-separate
The orders 5, 6 and 7, where the angles differ by $\qty{0.28}{°}$, $\qty{0.40}{°}$ and $\qty{0.65}{°}$. Both lines have the highest order 7.
:::

::: solution exr:xry-separate
For each order, $\theta_n = \arcsin(n\lambda/(2d))$ with $2d = \qty{563.88}{pm}$. The differences of the two lines are $\qty{0.044}{°}$, 0.090, 0.141, 0.202, 0.281, 0.400 and $\qty{0.651}{°}$ for $n = 1$ to 7. The fifth order is the first with $\qty{0.25}{°}$ or more. The highest order has $n\lambda \leq 2d$: $563.88/70.93 = 7.95$ and $563.88/71.36 = 7.90$, so 7 for both. The difference grows faster than $n$, because $\mathrm{d}\theta/\mathrm{d}\lambda = n/(2d\cos\theta)$ and $\cos\theta$ falls as $\theta$ grows.
:::

::: answer exr:xry-three-rays
(a) $\qty{133.07}{pm}$, $\qty{112.90}{pm}$ and $\qty{97.43}{pm}$, with $\qty{9.317}{keV}$, $\qty{10.982}{keV}$ and $\qty{12.725}{keV}$. (b) The steps are $\qty{1.664}{keV}$ and $\qty{1.744}{keV}$, 5 percent apart. (c) Peak A; the line gives $2\theta = \qty{26.93}{°}$, $\qty{0.37}{°}$ less than the measured $\qty{27.3}{°}$.
:::

::: solution exr:xry-three-rays
(a) $\lambda = 2d\sin(\theta)$ with $\theta$ half the chamber setting: $563.88 \times \sin(\qty{13.65}{°}) = \qty{133.07}{pm}$, $563.88 \times \sin(\qty{11.55}{°}) = \qty{112.90}{pm}$ and $563.88 \times \sin(\qty{9.95}{°}) = \qty{97.43}{pm}$. With $E = hc/\lambda$, the energies are $\qty{9.317}{keV}$, $\qty{10.982}{keV}$ and $\qty{12.725}{keV}$. (b) The reciprocals of the sines are 4.237, 4.994 and 5.787, with the steps 0.757 and 0.793. The energies are proportional to the reciprocals, with the steps $\qty{1.664}{keV}$ and $\qty{1.744}{keV}$. The series is close to arithmetic but not exact. There is no reason that it should be, because the three lines come from different levels of platinum. (c) $\qty{9442.39}{eV}$ is $\qty{131.31}{pm}$, between A and B and closest to A. It gives $\sin\theta = 131.31/563.88 = 0.23286$, $\theta = \qty{13.466}{°}$ and $2\theta = \qty{26.93}{°}$.
:::

::: answer exr:xry-hafnium
$\qty{51.44}{keV}$ and $\qty{24.10}{pm}$; the law is 7.1 percent low.
:::

::: solution exr:xry-hafnium
$E = \qty{10.2043}{eV} \times 71^2 = \qty{51440}{eV}$ and $\lambda = \qty{1239.84}{eV.nm}/\qty{51440}{eV} = \qty{24.10}{pm}$. The NIST mean is $\qty{55.40}{keV}$, at $\qty{22.38}{pm}$, so the law gives $51.44/55.40 - 1 = -7.1$ percent. The error grows with $Z$, as the residuals of @fig:xry-moseley-residuals begin to show at silver. Coster and Hevesy did not need the law to be exact. The lines of element 72 must lie between those of its neighbours 71 and 73, which can be measured.
:::

::: answer exr:xry-screening
$b = 0.957$ for iron, 0.928 for copper and 0.654 for molybdenum. One charge is a fair estimate for iron and copper but not for molybdenum.
:::

::: solution exr:xry-screening
$Z - b = \sqrt{E/\qty{10.2043}{eV}}$. For iron, $\sqrt{6399.7/10.2043} = 25.043$, so $b = 0.957$. For copper, $\sqrt{8041.2/10.2043} = 28.072$ and $b = 0.928$. For molybdenum, $\sqrt{17444.3/10.2043} = 41.346$ and $b = 0.654$. The value of $b$ falls with $Z$, which is the same as saying that the energy grows faster than $(Z - 1)^2$. The model leaves out two things. First, the K electrons move faster in heavier atoms. The energies of relativity (Chapter 2) then make the binding of the K shell stronger than @eq:xry-bohr-levels gives. Second, the screening is not exactly one charge, because the other electrons of the atom also change the energies of the two levels.
:::

::: answer exr:xry-moseley-l
(b) $b = 0.21240 \pm 0.00027$ and $Z_0 = 7.08 \pm 0.07$ with the covariance, $\pm 0.08$ without. (c) $b$ is 0.64 percent below $\sqrt{\frac{5}{36}\nu_\mathrm{R}} = 0.21376$; $Z_0$ is 0.3 below Moseley's 7.4. (d) No: the residuals form a pattern.
:::

::: hint exr:xry-moseley-l
Use @eq:xry-z0-var for the uncertainty of $Z_0$, with $\operatorname{cov}(a, b) = -\bar{Z}\sigma_b^2$. For the residuals, look at their signs in order of $Z$, not only at their size.
:::

::: solution exr:xry-moseley-l
(a) With $\sqrt{\nu}$ in units of $\qty{1e8}{Hz^{1/2}}$, the fit gives $a = -1.504 \pm 0.016$, $b = 0.21240 \pm 0.00027$ and the standard deviation of the residuals $s = 0.017$. (b) $Z_0 = -a/b = 7.08$. By @eq:xry-z0-var with the covariance, $\sigma_{Z_0} = 0.067$; without it, 0.077. (c) $\sqrt{\frac{5}{36}\nu_\mathrm{R}} = 0.21376$, so $b$ is 0.64 percent lower, five standard errors. Moseley's 7.4 came from the ratios $Q_\mathrm{L}$ of single elements, with the slope fixed at the Bohr value; a free slope moves the crossing. (d) The residuals are $+0.023$ at zirconium and negative from tin to gadolinium, down to $-0.022$. They turn positive again from tantalum, up to $+0.030$ at platinum. A pattern like this, as in the K series, means that the straight line is only an approximation. Then the standard errors of the fit understate the uncertainty of $b$ and $Z_0$.
:::

::: answer exr:xry-cs-60
$\lambda = \qty{1.873}{pm}$, $\lambda' = \qty{3.086}{pm}$, $E' = \qty{401.8}{keV}$ and $K = \qty{260.2}{keV}$.
:::

::: solution exr:xry-cs-60
$\lambda = \qty{1239.842}{keV.pm}/\qty{662}{keV} = \qty{1.8729}{pm}$. At $60°$ the shift is $\lambda_\mathrm{C}/2 = \qty{1.2132}{pm}$, so $\lambda' = \qty{3.0860}{pm}$ and $E' = \qty{1239.842}{keV.pm}/\qty{3.0860}{pm} = \qty{401.76}{keV}$. The electron takes $K = 662 - 401.76 = \qty{260.24}{keV}$. At this energy the shift is larger than the first wavelength, and the photon loses 39 percent of its energy.
:::

::: answer exr:xry-electron-angle
(b) $\varphi = \qty{44.04}{°}$. (c) $\varphi = \qty{37.04}{°}$.
:::

::: solution exr:xry-electron-angle
(a) Along the beam, $p = p'\cos\theta + p_\mathrm{e}\cos\varphi$; across it, $0 = p'\sin\theta - p_\mathrm{e}\sin\varphi$. So $\cot\varphi = (p - p'\cos\theta)/(p'\sin\theta) = (\lambda'/\lambda - \cos\theta)/\sin\theta$. By @eq:xry-compton, $\lambda'/\lambda = 1 + \varepsilon(1 - \cos\theta)$, because $\lambda_\mathrm{C}/\lambda = \varepsilon$. Then $\cot\varphi = (1 + \varepsilon)(1 - \cos\theta)/\sin\theta = (1 + \varepsilon)\tan(\theta/2)$. (b) For molybdenum K-alpha, $\varepsilon = 17.445/510.999 = 0.03414$, and at $90°$ $\tan 45° = 1$, so $\cot\varphi = 1.03414$ and $\varphi = \qty{44.04}{°}$, as in the example. (c) $\varepsilon = 1.2955$ and $\tan 30° = 0.57735$, so $\cot\varphi = 1.3253$ and $\varphi = \qty{37.04}{°}$.
:::

::: answer exr:xry-co60-edge
The edges are at $\qty{963.4}{keV}$ and $\qty{1118.1}{keV}$, $\qty{209.8}{keV}$ and $\qty{214.4}{keV}$ below the full energies.
:::

::: solution exr:xry-co60-edge
The electron gets the most when the photon goes straight back, $\theta = 180°$. Then @eq:xry-recoil gives $K_\mathrm{max} = E\,2\varepsilon/(1 + 2\varepsilon)$. For $\qty{1173.2}{keV}$, $\varepsilon = 2.2959$ and $K_\mathrm{max} = \qty{963.4}{keV}$; for $\qty{1332.5}{keV}$, $\varepsilon = 2.6076$ and $K_\mathrm{max} = \qty{1118.1}{keV}$. The gap is the energy of the photon that goes back, $E/(1 + 2\varepsilon)$: $\qty{209.8}{keV}$ and $\qty{214.4}{keV}$. At high energies it tends to $m_\mathrm{e}c^2/2 = \qty{255.5}{keV}$.
:::

::: answer exr:xry-compton-two
(a) $\lambda_\mathrm{C} = \qty{2.427}{pm}$. (b) $\qty{0.010}{pm}$ from the scatter, $\qty{0.038}{pm}$ from the reading error; trust the second. (c) Yes, if the reason is stated before the fit: the two peaks overlap at $45°$.
:::

::: hint exr:xry-compton-two
The slope through the origin is $\sum x_i\Delta\lambda_i/\sum x_i^2$, and $\sum x_i^2 = 1 + 1.7071^2$. With two points and one parameter the scatter has one degree of freedom. How well does one number estimate a standard deviation?
:::

::: solution exr:xry-compton-two
(a) The shifts at $90°$ and $135°$ are $\qty{2.4092}{pm}$ and $\qty{4.1536}{pm}$, at $x = 1$ and $x = 1.7071$. So $\sum x_i^2 = 3.9142$ and $\lambda_\mathrm{C} = (2.4092 + 1.7071 \times 4.1536)/3.9142 = \qty{2.4270}{pm}$, $\qty{0.0007}{pm}$ above CODATA [@mohr2025]. (b) The residuals are $\qty{-0.0178}{pm}$ and $\qty{0.0104}{pm}$, so $s = \qty{0.021}{pm}$ with one degree of freedom, and the standard error is $s/\sqrt{3.9142} = \qty{0.010}{pm}$. With one degree of freedom $s$ itself is uncertain by about 70 percent, and two points can agree by luck. The reading error gives $\qty{0.075}{pm}/\sqrt{3.9142} = \qty{0.038}{pm}$, which does not depend on luck. Quote $\lambda_\mathrm{C} = (2.427 \pm 0.038)\ \mathrm{pm}$. (c) At $45°$ the theory gives a shift of only $\qty{0.711}{pm}$, and the two peaks overlap, as @lab:xry-compton-fit notes. Each top is pulled towards the other, so the shift read from the tops is too small. This is a physical reason, known before the fit, so the point may be left out. Leaving out a point only because it lies far from the line would not be fair.
:::

::: answer exr:xry-pair-tracks
$K = \qty{0.489}{MeV}$ and $pc = \qty{0.860}{MeV}$ for each; the radius is $\qty{1.9}{mm}$.
:::

::: solution exr:xry-pair-tracks
The pair takes $\qty{1.022}{MeV}$ as rest energy, so each particle has $K = (2.0 - 1.022)/2 = \qty{0.489}{MeV}$ and the total energy $E = \qty{1.000}{MeV}$. Then $pc = \sqrt{E^2 - (m_\mathrm{e}c^2)^2} = \qty{0.860}{MeV}$. With $pc$ in MeV equal to $299.79$ times $Br$ in tesla metres, $Br = \qty{2.87e-3}{T.m}$ and $r = \qty{1.9}{mm}$ at $\qty{1.5}{T}$. The two tracks curl in opposite senses into small spirals.
:::

::: answer exr:xry-threshold-electron
$E_\gamma = 4m_\mathrm{e}c^2 = \qty{2.044}{MeV}$, the same as @eq:xry-pair-threshold with $M = m_\mathrm{e}$.
:::

::: solution exr:xry-threshold-electron
Before, the photon and the electron have the total energy $E_\gamma + m_\mathrm{e}c^2$ and the momentum $E_\gamma/c$. So $E^2 - (pc)^2 = (E_\gamma + m_\mathrm{e}c^2)^2 - E_\gamma^2 = 2E_\gamma m_\mathrm{e}c^2 + (m_\mathrm{e}c^2)^2$. After, three particles of mass $m_\mathrm{e}$ move together, and $E^2 - (pc)^2 = (3m_\mathrm{e}c^2)^2$. Equal values give $2E_\gamma m_\mathrm{e}c^2 = 8(m_\mathrm{e}c^2)^2$, so $E_\gamma = 4m_\mathrm{e}c^2$. @eq:xry-pair-threshold with $M = m_\mathrm{e}$ gives $2m_\mathrm{e}c^2(1 + 1)$, the same.
:::

::: answer exr:xry-dvd-green
(a) $\theta_1 = \qty{45.97}{°}$ and $D_1 = \qty{124.1}{mm}$. (b) No.
:::

::: solution exr:xry-dvd-green
(a) $\sin\theta_1 = 0.532/0.74 = 0.7189$, so $\theta_1 = \qty{45.97}{°}$ and $D_1 = 2L\tan\theta_1 = 2 \times \qty{60}{mm} \times 1.0344 = \qty{124.1}{mm}$. (b) The second order needs $\sin\theta_2 = 2 \times 0.405/0.74 = 1.095$, more than 1, so it does not exist. The first order of violet light leaves at $\qty{33.18}{°}$.
:::

::: answer exr:xry-cd-distance
(a) 1.57 percent. (b) It falls as $1/L$; at $L = \qty{334}{mm}$ it is 0.38 percent. (c) The wavelength gives 1.54 percent at any $L$.
:::

::: solution exr:xry-cd-distance
(a) Here $\theta_1 = \qty{23.97}{°}$, $\tan\theta_1 = 0.4446$ and $\cos^2\theta_1 = 0.8350$. At $L = \qty{80}{mm}$, $D_1 = \qty{71.1}{mm}$, and @eq:xry-cd-uncertainty gives $u_d/d = 0.8350\sqrt{(1/71.1)^2 + (1/80)^2} = 1.57$ percent. (b) $D_1 = 2L\tan\theta_1$ grows with $L$, so both terms fall as $1/L$. The spots fit while $2L\tan\theta_1 \leq \qty{297}{mm}$, that is $L \leq \qty{334}{mm}$, and there $u_d/d = 0.38$ percent. (c) The wavelength adds $10/650 = 1.54$ percent at every $L$. At $\qty{80}{mm}$ the two shares are equal, and at $\qty{334}{mm}$ the wavelength dominates. A longer $L$ helps only after the wavelength is measured better.
:::
