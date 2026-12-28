---
title: Summary
---

- A sodium lamp gives the two D lines at \qty{588.995}{nm} and \qty{589.592}{nm} in air, \qty{0.597}{nm} apart. A spectroscope that blurs each line over \qty{1}{nm} shows them as one. A grating that resolves $\lambda/2000$ splits them.
- A grating is a row of equal slits or grooves, a distance $d$ apart. A grating of 600 lines per millimetre has $d = \qty{1.667}{\micro m}$.
- Next to each other, two slits differ in phase by $\phi = 2\pi d\sin\theta/\lambda$. The $N$ phasors form part of a regular polygon, and their sum has the length $|\sin(N\phi/2)/\sin(\phi/2)|$.
- The pattern of $N$ slits of width $a$ is the envelope of one slit times the array factor $[\sin(N\phi/2)/(N\sin(\phi/2))]^2$. The principal maxima lie where $\phi = 2\pi m$. Between two of them lie $N - 1$ zeros and $N - 2$ weak tops, the first with about 0.047 of the main peak.
- The grating equation $d(\sin\theta_m - \sin\theta_\mathrm{i}) = m\lambda$ gives the direction of the order $m$ for light that falls at the angle $\theta_\mathrm{i}$. The same rule holds for a reflection grating, with the angles measured on the side where the light travels.
- An order exists only if $|\sin\theta_m| \le 1$. A grating of 600 lines per millimetre in red light of \qty{632.8}{nm}, lit square on, has orders at $\pm 22.31^\circ$ and $\pm 49.41^\circ$, and no third order.
- The order $m$ carries the share $[\sin(\pi ma/d)/(\pi ma/d)]^2$ of the order 0. An order that falls on a zero of the envelope is missing. Slits a quarter of a period wide lose the orders $\pm 4$, $\pm 8$, and so on.
- In the Littrow arrangement a reflection grating sends the order $m$ straight back, with $2d\sin\theta_\mathrm{L} = |m|\lambda$.
- The angular dispersion is $\mathrm{d}\theta/\mathrm{d}\lambda = m/(d\cos\theta_m)$. For 600 lines per millimetre in the first order near \qty{589}{nm} it is $0.0368^\circ$ per nanometre, and the D lines leave \qty{3.83e-4}{rad} apart.
- Each order has the half width $\Delta\theta = \lambda/(W\cos\theta_m)$, where $W = Nd$ is the lit width of the grating.
- The resolving power is $\mathcal{R} = \lambda/\delta\lambda = mN$. The D lines need $\mathcal{R} \ge 986$, which is 987 lit lines in the first order. They fill \qty{1.65}{mm} of a grating of 600 lines per millimetre, or \qty{0.73}{mm} of a DVD.
- $\mathcal{R}$ is the difference of path across the lit grating, counted in wavelengths, so $\mathcal{R} \le 2W/\lambda$. A grating \qty{25}{mm} wide resolves at most $\lambda/84\,800$ at \qty{589}{nm}.
- Covering half of a grating halves $\mathcal{R}$. The lines keep their places but become twice as wide.
- The order $m + 1$ of $\lambda$ falls on the order $m$ of a longer wavelength. The free spectral range is $\Delta\lambda_\mathrm{FSR} = \lambda/m$. The ratio of the free spectral range to the smallest step resolved is $N$, the part that the finesse plays for an etalon.
- A blazed grating has sawtooth grooves whose facets are tilted by $\theta_\mathrm{B}$. In the Littrow arrangement, $2d\sin\theta_\mathrm{B} = m\lambda_\mathrm{B}$, and in a simple picture all the light at $\lambda_\mathrm{B}$ goes into the order $m$. In the first order the share falls to one half at $0.69\lambda_\mathrm{B}$ and $1.80\lambda_\mathrm{B}$.
- The tracks of a CD lie \qty{1.6}{\micro m} apart, those of a DVD \qty{0.74}{\micro m} and those of a Blu-ray disc \qty{0.32}{\micro m}. The plastic over the tracks does not change the angles of the orders in air.
- A pointer through a hole in a sheet of A4 card measures the track spacing: $d = \lambda\sqrt{X^2 + L^2}/X$. A DVD \qty{75}{mm} from the card, in red light, gives spots \qty{274}{mm} apart and $d = \qty{741}{nm} \pm \qty{12}{nm}$.
- At steep angles the errors of the ruler count for little, by the factor $\cos^2\theta_1$, and the error of the wavelength counts in full. A green pointer of \qty{532}{nm} is better than a red diode.
- Under a lamp, a disc sends the wavelength $\lambda = d\sin\theta/m$ to the eye at the angle $\theta$. A CD shows several bands of colour from several orders, and a DVD one broad band at steep angles.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $d$ | the period of a grating, the distance between two lines | @sec:grt-equation |
| $N$ | the number of lit slits or lines | @sec:grt-equation |
| $\lambda$ | the wavelength of the light | @sec:grt-equation |
| $\theta$ | the angle from the normal of the grating | @sec:grt-equation |
| $\phi$ | the phase step between two neighbouring slits | @sec:grt-equation |
| $\rho$ | the radius of the circle through the corners of the phasor polygon | @sec:grt-equation |
| $S$ | the sum of the $N$ phasors | @sec:grt-equation |
| $a$ | the width of one slit | @sec:grt-equation |
| $\beta$ | the phase of the slit envelope, $\pi a\sin\theta/\lambda$ | @sec:grt-equation |
| $I$ | the irradiance in a direction | @sec:grt-equation |
| $I_0$ | the irradiance straight ahead | @sec:grt-equation |
| $m$ | the order, a whole number | @sec:grt-equation |
| $\theta_\mathrm{i}$ | the angle of incidence | @sec:grt-equation |
| $\theta_m$ | the direction of the order $m$ | @sec:grt-equation |
| $I_m$ | the irradiance of the order $m$ | @sec:grt-equation |
| $\theta_\mathrm{L}$ | the angle of the Littrow arrangement | @sec:grt-equation |
| $W$ | the lit width of the grating, $Nd$ | @sec:grt-resolving |
| $\Delta\theta$ | the half width of an order, from its top to its first zero | @sec:grt-resolving |
| $\delta\lambda$ | the smallest step in wavelength that a grating resolves | @sec:grt-resolving |
| $\mathcal{R}$ | the resolving power, $\lambda/\delta\lambda$ | @sec:grt-resolving |
| $\Delta\lambda_\mathrm{FSR}$ | the free spectral range | @sec:grt-resolving |
| $\theta_\mathrm{B}$ | the blaze angle | @sec:grt-resolving |
| $\lambda_\mathrm{B}$ | the blaze wavelength | @sec:grt-resolving |
| $L$ | the distance from the disc to the card | @sec:grt-cd-dvd |
| $X$ | the distance from the hole to a spot on the card | @sec:grt-cd-dvd |
