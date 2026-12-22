---
title: Solutions
---

## Check yourself

::: answer chk:xry-xrays
1. By @eq:xry-lmin-pm, $\lambda_\mathrm{min} = \qty{1239.84}{pm}/50 = \qty{24.80}{pm}$. Kramers' model puts the peak at $\frac{3}{2}\lambda_\mathrm{min} = \qty{37.20}{pm}$; a real tube has its peak a little shorter, because the target and the window absorb the long wavelengths.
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
3. With the order of the weights, $\sqrt{\nu}$ would step down from one element to the next, where every other step goes up by the same amount. In the order of the chemistry, every step is regular. The spectrum follows a whole number that the weight does not give: the charge of the nucleus.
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
(a) With $\nu = c/\lambda$, $|\mathrm{d}\nu/\mathrm{d}\lambda| = c/\lambda^2$, so $I_\lambda = I_\nu\,c/\lambda^2 = KZ(c/\lambda_\mathrm{min} - c/\lambda)c/\lambda^2 = Kc^2Z(1/\lambda_\mathrm{min} - 1/\lambda)/\lambda^2$, which is @eq:xry-kramers. (b) Write $I_\lambda \propto \lambda^{-2}/\lambda_\mathrm{min} - \lambda^{-3}$. The derivative is $-2\lambda^{-3}/\lambda_\mathrm{min} + 3\lambda^{-4}$, which is zero where $\lambda = \frac{3}{2}\lambda_\mathrm{min}$; it is positive below this value and negative above, so this is the largest value. (c) $\int_0^{\nu_\mathrm{max}} KZ(\nu_\mathrm{max} - \nu)\,\mathrm{d}\nu = KZ\nu_\mathrm{max}^2/2 = KZe^2V^2/(2h^2)$. For a fixed current, the power of the beam grows as $V$, so the fraction that leaves as X-rays grows as $ZV$. This is why tubes with targets of large $Z$ at high voltage give the most X-rays for the power, though the fraction stays at a percent or less.
:::

::: answer exr:xry-duane-hunt-fit
(b) Printed angles: $h = (6.452 \pm 0.018) \times 10^{-34}\ \mathrm{J\,s}$; corrected angles: $h = (6.526 \pm 0.016) \times 10^{-34}\ \mathrm{J\,s}$. (c) $h = (6.61 \pm 0.10) \times 10^{-34}\ \mathrm{J\,s}$ and the intercept $\qty{-0.48}{pm} \pm \qty{0.59}{pm}$. (d) Only the fit with a free intercept agrees with the exact $h$.
:::

::: hint exr:xry-duane-hunt-fit
For a line through the origin $y = bx$, the least-squares slope is $b = \sum x_iy_i/\sum x_i^2$, and its standard error is $s/\sqrt{\sum x_i^2}$, with $s^2 = \sum(y_i - bx_i)^2/(n - 1)$. With $\lambda_0$ in pm and $V_0$ in kV, the slope is in $\mathrm{kV\,pm}$, and $h = e \times \text{slope}/c$.
:::

::: solution exr:xry-duane-hunt-fit
(a) With the printed angles, $\lambda_0 = 30.76$, 31.82, 34.47, 37.12, 42.41 and $\qty{48.76}{pm}$. With the correction, 31.20, 32.26, 34.91, 37.56, 42.85 and $\qty{49.20}{pm}$: each grows by about $\qty{0.44}{pm}$, since $2d$ times 2.5 minutes of arc in radians is $608 \times 0.000727 = \qty{0.442}{pm}$. (b) Through the origin, the printed set gives the slope $\qty{1207.3}{kV.pm} \pm \qty{3.4}{kV.pm}$, and $h = e \times \qty{1207.3e-21}{V.m}/c = (6.452 \pm 0.018) \times 10^{-34}\ \mathrm{J\,s}$. The corrected set gives $\qty{1221.1}{kV.pm} \pm \qty{2.9}{kV.pm}$ and $h = (6.526 \pm 0.016) \times 10^{-34}\ \mathrm{J\,s}$, close to the mean of the six values in @sec:xry-xrays. (c) A free line gives the slope $\qty{1236}{kV.pm} \pm \qty{19}{kV.pm}$, so $h = (6.61 \pm 0.10) \times 10^{-34}\ \mathrm{J\,s}$, and the intercept $\qty{-0.48}{pm} \pm \qty{0.59}{pm}$. (d) The fits through the origin are 10 and 6 standard errors below the exact $\qty{6.626e-34}{J.s}$. The free fit is 0.2 standard errors from it, and its intercept is 0.8 standard errors from zero. An error of the zero of the angle scale adds about the same amount to every $\lambda_0$, which is what a free intercept takes up. An offset of $\qty{-0.5}{pm}$, a further $\qty{0.05}{°}$ in the angles, would explain the whole 1.6 percent. The six points span too short a range of $1/V_0$ to tell this offset from an error of scale, so the error of 1.6 percent is systematic, and these data cannot say which.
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
(a) $\lambda = 2d\sin(\theta)$ with $\theta$ half the chamber setting: $563.88 \times \sin(\qty{13.65}{°}) = \qty{133.07}{pm}$, $563.88 \times \sin(\qty{11.55}{°}) = \qty{112.90}{pm}$ and $563.88 \times \sin(\qty{9.95}{°}) = \qty{97.43}{pm}$. With $E = hc/\lambda$, the energies are $\qty{9.317}{keV}$, $\qty{10.982}{keV}$ and $\qty{12.725}{keV}$. (b) The reciprocals of the sines are 4.237, 4.994 and 5.787, with the steps 0.757 and 0.793. The energies are proportional to the reciprocals, with the steps $\qty{1.664}{keV}$ and $\qty{1.744}{keV}$. The series is close to arithmetic but not exact, and there is no reason that it should be: the three lines come from different levels of platinum. (c) $\qty{9442.39}{eV}$ is $\qty{131.31}{pm}$, between A and B and closest to A. It gives $\sin\theta = 131.31/563.88 = 0.23286$, $\theta = \qty{13.466}{°}$ and $2\theta = \qty{26.93}{°}$.
:::

::: answer exr:xry-hafnium
$\qty{51.44}{keV}$ and $\qty{24.10}{pm}$; the law is 7.1 percent low.
:::

::: solution exr:xry-hafnium
$E = \qty{10.2043}{eV} \times 71^2 = \qty{51440}{eV}$ and $\lambda = \qty{1239.84}{eV.nm}/\qty{51440}{eV} = \qty{24.10}{pm}$. The NIST mean is $\qty{55.40}{keV}$, at $\qty{22.38}{pm}$, so the law gives $51.44/55.40 - 1 = -7.1$ percent. The error grows with $Z$, as the residuals of @fig:xry-moseley-residuals begin to show at silver. Coster and Hevesy did not need the law to be exact: the lines of element 72 must lie between those of its neighbours 71 and 73, which can be measured.
:::

::: answer exr:xry-screening
$b = 0.957$ for iron, 0.928 for copper and 0.654 for molybdenum. One charge is a fair estimate for iron and copper but not for molybdenum.
:::

::: solution exr:xry-screening
$Z - b = \sqrt{E/\qty{10.2043}{eV}}$. For iron, $\sqrt{6399.7/10.2043} = 25.043$, so $b = 0.957$. For copper, $\sqrt{8041.2/10.2043} = 28.072$ and $b = 0.928$. For molybdenum, $\sqrt{17444.3/10.2043} = 41.346$ and $b = 0.654$. The value of $b$ falls with $Z$, which is the same as saying that the energy grows faster than $(Z - 1)^2$. The model leaves out two things that grow with $Z$: the K electrons move faster in heavier atoms, and the energies of relativity (Chapter 2) make the binding of the K shell stronger than @eq:xry-bohr-levels gives; and the screening is not exactly one charge, because the other electrons of the atom also change the energies of the two levels.
:::

::: answer exr:xry-moseley-l
(b) $b = 0.21240 \pm 0.00027$ and $Z_0 = 7.08 \pm 0.07$ with the covariance, $\pm 0.08$ without. (c) $b$ is 0.64 percent below $\sqrt{\frac{5}{36}\nu_\mathrm{R}} = 0.21376$; $Z_0$ is 0.3 below Moseley's 7.4. (d) No: the residuals form a pattern.
:::

::: hint exr:xry-moseley-l
Use @eq:xry-z0-var for the uncertainty of $Z_0$, with $\operatorname{cov}(a, b) = -\bar{Z}\sigma_b^2$. For the residuals, look at their signs in order of $Z$, not only at their size.
:::

::: solution exr:xry-moseley-l
(a) With $\sqrt{\nu}$ in units of $\qty{e8}{Hz^{1/2}}$, the fit gives $a = -1.504 \pm 0.016$, $b = 0.21240 \pm 0.00027$ and the standard deviation of the residuals $s = 0.017$. (b) $Z_0 = -a/b = 7.08$. By @eq:xry-z0-var with the covariance, $\sigma_{Z_0} = 0.067$; without it, 0.077. (c) $\sqrt{\frac{5}{36}\nu_\mathrm{R}} = 0.21376$, so $b$ is 0.64 percent lower, five standard errors. Moseley's 7.4 came from the ratios $Q_\mathrm{L}$ of single elements, with the slope fixed at the Bohr value; a free slope moves the crossing. (d) The residuals are $+0.023$ at zirconium, negative from tin to gadolinium, down to $-0.022$, and positive again from tantalum, up to $+0.030$ at platinum. A pattern like this, as in the K series, means that the straight line is only an approximation, and the standard errors of the fit understate the uncertainty of $b$ and $Z_0$.
:::
