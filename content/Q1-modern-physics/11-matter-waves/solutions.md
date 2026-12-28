---
title: Solutions
---

## Check yourself

::: answer chk:dbw-de-broglie
1. At the same speed $\lambda = h/(mv)$ goes as $1/m$, so the electron has the longer wavelength, $m_\mathrm{p}/m_\mathrm{e} = 1836$ times longer. It is $\qty{0.727}{nm}$, and that of the proton is $\qty{3.96e-13}{m}$.
2. By @eq:dbw-electron-wavelength, $V = (\qty{1.2264}{nm}/\qty{0.100}{nm})^2 \times \qty{1}{V} = \qty{150}{V}$.
3. The electron has $v = \sqrt{2eV/m_\mathrm{e}} = \qty{4.36e6}{m/s}$. So $c^2/v = (c/v)\,c = 68.8\,c$.
:::

::: answer chk:dbw-davisson-germer
1. An electron that has lost energy has a smaller momentum and a longer wavelength than the one set by $V$. Such electrons leave in all directions and give a smooth background. Only the electrons with the full energy have the known wavelength $h/\sqrt{2m_\mathrm{e}eV}$ that the grating rule needs.
2. By @eq:dbw-grating, $\sin\theta = 2\lambda/d = 2 \times \qty{0.1669}{nm}/\qty{0.215}{nm} = 1.55$. No angle has a sine larger than 1, so there is no beam of second order at $\qty{54}{V}$.
3. By @eq:dbw-sqrtv-sin, $\sqrt{V} = 5.704/\sin 60^\circ = 6.587$, so $V = \qty{43.4}{V}$.
:::

::: answer chk:dbw-thomson
1. Without relativity $\lambda \propto 1/\sqrt{V}$, and by @eq:dbw-ring $D \propto \lambda$. So each diameter changes by the factor $1/\sqrt{2} = 0.707$.
2. One large crystal has each set of planes at one fixed direction. Only a few sets meet the Bragg condition, and each sends a beam in one direction, a spot. In a film the small crystals point every way, so each set of planes has crystals at the Bragg angle all round the axis. Their beams fill a cone, and the cone meets the plate in a ring.
3. By @eq:dbw-ring, $D \propto 1/d$ and $d = a/\sqrt{h^2 + k^2 + l^2}$. The ratio is $\sqrt{4}/\sqrt{3} = 1.155$.
:::

::: answer chk:dbw-one-at-a-time
1. It tells you where one electron was found, at one moment. It does not tell you the path of the electron, nor the pattern. A single dot fits any pattern that is not zero at that place.
2. None. With both slits open the amplitude is $\psi_1 + \psi_2 = 0$ there, so by @eq:dbw-two-slit the density is zero.
3. The electrons came about $\qty{124}{km}$ apart on average, @ex:dbw-electron-gap, so almost always only one was inside the microscope at a time. The pattern is built by electrons that never met.
:::

::: answer chk:dbw-neutrons-molecules
1. X-rays are scattered by the electrons of an atom, and hydrogen has only one. Neutrons are scattered by the nuclei, and a hydrogen nucleus scatters them about as strongly as a heavy one.
2. At one temperature $\lambda = h/\sqrt{2Mk_\mathrm{B}T}$ goes as $1/\sqrt{M}$. The hydrogen molecule is lighter, so its wavelength is longer, by $\sqrt{4.0026/2.016} = 1.41$.
3. The speeds of the molecules spread by 60 percent at half height. Each speed puts its first order at its own place, $x \propto 1/v$, so the side peak is the sum of many narrow peaks at different places.
:::

::: answer chk:dbw-standing-waves
1. Three. The orbit has the radius $9a_0 = \qty{0.476}{nm}$, so each wavelength is $2\pi \times \qty{0.476}{nm}/3 = \qty{0.997}{nm}$.
2. By @eq:dbw-orbit-count the orbit holds $N = \sqrt{2} = 1.41$ wavelengths, not a whole number. After one turn the wave meets itself out of step, and after many turns it cancels.
3. The steps of $\hbar$ in the angular momentum about one axis survive, $L_z = m_l\hbar$, because the wave must join itself around the axis. The rest fails: the ground state has $L = 0$, not $\hbar$, the size of $\mathbf{L}$ is $\sqrt{l(l+1)}\,\hbar$, the electron has no orbit of one radius, and the wave fills three dimensions.
:::

::: answer chk:dbw-microscopes
1. By @eq:opi-microscope-limit the limit is at least about $0.61 \times \qty{400}{nm}/1.4 = \qty{0.17}{\micro m}$ for the shortest visible light and the largest aperture. The atoms of a crystal are 0.1 to $\qty{0.3}{nm}$ apart, about a thousand times closer.
2. $\qty{550}{nm}/\qty{1.969}{pm} = 279\,000$ times.
3. Molecules of air would scatter the electrons on their way down the column. In a thick specimen each electron is scattered many times or stopped, and the image blurs. A thin specimen lets most electrons through with at most one scattering.
:::

::: answer chk:dbw-hair-mesh
1. Closer together. By @eq:dbw-hair-minima the spacing $\lambda L/w$ falls as $w$ grows.
2. The bright spot of the beam hides the middle of the pattern, so its place on the ruler is not known well. The difference $\text{RIGHT} - \text{LEFT}$ needs no middle, and a shift of the ruler cancels in it.
3. Babinet's principle gives the hair the pattern of a slit away from the direct beam. The light that misses the hair must then form only a narrow spot in the middle. A narrow beam spreads by diffraction itself and covers the dark places.
:::

## Problems

::: answer exr:dbw-dust
(a) $\qty{6.6e-22}{m}$. (b) About $4 \times 10^{-7}$ of the size of a proton.
:::

::: solution exr:dbw-dust
(a) The momentum is $p = \qty{1.0e-9}{kg} \times \qty{1.0e-3}{m/s} = \qty{1.0e-12}{kg.m/s}$. Then $\lambda = h/p = \qty{6.63e-34}{J.s}/\qty{1.0e-12}{kg.m/s} = \qty{6.6e-22}{m}$. (b) Dividing by $\qty{1.7e-15}{m}$ gives $3.9 \times 10^{-7}$. Even a slow grain that you can barely see has a wavelength far below the size of a nucleus.
:::

::: answer exr:dbw-fast-limit
(c) $\lambda = \qty{1.2392}{fm}$, 0.05 percent above $hc/K$. Without relativity you would get $\qty{38.8}{fm}$, 31 times too long.
:::

::: solution exr:dbw-fast-limit
(a) From $E = K + mc^2$, $E^2 - m^2c^4 = K^2 + 2Kmc^2$. This is $p^2c^2$, so $p = \sqrt{K(K + 2mc^2)}/c$ and $\lambda = h/p = hc/\sqrt{K(K + 2mc^2)}$.

(b) When $K \ll mc^2$, $K(K + 2mc^2) \approx 2Kmc^2$, and $\lambda = h/\sqrt{2mK}$. With $K = eV$ and $m = m_\mathrm{e}$ that is @eq:dbw-electron-wavelength. When $K \gg mc^2$, $K(K + 2mc^2) \approx K^2$, and $\lambda = hc/K$. A photon of the energy $K$ has $p = K/c$ and the same wavelength.

(c) With $hc = \qty{1239.84}{eV.nm}$ and $2m_\mathrm{e}c^2 = \qty{1.022}{MeV}$, $\sqrt{K(K + 2m_\mathrm{e}c^2)} = \qty{1.000511e9}{eV}$, so $\lambda = \qty{1.2392e-6}{nm} = \qty{1.2392}{fm}$. The photon form gives $\qty{1.2398}{fm}$. The formula without relativity gives $\qty{1.2264}{nm}/\sqrt{10^9} = \qty{38.8}{fm}$, 31 times too long. Electrons of this energy have wavelengths like the size of a nucleus.
:::

::: answer exr:dbw-c60-grating
(a) $\qty{25}{\micro rad}$. (b) $\qty{31}{\micro m}$. (c) The wavelength, the angle and the distance double.
:::

::: solution exr:dbw-c60-grating
(a) The molecule has the mass $60 \times \qty{12.011}{u} = \qty{1.197e-24}{kg}$, so $\lambda = h/(mv) = \qty{2.52}{pm}$. The first-order angle is $\lambda/d = \qty{2.52e-12}{m}/\qty{100e-9}{m} = \qty{2.52e-5}{rad}$. (b) At $\qty{1.25}{m}$ the beam lands $\qty{1.25}{m} \times \qty{2.52e-5}{rad} = \qty{31}{\micro m}$ from the middle. So the beam must be narrower than about $\qty{10}{\micro m}$ to show the side beams apart. (c) Half the speed gives twice the wavelength, $\qty{5.03}{pm}$. The angle grows to $\qty{50}{\micro rad}$ and the distance to $\qty{63}{\micro m}$.
:::

::: answer exr:dbw-grazing
(a) $\qty{32.5}{V}$ and $\qty{97.8}{V}$. (b) The table has 32.0 to $\qty{32.5}{V}$ and $\qty{97.5}{V}$ at $85^\circ$. (c) Below this voltage there is no beam of first order.
:::

::: solution exr:dbw-grazing
(a) With $\sin\theta = 1$, @eq:dbw-sqrtv-sin gives $V = (\qty{1.2264}{nm}/d)^2 \times \qty{1}{V}$. For $d = \qty{0.215}{nm}$ that is $5.704^2 = \qty{32.5}{V}$, and for $d = \qty{0.124}{nm}$ it is $9.891^2 = \qty{97.8}{V}$. (b) At $85^\circ$, $\sin\theta = 0.996$, so the beams should appear 0.8 percent above these voltages. The table has 32.0 and $\qty{32.5}{V}$ for the rows $\qty{0.215}{nm}$ apart and $\qty{97.5}{V}$ for those $\qty{0.124}{nm}$ apart. These are 1 to 2 percent lower than expected, the shortfall of @sec:dbw-davisson-germer. (c) Below this voltage $\lambda > d$ and the rule asks for $\sin\theta > 1$. The beam sinks into the surface and is gone.
:::

::: answer exr:dbw-65v
(a) $\lambda = \qty{0.1521}{nm}$ and $d\sin\theta = \qty{0.1494}{nm}$. (b) 1.8 percent short; at $\qty{54}{V}$ it is 1.3 percent. (c) The wavelength inside the crystal is shorter.
:::

::: solution exr:dbw-65v
(a) By @eq:dbw-electron-wavelength, $\lambda = \qty{1.2264}{nm}/\sqrt{65} = \qty{0.1521}{nm}$. The path difference is $\qty{0.215}{nm} \times \sin 44^\circ = \qty{0.1494}{nm}$. (b) The shortfall is $1 - 0.1494/0.1521 = 1.8$ percent. At $\qty{54}{V}$, $\lambda = \qty{0.1669}{nm}$ and $d\sin 50^\circ = \qty{0.1647}{nm}$, 1.3 percent short. (c) These beams are not made by the top row of atoms only. They are reflections from planes inside the crystal, where the electron has gained energy from the inner potential and has a shorter wavelength (@ex:dbw-inner-potential). The rule of the surface rows misses this, by 1 to 2 percent.
:::

::: answer exr:dbw-outlier
(b) With all five points, 5.635 and $d = \qty{0.2176}{nm}$; without the $65^\circ$ point, 5.703 and $d = \qty{0.2150}{nm}$. (c) About 11 standard deviations.
:::

::: hint exr:dbw-outlier
For (c), find the standard deviation of the four products that agree, and divide the gap of the fifth from their mean by it. For (d), look at how the voltage changes from one angle to the next in each azimuth.
:::

::: solution exr:dbw-outlier
(a) The products are 5.679, 5.742, 5.715, 5.677 and 5.362, in the order of the table. (b) The mean of all five is 5.635, which gives $d = \qty{1.2264}{nm}/5.635 = \qty{0.2176}{nm}$. Without the last point the mean is 5.703 and $d = \qty{0.2150}{nm}$, the X-ray value. (c) The other four have the standard deviation 0.031. The last point lies $(5.703 - 5.362)/0.031 = 11$ standard deviations below them. (d) A point so far from the scatter of the rest of its own row points to a mistake in that one reading. The table shows one: at $65^\circ$ the voltage, $\qty{35.0}{V}$, is lower than at $70^\circ$, $\qty{36.5}{V}$. In the other two azimuths the voltage rises as the angle falls. That is a reason to leave the point out, or to measure it again, that does not use the value of $d$.
:::

::: answer exr:dbw-graphite-tube
(a) $\qty{19.35}{pm}$. (b) $\qty{24.5}{mm}$ and $\qty{42.5}{mm}$. (c) By the factor 0.706, a little more than $1/\sqrt{2}$.
:::

::: solution exr:dbw-graphite-tube
(a) The bracket of @eq:dbw-relativistic is $1 + \qty{4.0}{kV}/\qty{1022}{kV} = 1.00391$, so $\lambda = \qty{1.2264}{nm}/\sqrt{4000 \times 1.00391} = \qty{19.35}{pm}$. (b) By @eq:dbw-ring, $D = 2L\lambda/d = 2 \times \qty{135}{mm} \times \qty{0.01935}{nm}/\qty{0.213}{nm} = \qty{24.5}{mm}$. The spacing $\qty{0.123}{nm}$ gives $\qty{42.5}{mm}$. (c) Without relativity the wavelength would fall by $1/\sqrt{2} = 0.707$. The bracket grows from 1.0039 to 1.0078, so the wavelength falls a little more, to 0.706 of its value, and the rings with it.
:::

::: answer exr:dbw-thomson-relativity
(a) 1.0085 at $\qty{17500}{V}$ and 1.0295 at $\qty{61200}{V}$. (b) 2.0 percent lower. (c) As large as the scatter of a plate and twice the uncertainty of the mean, so yes.
:::

::: solution exr:dbw-thomson-relativity
(a) With $2m_\mathrm{e}c^2/e = \qty{1.022e6}{V}$, the factor is $\sqrt{1 + 17500/(1.022 \times 10^{6})} = 1.0085$ at the lowest voltage and $\sqrt{1 + 61200/(1.022 \times 10^{6})} = 1.0295$ at the highest. (b) $425.6/434.2 - 1 = -2.0$ percent. (c) A single plate scatters by 2 to 3 percent, so one plate could not show the factor. The mean of nine plates has the standard uncertainty $4.0/434.2 = 0.9$ percent, and the change is twice that. The factor also grows with the voltage, so leaving it out would bend the line of @fig:dbw-thomson-fit. Thomson was right to keep it.
:::

::: answer exr:dbw-aluminium-50kv
(a) $\qty{5.355}{pm}$. (b) $\qty{14.9}{mm}$ and $\qty{17.2}{mm}$. (c) $\qty{19.0}{mm}$, nearest the (200) ring and 10 percent larger. (d) About 1.21.
:::

::: solution exr:dbw-aluminium-50kv
(a) The bracket is $1 + 50/1022 = 1.0489$, so $\lambda = \qty{1.2264}{nm}/\sqrt{50000 \times 1.0489} = \qty{5.355}{pm}$. (b) The spacings are $a/\sqrt{3} = \qty{0.2336}{nm}$ and $a/2 = \qty{0.2023}{nm}$. With $2L = \qty{650}{mm}$, @eq:dbw-ring gives $\qty{14.9}{mm}$ for (111) and $\qty{17.2}{mm}$ for (200). (c) By @eq:dbw-thomson-k, $D = 434.2/\sqrt{50000 \times 1.0489} = 1.896$ in centimetres, so $\qty{18.96}{mm}$. That is nearest the (200) ring, and $18.96/17.21 = 1.10$, 10 percent larger. It is 27 percent larger than the (111) ring, so the inner ring of Thomson's aluminium is (200), as @sec:dbw-thomson finds. (d) $D \propto 1/\sqrt{V}$, so the diameters are 10 percent too large if the true voltages were $1.10^2 = 1.21$ times lower than the measured ones.
:::

::: answer exr:dbw-biprism-fringes
(a) $\qty{5.355}{pm}$. (b) $\qty{1.07}{\micro m}$. (c) About 930 times.
:::

::: solution exr:dbw-biprism-fringes
(a) As in @exr:dbw-aluminium-50kv, $\lambda = \qty{5.355}{pm}$. (b) The two virtual sources act as two slits $d = \qty{1.0}{\micro m}$ apart, so by the rule of two slits, $\Delta y = \lambda L/d$, the fringes are $\lambda L/d = \qty{5.355e-12}{m} \times \qty{0.20}{m}/\qty{1.0e-6}{m} = \qty{1.07}{\micro m}$ apart. (c) $\qty{1}{mm}/\qty{1.07}{\micro m} = 934$, so a magnification of about 930.
:::

::: answer exr:dbw-gaussian
(a) $A = (2\pi\sigma^2)^{-1/4}$. (b) 0.683. (c) Nothing.
:::

::: solution exr:dbw-gaussian
(a) $|\psi|^2 = A^2 e^{-x^2/(2\sigma^2)}$, so the total probability is $A^2\sigma\sqrt{2\pi}$. Setting it to 1 gives $A = (2\pi\sigma^2)^{-1/4}$. (b) The density is the normal density with the standard deviation $\sigma$ (math3:P1, Chapter 6). The probability within one standard deviation of the middle is $\operatorname{erf}(1/\sqrt{2}) = 0.683$. (c) $|e^{i\phi}| = 1$, so $|\psi|^2$ does not change, and neither do $A$ or the probability. A constant phase cannot be seen in a single wave. It shows only when two waves add, as in @eq:dbw-two-slit.
:::

::: answer exr:dbw-which-path
(a) About $\qty{272}{nm}$. (b) $\qty{2.4e-27}{kg.m/s}$ for the photon and $\qty{1.32e-23}{kg.m/s}$ for the electron. (c) Up to about $\qty{1.8e-4}{rad}$, the same as the angle between fringes, so the fringes wash out.
:::

::: hint exr:dbw-which-path
A wave cannot locate an object to better than about its wavelength. A photon of wavelength $\lambda$ carries the momentum $h/\lambda$, and in a collision it can pass on about that much sideways.
:::

::: solution exr:dbw-which-path
(a) Light cannot locate an object to better than about its wavelength. To tell two slits $\qty{272}{nm}$ apart, the wavelength must be shorter than about $\qty{272}{nm}$, in the ultraviolet. (b) A photon of that light has $p = h/\lambda = \qty{2.4e-27}{kg.m/s}$ or more. The electron has $p = h/\qty{50.07}{pm} = \qty{1.32e-23}{kg.m/s}$. (c) A scattered photon can give the electron a sideways momentum up to about its own. That turns the electron by up to $\qty{2.4e-27}{}/\qty{1.32e-23}{} = \qty{1.8e-4}{rad}$. This is the angle $\lambda/d$ between neighbouring fringes in @ex:dbw-bach, and both are $\lambda_\mathrm{e}/d$. Each electron is moved by a random part of a fringe, so the bright and dark fringes fill in, and the pattern becomes $|\psi_1|^2 + |\psi_2|^2$. Light of a longer wavelength kicks less but can no longer tell the slits apart.
:::

::: answer exr:dbw-neutron-nickel
(a) $\theta_\mathrm{B} = 21.6^\circ$, so $2\theta = 43.3^\circ$. (b) $\qty{2640}{m/s}$ and $\qty{36.4}{meV}$.
:::

::: solution exr:dbw-neutron-nickel
(a) By @eq:xry-bragg, $\sin\theta_\mathrm{B} = \lambda/(2d) = 0.150/0.4068 = 0.3687$, so $\theta_\mathrm{B} = 21.64^\circ$. The detector sits at $2\theta_\mathrm{B} = 43.27^\circ$ from the beam. (b) The speed is $v = h/(m_\mathrm{n}\lambda) = \qty{6.626e-34}{J.s}/(\qty{1.6749e-27}{kg} \times \qty{1.50e-10}{m}) = \qty{2637}{m/s}$. The kinetic energy is $\tfrac12 m_\mathrm{n}v^2 = \qty{5.825e-21}{J} = \qty{36.4}{meV}$, a little more than $k_\mathrm{B}T = \qty{25.2}{meV}$ at $\qty{293}{K}$.
:::

::: answer exr:dbw-helium-cold
(a) $\qty{0.155}{nm}$ and $32.9^\circ$. (b) $\qty{0.218}{nm}$ and $49.9^\circ$. (c) Longer by $\sqrt{295/100} = 1.72$.
:::

::: solution exr:dbw-helium-cold
(a) The mass is $M = 4.0026 \times \qty{1.6605e-27}{kg} = \qty{6.646e-27}{kg}$, so $v = \sqrt{2k_\mathrm{B}T/M} = \qty{644.6}{m/s}$. Then $\lambda = h/(Mv) = \qty{0.1547}{nm}$, and $\sin\theta = 0.1547/0.285 = 0.5427$, so $\theta = 32.9^\circ$. (b) At one temperature $\lambda \propto 1/\sqrt{M}$, so the wavelength grows by $\sqrt{4.0026/2.016} = 1.409$ to $\qty{0.2179}{nm}$. Then $\sin\theta = 0.7647$ and $\theta = 49.9^\circ$. (c) Since $\lambda = h/\sqrt{2Mk_\mathrm{B}T}$ goes as $1/\sqrt{T}$, it grows by $\sqrt{2.95} = 1.718$. The orders move further from the mirror beam, so they are easier to tell apart.
:::

::: answer exr:dbw-c60-data
(a) $-28$ and $+\qty{30}{\micro m}$, a mean of $\qty{29}{\micro m}$. (b) $\qty{2.32}{pm}$ and $\qty{239}{m/s}$. (c) $\qty{250}{m/s}$, at $x = \qty{27.6}{\micro m}$. (d) Both are faster than $\qty{220}{m/s}$.
:::

::: hint exr:dbw-c60-data
For (c), the molecules with speeds in a small range $\mathrm{d}v$ land in a range $\mathrm{d}x$ with $|\mathrm{d}v| = (v^2/K)\,\mathrm{d}x$. Find the maximum of $\ln f + 2\ln v$ by setting its derivative to zero.
:::

::: solution exr:dbw-c60-data
(a) The highest points are 636.5 counts at $-\qty{28}{\micro m}$ and 619.4 counts at $+\qty{30}{\micro m}$. Their mean distance from the centre is $\qty{29}{\micro m}$. (b) The first order lands at $x = L\lambda/d$, so $\lambda = xd/L = \qty{29e-6}{m} \times \qty{100e-9}{m}/\qty{1.25}{m} = \qty{2.32}{pm}$. With $M = \qty{1.1967e-24}{kg}$, $v = h/(M\lambda) = \qty{239}{m/s}$. (c) From $x = K/v$, $\mathrm{d}x = -(K/v^2)\,\mathrm{d}v$. The molecules in $\mathrm{d}v$ land in $\mathrm{d}x$, so the density in $x$ is $f(v)\,|\mathrm{d}v/\mathrm{d}x| = f(v)v^2/K$, which goes as $v^5 e^{-((v - v_0)/v_\mathrm{m})^2}$. Setting the derivative of its logarithm to zero gives $5/v = 2(v - v_0)/v_\mathrm{m}^2$, or $v^2 - v_0v - \tfrac52 v_\mathrm{m}^2 = 0$. With $v_0 = \qty{166}{m/s}$ and $v_\mathrm{m} = \qty{92}{m/s}$, $v = \tfrac12\bigl(v_0 + \sqrt{v_0^2 + 10v_\mathrm{m}^2}\bigr) = \qty{250.5}{m/s}$. That speed lands at $x = Lh/(Mdv) = \qty{27.6}{\micro m}$. (d) The most probable speed of $f$ is $\qty{220}{m/s}$, which lands at $\qty{31}{\micro m}$. Slow molecules spread over a wider range of $x$, so they pile up less, and the peak in $x$ belongs to faster molecules. The data points are $\qty{2}{\micro m}$ apart and scatter by a few percent, so the measured $\qty{29}{\micro m}$ agrees with this within a few micrometres.
:::

::: answer exr:dbw-orbit-five
(a) $\qty{1.662}{nm}$. (b) $2\pi r = \qty{8.312}{nm} = 5 \times \qty{1.662}{nm}$.
:::

::: solution exr:dbw-orbit-five
(a) The speed is $v = \qty{2.188e6}{m/s}/5 = \qty{4.375e5}{m/s}$, so $\lambda = h/(m_\mathrm{e}v) = \qty{6.626e-34}{J.s}/(\qty{9.109e-31}{kg} \times \qty{4.375e5}{m/s}) = \qty{1.662}{nm}$. (b) The radius is $25 \times \qty{0.05292}{nm} = \qty{1.323}{nm}$, and the circumference is $2\pi r = \qty{8.312}{nm}$. That is $5 \times \qty{1.662}{nm}$, as @eq:dbw-orbit-fit demands for $n = 5$.
:::

::: answer exr:dbw-muonic
(a) $\mu = 185.84\,m_\mathrm{e}$ and $a = \qty{284.7}{fm}$. (b) $\qty{1.789}{pm}$. (c) About 340 times the radius of the proton.
:::

::: solution exr:dbw-muonic
(a) $\mu = 206.77 \times 1836.15/(206.77 + 1836.15)\,m_\mathrm{e} = 185.84\,m_\mathrm{e}$. The radius is $a_0$ times $m_\mathrm{e}/\mu$, so $a = \qty{52.918}{pm}/185.84 = \qty{0.2847}{pm} = \qty{284.7}{fm}$. (b) On the orbit $n = 1$ one wavelength fits, so $\lambda = 2\pi a = \qty{1.789}{pm}$. (c) $\qty{284.7}{fm}/\qty{0.84}{fm} = 339$. The muon stays far outside the proton, but it comes 186 times closer to it than an electron does.
:::

::: answer exr:dbw-tem-voltages
(a) $\qty{3.701}{pm}$ at $\qty{100}{kV}$ and $\qty{2.508}{pm}$ at $\qty{200}{kV}$. (b) 4.8 percent and 9.3 percent.
:::

::: solution exr:dbw-tem-voltages
(a) Without relativity $\lambda = \qty{1.2264}{nm}/\sqrt{V}$ gives $\qty{3.878}{pm}$ at $\qty{100}{kV}$ and $\qty{2.742}{pm}$ at $\qty{200}{kV}$. By @eq:dbw-relativistic these are divided by $\sqrt{1 + eV/(2m_\mathrm{e}c^2)}$. With $m_\mathrm{e}c^2 = \qty{511.0}{keV}$, the factor is $\sqrt{1.0978} = 1.0478$ at $\qty{100}{kV}$ and $\sqrt{1.1957} = 1.0935$ at $\qty{200}{kV}$. So $\lambda = \qty{3.701}{pm}$ and $\qty{2.508}{pm}$. (b) The simple rule is too long by these factors less one: 4.8 percent and 9.3 percent.
:::

::: answer exr:dbw-tem-compare
(a) $\qty{0.191}{nm}$. (b) About 1250 times. (c) $\qty{117}{nm}$: about 2 times smaller than with green light, and 610 times larger than with electrons.
:::

::: solution exr:dbw-tem-compare
(a) In vacuum $n = 1$ and $\sin\alpha \approx \alpha$, so $\mathrm{NA} = 0.0080$. With $\lambda = \qty{2.508}{pm}$ from @exr:dbw-tem-voltages, $d_\mathrm{min} = 0.61 \times \qty{2.508}{pm}/0.0080 = \qty{0.191}{nm}$. (b) The oil objective gives $0.61 \times \qty{550}{nm}/1.4 = \qty{0.2396}{\micro m}$, and $\qty{239.6}{nm}/\qty{0.1912}{nm} = 1253$. (c) $d_\mathrm{min} = 0.61 \times \qty{250}{nm}/1.3 = \qty{117.3}{nm}$. That is 2.04 times smaller than in green light, and 613 times larger than with the electrons. The electrons win by the shortness of their wavelength, although their aperture is about 160 times smaller.
:::

::: answer exr:dbw-green-hair
(a) $\qty{14.4}{mm}$. (b) $\qty{144}{mm}$.
:::

::: solution exr:dbw-green-hair
(a) By @eq:dbw-hair-minima the spacing is $\lambda L/w = \qty{532e-9}{m} \times \qty{2.00}{m}/\qty{74e-6}{m} = \qty{14.38}{mm}$. (b) The two dark places of order 5 lie $5\lambda L/w$ on each side of the middle, so $D = 10\lambda L/w = \qty{143.8}{mm}$. In red light the same hair gives $\qty{175.7}{mm}$.
:::

::: answer exr:dbw-hair-limits
(a) About $\qty{260}{\micro m}$; the beam is then only about 6 times wider. (b) $\qty{433}{mm}$ and $\qty{444}{mm}$; the small-angle rule is 2.4 percent short. (c) Four.
:::

::: solution exr:dbw-hair-limits
(a) The spacing $\lambda L/w$ reaches $\qty{5}{mm}$ at $w = \qty{650e-9}{m} \times \qty{2.00}{m}/\qty{5e-3}{m} = \qty{260}{\micro m}$. The beam of $\qty{1.5}{mm}$ is then $1.5/0.26 = 5.8$ times wider, so the hair stands in for a slit only roughly. (b) The small-angle rule gives $\lambda L/w = \qty{433}{mm}$. In fact $\sin\theta = 0.650/3 = 0.2167$, so $\theta = 12.5^\circ$ and $y = L\tan\theta = \qty{444}{mm}$. The rule is 2.4 percent short. (c) The order $n$ needs $\sin\theta_n = n \times 0.2167 \le 1$, so $n \le 4.6$. The silk gives four dark places on each side.
:::
