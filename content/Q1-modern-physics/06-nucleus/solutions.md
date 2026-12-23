---
title: Solutions
---

## Check yourself

::: answer chk:rth-thomson-atom
1. By @eq:rth-number-density, $n = (\qty{2.70}{g/cm^3}) \times (\qty{6.022e23}{mol^{-1}})/(\qty{26.98}{g/mol}) = \qty{6.026e22}{cm^{-3}} = \qty{6.026e28}{m^{-3}}$, and @eq:rth-atom-radius gives $R = \qty{0.1582}{nm}$. By @eq:rth-thomson-max, $\theta_\mathrm{max} = 13 \times \qty{1.440}{MeV.fm}/(\qty{7.7}{MeV} \times \qty{1.582e5}{fm}) = \qty{1.54e-5}{rad}$, or $0.00088°$, six times less than for gold.
2. The pushes point in random directions around the beam, so they cancel in part. For independent pushes the mean squares add, so the mean square angle grows as $N$, and the angle as $\sqrt{N}$.
3. $N$ doubles, so by @eq:rth-thomson-width $\theta_0$ grows by $\sqrt{2}$. The exponent of @eq:rth-rayleigh halves, so the new share is the square root of the old one, $\sqrt{6.7 \times 10^{-8}} = 2.6 \times 10^{-4}$.
:::

::: answer chk:rth-large-angles
1. The lead stopped every alpha particle that would go straight from the source to the screen. So every flash came from a particle that the reflector had turned back, apart from the one flash per minute from the air.
2. $(197/27)^{3/2} = 19.7$. The table gives $67/3.4 = 19.7$, the same within the rounding.
3. The field of a point charge grows as $1/r^2$ without limit as $r$ falls. The field of Thomson's sphere stops growing at its surface, $R = \qty{0.1593}{nm}$. The ratio of the two forces is $(R/d)^2 = (\qty{159300}{fm}/\qty{29.55}{fm})^2 = 2.9 \times 10^7$.
:::

::: answer chk:rth-orbits
1. With $z = 1$, @eq:rth-closest gives $d = 79 \times \qty{1.440}{MeV.fm}/\qty{5.0}{MeV} = \qty{22.75}{fm}$.
2. By @eq:rth-impact, $b = (d/2)\cot 30° = 0.866d$. By @eq:rth-rmin, $r_\mathrm{min} = (d/2)(1 + 1/\sin 30°) = 1.5d$.
3. The force pushes it away all the time, so it slows down on the way in. A head-on particle stops at the distance $d$ and comes back. For gold at $\qty{7.7}{MeV}$, $d = \qty{29.55}{fm}$ is larger than the nucleus.
:::

::: answer chk:rth-cross-section
1. $(d/4)^2$ is an area, and $\sin^4(\theta/2)$ is a pure number. A solid angle is an area on a sphere divided by the square of its radius, so it is a pure number too. Its unit, the steradian, is written only to say that the area is per unit solid angle.
2. Both are in proportion to $d^2$, so to $1/K^2$. The count at $90°$ and the share beyond $90°$ both fall by a factor of 4.
3. In a thin foil a particle meets at most one strong push, so $nt\sigma \ll 1$ and @eq:rth-count holds. The particles also lose little energy in a thin foil, so $K$ is the same for all.
:::

## Problems

::: answer exr:rth-thick-thomson
$N = 4708$, $\theta_0 = 0.298°$, the most likely angle is $0.211°$, and the share beyond $1°$ is $1.3 \times 10^{-5}$.
:::

::: solution exr:rth-thick-thomson
By @eq:rth-atoms-crossed, $N = 3t/(4R) = 3 \times \qty{1.0e-6}{m}/(4 \times \qty{1.593e-10}{m}) = 4708$. By @eq:rth-thomson-width, $\theta_0 = \sqrt{2N/3}\,\theta_\mathrm{max} = 56.03 \times 0.00531° = 0.298°$. The most likely angle is $\theta_0/\sqrt{2} = 0.211°$. By @eq:rth-rayleigh, $P(>1°) = \exp(-(1/0.298)^2) = \mathrm{e}^{-11.28} = 1.3 \times 10^{-5}$. A foil 2.5 times thicker widens the cone by $\sqrt{2.5} = 1.58$, but still turns almost no particle beyond a degree.
:::

::: answer exr:rth-heavy-light
(a) $V = Mv/(M + m)$ and $u = mv/(M + m)$. (b) $\sin\theta_\mathrm{max} = u/V = m/M$. (c) $1/7294 = \qty{1.37e-4}{rad}$, or $0.0079°$.
:::

::: solution exr:rth-heavy-light
(a) The centre of mass moves at $V = Mv/(M + m)$. In its frame the heavy body moves at $u = v - V = mv/(M + m)$. (b) An elastic collision keeps $u$ in this frame. After it the heavy body has the velocity $V$ plus a vector of length $u$ that can point any way. The tips of these vectors lie on a circle of radius $u$ around the tip of $V$. Since $m < M$, $u < V$, and the circle does not hold the origin. The largest angle belongs to the line from the origin that touches the circle. The radius to the point of touch is at right angles to it, so $\sin\theta_\mathrm{max} = u/V = m/M$. (c) For an alpha particle and an electron, $m/M = 1/7294$, and $\theta_\mathrm{max} = \qty{1.37e-4}{rad} = 0.0079°$.
:::

::: answer exr:rth-rayleigh
(a) $(2\theta/\theta_0^2)\exp(-\theta^2/\theta_0^2)\,\mathrm{d}\theta$. (b) The derivative is zero at $\theta = \theta_0/\sqrt{2}$. (c) $\theta_0^2$.
:::

::: solution exr:rth-rayleigh
(a) The share between $\theta$ and $\theta + \mathrm{d}\theta$ is $P(>\theta) - P(>\theta + \mathrm{d}\theta) = -(\mathrm{d}P/\mathrm{d}\theta)\,\mathrm{d}\theta = (2\theta/\theta_0^2)\exp(-\theta^2/\theta_0^2)\,\mathrm{d}\theta$. (b) The derivative of $\theta\exp(-\theta^2/\theta_0^2)$ is $(1 - 2\theta^2/\theta_0^2)\exp(-\theta^2/\theta_0^2)$. It is zero at $\theta = \theta_0/\sqrt{2}$, positive below and negative above. (c) With $x = \theta^2/\theta_0^2$, the mean of $\theta^2$ is $\int_0^\infty \theta_0^2\,x\,\mathrm{e}^{-x}\,\mathrm{d}x = \theta_0^2$. This agrees with @eq:rth-thomson-width, where $\theta_0^2$ is the mean square angle.
:::

::: answer exr:rth-a32
(a) Pb 208, Au 242, Pt 231, Sn 262, Ag 241, Cu 283, Fe 243, Al 242. (b) The mean is 244 and the standard deviation 22. (c) Copper, 1.8 standard deviations above the mean.
:::

::: solution exr:rth-a32
(a) For lead, $207^{3/2} = 2978$, and $62/2978 = 208 \times 10^{-4}$; the others follow in the same way. (b) The mean of the eight quotients is 244.2, and their standard deviation is 21.8, 9 percent of the mean. (c) Copper is $(283.2 - 244.2)/21.8 = 1.8$ standard deviations above the mean. Lead is next, 1.7 below it. With eight values, one at 1.8 standard deviations is not unusual, so no metal stands out.
:::

::: answer exr:rth-field-ratio
$E = \qty{1.30e20}{V/m}$, $2.9 \times 10^7$ times the surface field of the Thomson atom.
:::

::: solution exr:rth-field-ratio
The field of a point charge is $E = Ze/(4\pi\varepsilon_0r^2)$. With $e^2/(4\pi\varepsilon_0) = \qty{1.440}{MeV.fm}$, the product $Ze/(4\pi\varepsilon_0) = 79 \times \qty{1.440}{MV.fm} = \qty{113.8}{MV.fm}$. Then $E = \qty{113.8e6}{V} \times \qty{1e-15}{m}/(\qty{29.55e-15}{m})^2 = \qty{1.30e20}{V/m}$. The ratio to $\qty{4.48e12}{V/m}$ is $2.9 \times 10^7$, the ratio of the forces in @sec:rth-large-angles.
:::

::: answer exr:rth-charge-law
The quotients count$/(Z^2/\sqrt{A})$ scatter by 13 percent, and the quotients count$/A^{3/2}$ by 9 percent. The law $A^{3/2}$ fits a little better, but the test is too rough to tell the two laws apart.
:::

::: hint exr:rth-charge-law
Compute the quotient count$/(Z^2/\sqrt{A})$ for each metal. Compare the two sets of quotients by their relative standard deviations, the standard deviation over the mean, since the two sets have different units.
:::

::: solution exr:rth-charge-law
The quotients count$/(Z^2/\sqrt{A})$, in units of $10^{-3}$, are 132.7, 150.7, 144.6, 148.4, 127.0, 137.9, 112.9 and 104.5. Their mean is 132.3, and their standard deviation is 16.7, 12.6 percent of the mean. For the law $A^{3/2}$, @exr:rth-a32 gives 8.9 percent. The two laws differ by the factor $(Z/A)^2$, which falls from 0.23 for aluminium to 0.16 for lead. So the data lean towards $A^{3/2}$. But the argument behind both laws is rough. Bragg's rule for the stopping is an approximation. The particles also lose energy on the way in and out, which changes the cross section as $1/K^2$. A plate that stops every particle cannot measure the charge. The charge came from thin foils, as Section 5 shows, and from Moseley's X-ray lines.
:::

::: answer exr:rth-proton
$d = \qty{22.75}{fm}$, $b = \qty{19.70}{fm}$ and $r_\mathrm{min} = \qty{34.13}{fm}$.
:::

::: solution exr:rth-proton
With $z = 1$, @eq:rth-closest gives $d = 79 \times \qty{1.440}{MeV.fm}/\qty{5.0}{MeV} = \qty{22.75}{fm}$. By @eq:rth-impact, $b = (d/2)\cot 30° = \qty{11.38}{fm} \times 1.732 = \qty{19.70}{fm}$. By @eq:rth-rmin, $r_\mathrm{min} = (d/2)(1 + 1/\sin 30°) = 3 \times \qty{11.38}{fm} = \qty{34.13}{fm}$.
:::

::: answer exr:rth-rmin-energy
(a) $r^2 - dr - b^2 = 0$. (b) $r_\mathrm{min} = (d/2)(1 + \sqrt{1 + (2b/d)^2}) = (d/2)(1 + 1/\sin(\theta/2))$.
:::

::: solution exr:rth-rmin-energy
(a) At the closest point the speed $v$ is across the radius, so the angular momentum is $mvr$. It equals $mv_0b$, so $v = v_0b/r$. The energy gives $K = \frac{1}{2}mv^2 + Kd/r$, since the potential energy is $zZe^2/(4\pi\varepsilon_0r) = Kd/r$ by @eq:rth-closest. With $\frac{1}{2}mv^2 = Kb^2/r^2$, divide by $K$ and multiply by $r^2$: $r^2 = b^2 + dr$. (b) The positive root is $r = \frac{1}{2}(d + \sqrt{d^2 + 4b^2}) = (d/2)(1 + \sqrt{1 + (2b/d)^2})$. By @eq:rth-impact, $2b/d = \cot(\theta/2)$, and $\sqrt{1 + \cot^2 x} = 1/\sin x$. So $r_\mathrm{min} = (d/2)(1 + 1/\sin(\theta/2))$, which is @eq:rth-rmin.
:::

::: answer exr:rth-al-recoil
(a) $\tan\theta_\mathrm{lab} = \sin\theta/(\cos\theta + m/M)$. (b) $d = \qty{4.86}{fm}$, $d_\mathrm{cm} = \qty{5.58}{fm}$ and $\theta_\mathrm{lab} = 81.6°$.
:::

::: solution exr:rth-al-recoil
(a) The centre of mass moves at $V = mv_0/(m + M)$. In its frame the alpha particle moves at $u = v_0 - V = Mv_0/(m + M)$, before and after. After the collision it moves at the angle $\theta$. In the lab its velocity has the part $u\cos\theta + V$ along the beam and $u\sin\theta$ across it. So $\tan\theta_\mathrm{lab} = u\sin\theta/(u\cos\theta + V) = \sin\theta/(\cos\theta + m/M)$, since $V/u = m/M$. (b) @eq:rth-closest gives $d = 2 \times 13 \times \qty{1.440}{MeV.fm}/\qty{7.7}{MeV} = \qty{4.86}{fm}$, and @eq:rth-recoil-d gives $d_\mathrm{cm} = \qty{4.86}{fm} \times 1.148 = \qty{5.58}{fm}$. For $\theta = 90°$, $\tan\theta_\mathrm{lab} = 1/0.148$, so $\theta_\mathrm{lab} = 81.6°$. Both corrections are near 15 percent for aluminium.
:::

::: answer exr:rth-backscatter
(a) $K' = K\left((M - m)/(M + m)\right)^2$. (b) $\qty{1.844}{MeV}$ on gold and $\qty{1.124}{MeV}$ on silicon.
:::

::: solution exr:rth-backscatter
(a) On a line, an elastic collision with a body at rest gives the moving body the velocity $v' = v(m - M)/(m + M)$, as in @sec:collisions-in-1d. The kinetic energy goes with the square of the speed, so $K'/K = \left((M - m)/(M + m)\right)^2$. (b) For gold, $(196.92 - 4.0015)/(196.92 + 4.0015) = 0.96017$, whose square is 0.92192, so $K' = \qty{1.844}{MeV}$. For silicon, $23.9675/31.9705 = 0.74968$, whose square is 0.56201, so $K' = \qty{1.124}{MeV}$. The energy that comes back tells the mass of the nucleus that turned the particle.
:::

::: answer exr:rth-hard-sphere
(a) $b = a\cos(\theta/2)$. (b) $\mathrm{d}\sigma/\mathrm{d}\Omega = a^2/4$ at every angle, and $\sigma = \pi a^2$. (c) The counts per unit solid angle would be the same at every angle.
:::

::: solution exr:rth-hard-sphere
(a) The particle hits the sphere where the radius makes the angle $\alpha$ with the beam, with $\sin\alpha = b/a$. It is reflected in the plane of contact, so it turns through $\theta = 180° - 2\alpha$, and $b = a\sin\alpha = a\cos(\theta/2)$. This is @eq:hard-disc-angle with the second body fixed. (b) $|\mathrm{d}b/\mathrm{d}\theta| = (a/2)\sin(\theta/2)$, so @eq:rth-dsdo-general gives $a\cos(\theta/2)(a/2)\sin(\theta/2)/\sin\theta = a^2/4$. Over the full solid angle $4\pi$ this gives $\sigma = \pi a^2$, the area of the disc that the sphere shows to the beam. (c) The counts would not fall with the angle at all. Geiger and Marsden's counts fall steeply with the angle, as Section 5 shows. So a gold nucleus does not act as a hard sphere for these particles.
:::

::: answer exr:rth-counter
17.2 per minute at $30°$, 0.31 per minute at $90°$, and 0.089 per minute at $150°$.
:::

::: solution exr:rth-counter
The screen sees $\Delta\Omega = \qty{1}{mm^2}/(\qty{10}{mm})^2 = \qty{0.01}{sr}$. The foil has $nt = \qty{2.363e22}{m^{-2}}$, as in @ex:rth-fraction-90. By @eq:rth-rutherford, $\mathrm{d}\sigma/\mathrm{d}\Omega$ is $\qty{121.6}{b/sr}$ at $30°$, $\qty{2.183}{b/sr}$ at $90°$ and $\qty{0.6268}{b/sr}$ at $150°$. By @eq:rth-detector, at $30°$ the rate is $10^5 \times \qty{2.363e22}{m^{-2}} \times \qty{1.216e-26}{m^2} \times 0.01 = 0.287$ per second, or 17.2 per minute. In the same way, the rate is 0.31 per minute at $90°$ and 0.089 per minute at $150°$, one flash in 11 minutes.
:::

::: answer exr:rth-single
The angles are $0.46°$, $1.46°$ and $4.6°$. Above about $5°$ the formula holds to a few percent.
:::

::: hint exr:rth-single
Solve @eq:rth-sigma-beyond for $\cot(\theta/2)$ with $nt\sigma$ given, using $nt = \qty{2.363e22}{m^{-2}}$ and $\pi(d/2)^2 = \qty{6.857e-28}{m^2}$. For the second part, ask which impact parameters the screened atom turns at all.
:::

::: solution exr:rth-single
From @eq:rth-count and @eq:rth-sigma-beyond, $\cot^2(\theta/2) = nt\sigma/(nt\pi(d/2)^2)$, and $nt\pi(d/2)^2 = 1.620 \times 10^{-5}$. For $nt\sigma = 1$ this gives $\cot(\theta/2) = 248.4$ and $\theta = 0.46°$. For 0.1 and 0.01 it gives $\theta = 1.46°$ and $4.6°$. The value $nt\sigma(>\theta)$ is the mean number of pushes beyond $\theta$ that a particle gets. Where it is 0.01, about one particle in a hundred of those turned beyond $\theta$ also gets a second such push. So above about $5°$ the formula holds to a few percent. Geiger and Marsden measured from $5°$ upwards. A screened atom turns only the particles with $b < R$. They cover the disc $\pi R^2$, so its total cross section is about $\pi R^2$. With @eq:rth-impact, $b = R$ belongs to $\theta = 0.0106°$, and $\sigma(>0.0106°) = \pi R^2$.
:::
